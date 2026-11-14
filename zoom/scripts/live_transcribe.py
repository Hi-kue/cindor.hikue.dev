#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["websockets>=14", "numpy"]
# ///
"""Capture Zoom/system audio via PipeWire/PulseAudio and stream it to Deepgram for live transcription.

Requires DEEPGRAM_API_KEY in your environment. Audio is streamed to Deepgram (nova-3).

Breaks: if there is no audio for --idle-timeout minutes (default 3), the Deepgram stream is
closed so nothing is billed during the break. Capture keeps running locally, and the stream
reopens automatically (with ~2 s of pre-roll) as soon as audio returns. Use --idle-timeout 0
to disable, or --idle-exit to quit instead of pausing.

Usage:
  zoom/scripts/live_transcribe.py                          # default speaker monitor
  zoom/scripts/live_transcribe.py --mic                    # also mix in your microphone
  zoom/scripts/live_transcribe.py --keyterm MCP --keyterm Codex   # bias toward jargon
  zoom/scripts/live_transcribe.py --idle-timeout 5         # pause after 5 silent minutes
  zoom/scripts/live_transcribe.py --list                   # list capture sources
Outputs (default dir: zoom/out/seminar-<YYYYMMDD-HHMM>/):
  transcript.txt   "[HH:MM:SS] sentence" lines, appended as Deepgram finalizes each utterance
  audio.wav        full recording (16 kHz mono); skip with --no-audio
Stop with Ctrl+C.
"""
import argparse, asyncio, collections, json, os, signal, subprocess, sys, time, wave
from datetime import datetime
from pathlib import Path
from urllib.parse import urlencode

import numpy as np

RATE = 16000
CHUNK_SECONDS = 0.25
PREROLL_SECONDS = 2.0
RETRY_COOLDOWN = 5.0


def sh(*cmd):
    return subprocess.run(cmd, capture_output=True, text=True).stdout.strip()


def start_parec(source):
    return subprocess.Popen(
        ["parec", f"--device={source}", "--format=s16le", f"--rate={RATE}", "--channels=1"],
        stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
    )


def read_exact(proc, n):
    buf = b""
    while len(buf) < n:
        d = proc.stdout.read(n - len(buf))
        if not d:
            break
        buf += d
    return buf


def stamp(t):
    t = int(t)
    return f"[{t//3600:02d}:{t%3600//60:02d}:{t%60:02d}]"


def read_chunk(procs, nbytes):
    parts = [np.frombuffer(read_exact(p, nbytes), dtype=np.int16).astype(np.int32) for p in procs]
    n = min(len(x) for x in parts)
    if n == 0:
        return b""
    return np.clip(sum(x[:n] for x in parts), -32768, 32767).astype(np.int16).tobytes()


def rms(data):
    x = np.frombuffer(data, dtype=np.int16).astype(np.float32) / 32768.0
    return float(np.sqrt(np.mean(x * x))) if x.size else 0.0


def log(msg):
    print(f"-- {msg}", file=sys.stderr)


async def run(a, key, procs, wav, tfile):
    from websockets.asyncio.client import connect
    from websockets.exceptions import InvalidStatus

    params = [
        ("model", a.model), ("language", a.language), ("encoding", "linear16"),
        ("sample_rate", RATE), ("channels", 1), ("smart_format", "true"),
        ("interim_results", "false"), ("endpointing", 500),
    ] + [("keyterm", k) for k in a.keyterm]
    url = a.endpoint + "?" + urlencode(params)

    loop = asyncio.get_running_loop()
    stop = asyncio.Event()
    loop.add_signal_handler(signal.SIGINT, stop.set)
    nbytes = int(RATE * 2 * CHUNK_SECONDS)

    elapsed = 0.0                 # seconds of audio captured so far
    last_audio = 0.0              # elapsed time of the last non-silent chunk
    idle_s = a.idle_timeout * 60
    ws = ws_cm = recv = None
    session_offset = 0.0
    next_retry = 0.0
    preroll = collections.deque(maxlen=int(PREROLL_SECONDS / CHUNK_SECONDS))

    async def open_stream(first=False):
        nonlocal ws, ws_cm, recv, session_offset
        offset = max(0.0, elapsed - (0 if first else PREROLL_SECONDS))
        cm = connect(url, additional_headers={"Authorization": f"Token {key}"}, max_size=None)
        ws = await cm.__aenter__()
        ws_cm = cm
        session_offset = offset

        async def receiver(sock, base):
            try:
                async for msg in sock:
                    r = json.loads(msg)
                    if r.get("type") == "Results" and r.get("is_final"):
                        text = r["channel"]["alternatives"][0].get("transcript", "").strip()
                        if text:
                            line = f"{stamp(base + r.get('start', 0))} {text}"
                            tfile.write(line + "\n")
                            print(line)
                    elif r.get("type") == "Error" or "err_code" in r:
                        print(f"[deepgram error] {r}", file=sys.stderr)
            except Exception as e:
                print(f"[connection closed] {e}", file=sys.stderr)

        recv = asyncio.create_task(receiver(ws, offset))

    async def close_stream():
        nonlocal ws, ws_cm, recv
        if ws is None:
            return
        try:
            await ws.send(json.dumps({"type": "CloseStream"}))
            await asyncio.wait_for(recv, timeout=15)  # let Deepgram flush the final results
        except Exception:
            pass
        try:
            await ws_cm.__aexit__(None, None, None)
        except Exception:
            pass
        ws = ws_cm = recv = None

    try:
        await open_stream(first=True)
    except InvalidStatus as e:
        sys.exit(f"Deepgram rejected the connection (HTTP {e.response.status_code}). Check DEEPGRAM_API_KEY and your credits.")
    except Exception as e:
        sys.exit(f"Could not connect to Deepgram: {e}")

    try:
        while not stop.is_set():
            data = await loop.run_in_executor(None, read_chunk, procs, nbytes)
            if not data:
                break
            if wav:
                wav.writeframes(data)
            elapsed += len(data) / 2 / RATE
            loud = rms(data) >= a.silence_rms
            if loud:
                last_audio = elapsed

            if ws is not None and recv.done():       # connection dropped; reconnect on next audio
                log("Deepgram connection lost; will reconnect when audio is present")
                await close_stream()

            if ws is None:
                preroll.append(data)
                if loud and time.monotonic() >= next_retry:
                    try:
                        await open_stream()
                        for chunk in preroll:
                            await ws.send(chunk)
                        preroll.clear()
                        log(f"audio resumed at {stamp(elapsed)} - transcribing again")
                    except Exception as e:
                        next_retry = time.monotonic() + RETRY_COOLDOWN
                        ws = ws_cm = recv = None
                        log(f"reconnect failed ({e}); retrying in {int(RETRY_COOLDOWN)} s")
                continue

            await ws.send(data)
            if idle_s and elapsed - last_audio >= idle_s:
                log(f"no audio for {a.idle_timeout:g} min at {stamp(elapsed)} - "
                    + ("exiting" if a.idle_exit else "paused (resumes automatically when audio returns)"))
                await close_stream()
                if a.idle_exit:
                    break
    finally:
        await close_stream()


def unique_path(path):
    if not path.exists():
        return path
    i = 2
    while path.with_name(f"{path.stem}-{i}{path.suffix}").exists():
        i += 1
    return path.with_name(f"{path.stem}-{i}{path.suffix}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", help="PulseAudio source (default: speaker monitor)")
    ap.add_argument("--mic", action="store_true", help="also record your microphone")
    ap.add_argument("--model", default="nova-3", help="Deepgram model")
    ap.add_argument("--language", default="en", help="language code")
    ap.add_argument("--keyterm", action="append", default=[], help="jargon to boost (repeatable)")
    ap.add_argument("--idle-timeout", type=float, default=3.0, metavar="MIN",
                    help="minutes of silence before pausing the Deepgram stream (0 = never; default 3)")
    ap.add_argument("--idle-exit", action="store_true", help="exit on idle instead of pausing")
    ap.add_argument("--silence-rms", type=float, default=0.003, help="RMS level below which audio counts as silence")
    ap.add_argument("--out", help="output directory")
    ap.add_argument("--no-audio", action="store_true", help="do not save audio.wav")
    ap.add_argument("--endpoint", default="wss://api.deepgram.com/v1/listen", help=argparse.SUPPRESS)
    ap.add_argument("--list", action="store_true")
    a = ap.parse_args()

    if a.list:
        print(sh("pactl", "list", "short", "sources"))
        return

    key = os.environ.get("DEEPGRAM_API_KEY")
    if not key:
        sys.exit("DEEPGRAM_API_KEY is not set. Run: export DEEPGRAM_API_KEY=...")

    default_out = Path(__file__).resolve().parent.parent / "out" / f"seminar-{datetime.now():%Y%m%d-%H%M}"
    out = Path(a.out) if a.out else default_out
    out.mkdir(parents=True, exist_ok=True)
    tpath = out / "transcript.txt"

    sources = [a.source or f"{sh('pactl', 'get-default-sink')}.monitor"]
    if a.mic:
        sources.append(sh("pactl", "get-default-source"))
    procs = [start_parec(s) for s in sources]
    idle_note = f"pause after {a.idle_timeout:g} min of silence" if a.idle_timeout else "off"
    print(f"Capturing: {', '.join(sources)}\nModel: {a.model}\nIdle handling: {idle_note}\n"
          f"Transcript: {tpath}\nCtrl+C to stop.", file=sys.stderr)

    wav = None
    if not a.no_audio:
        wav = wave.open(str(unique_path(out / "audio.wav")), "wb")
        wav.setnchannels(1); wav.setsampwidth(2); wav.setframerate(RATE)
    tfile = open(tpath, "a", buffering=1)

    try:
        asyncio.run(run(a, key, procs, wav, tfile))
    finally:
        for p in procs:
            p.terminate()
        if wav:
            wav.close()
        tfile.close()
        print(f"\nDone. {tpath}", file=sys.stderr)


if __name__ == "__main__":
    main()
