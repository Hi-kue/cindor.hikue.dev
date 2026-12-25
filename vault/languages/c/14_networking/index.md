---
title: "14 · Networking"
date: Wednesday 23rd December 2026 18:45:00
modified_date: Wednesday 23rd December 2026 18:45:00
summary: Phase 4 module guide covering TCP sockets, message framing, byte order and event-driven servers.
tags:
    - index
    - c
    - phase-4
    - networking
    - sockets
    - cindor
    - cindor-docs
hidden: false
is_index?: true
---

# 14 · Networking

**Phase 4** · [Roadmap](../roadmap.md#phase-4-systems-programming) · [Concepts Refresher](../concepts-to-brush-up.md#7-talking-to-the-operating-system) · [Ponder Bank](../ponder-questions.md#phase-4-systems-programming)

## Module Objective & Pass Gate

Work with sockets at the level that `net/http` and every web framework are built on. You will write a server, define a protocol and serve many clients from one thread.

!!! tip "Pass Gate (End of Phase 4)"
    You pass this module, and unlock **Phase 5**, when you can write all four stubs from a blank file, survive slow, malformed and disconnecting clients, and pass the **Phase 4 Gate** (`tinykv` v3, a networked server).

---

## Mental-Model Refresh (Python & Go → C)

- **`net.Listen` is three calls**: `socket`, `bind`, `listen`. Then `accept` returns a new descriptor for each client.
- **TCP is a byte stream.** One `send` does not match one `recv`. Your protocol must mark where messages end.
- **Network byte order is big-endian.** Convert with `htons`, `htonl` and their inverses, and never send a raw struct.
- **Go hides an event loop** behind blocking-looking code. In C you write it, with `poll` or Linux's `epoll`, and keep state for each connection.
- **A closed peer can kill your process.** Writing to it raises `SIGPIPE` by default. Ignore the signal or pass `MSG_NOSIGNAL`.
- **Every length from the network is hostile** until checked against a limit.

---

## Blank-File Coding Prompts (Existing Stubs)

Implement each untouched stub in `vault/languages/c/14_networking/` from scratch:

1. **`tcp_client.c`**: connect
    - Resolve a host with `getaddrinfo`, try each address, send a line and print the reply. Add a timeout.
2. **`tcp_server.c`**: accept and echo
    - Serve one client at a time, then a fixed pool of threads. Set `SO_REUSEADDR` and explain the error it avoids.
3. **`protocol.c`**: framing
    - Encode and decode a message with a 4-byte length prefix. Feed the decoder one byte at a time to prove that it handles partial input, and reject oversized lengths.
4. **`event_loop.c`**: many clients, one thread
    - Use nonblocking sockets and `poll`, with per-connection read and write buffers. Then port it to `epoll`.

---

## Companion Drills

- [ ] Watch your own traffic with `tcpdump` or Wireshark, and find the handshake.
- [ ] Write a minimal HTTP/1.1 `GET` responder and test it with `curl -v` (`tcp_server.c`).
- [ ] Drain connections and exit cleanly on `SIGTERM`, reusing Module 12 (`event_loop.c`).

---

## Module Ponder Questions

1. **Mechanism**: A client sends two 10-byte messages. List the sizes the server's `recv` calls might return. *(See [Q4.4](../ponder-questions.md#q44-tcp-has-no-messages-14_networking))*
2. **Failure Mode**: How can one slow reader exhaust your server's memory, and what limit prevents it?
3. **Cross-Language Contrast**: How does Go's runtime let `conn.Read` look blocking without occupying a thread?
4. **Restraint**: When are a few blocking threads simpler and good enough?

---

## Phase 4 Gate Capstone

Complete the [Phase 4 Pass Gate](../roadmap.md#phase-4-systems-programming): **`tinykv` v3**, serving many clients over TCP with a clean shutdown.

---

[← 13 · Concurrency](../13_concurrency/index.md) · [C Hub](../index.md) · Next Module (Phase 5): [**15 · Optimization & Profiling →**](../15_optimizations/index.md)
