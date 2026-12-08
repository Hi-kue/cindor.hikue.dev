---
title: "06 · Concurrency"
date: Monday 7th December 2026 18:30:00
modified_date: Monday 7th December 2026 18:30:00
summary: Phase 3 module guide covering Go's GMP scheduler, goroutines, channels, select, timeouts, timers/tickers, worker pools, WaitGroups, rate limiting, atomics, mutexes, and stateful goroutines.
tags:
    - index
    - go
    - phase-3
    - concurrency
    - system-design
    - cindor
    - cindor-docs
hidden: false
is_index?: true
---

# 06 · Concurrency

**Phase 3** · [Roadmap](../roadmap.md#phase-3-concurrency-standard-library-fluency) · [Concepts Refresher](../concepts-to-brush-up.md#4-concurrency-scheduling-coordination) · [Ponder Bank](../ponder-questions.md#phase-3-concurrency-standard-library)

## Module Objective & Pass Gate

Master Go's concurrency primitives and coordination patterns — from raw goroutines and directional channels through `select`, timers/tickers, worker pools, rate limiting, `sync` primitives, and stateful owner goroutines — with **zero data races** and **zero goroutine leaks**.

!!! tip "Pass Gate"
    You pass this module when you can write both `.go` stubs plus all 18 mapped `gobyexample.com` concurrency drills from a blank file, build a bounded worker pool + bursty rate limiter with clean cancellation, pass `go test -race -count=20 ./...`, and justify when to choose a `sync.Mutex` vs. `sync/atomic` vs. a channel/stateful goroutine.

---

## Mental-Model Refresh (Python & TypeScript → Go)

- **M:N GMP scheduler vs. event loops**: Unlike TypeScript's single-threaded event loop or Python's GIL/`asyncio`, Go schedules lightweight (~2 KB stack) goroutines (`G`) across OS threads (`M`) and logical CPU cores (`P = GOMAXPROCS`) with **no `async`/`await` function coloring**.
- **Channel axioms (memorize cold)**:
  - **Unbuffered** `make(chan T)`: synchronous handoff — sender blocks until receiver is ready.
  - **Buffered** `make(chan T, n)`: asynchronous up to `n` items; provides bounded backpressure.
  - **Directional types** (`chan<- T`, `<-chan T`): enforce send-only vs. receive-only ownership in function signatures.
  - **Closing**: Only the **sender** closes a channel. Sending on a closed channel **panics**; receiving returns `(zero, false)` immediately; `for v := range ch` drains until closed.
  - **`nil` channel**: Sending or receiving blocks forever (useful to disable a `select` case dynamically).
- **Goroutine lifecycle rule**: Never fire-and-forget a goroutine without knowing **who stops it and when**. Every blocking channel send/receive should participate in `select` with `ctx.Done()` or a known close protocol.
- **Locks vs. channels**: Use channels for orchestration, ownership handoff, pipelines, and cancellation; use `sync.Mutex`/`sync.RWMutex` for short critical sections protecting shared state and `sync/atomic` for lock-free counters/flags.
- **Always run `-race`**: Data races are silent memory corruption without `go test -race`.

---

## Blank-File Coding Prompts (Existing Stubs)

Implement each untouched `.go` stub in `vault/languages/go/06_concurrency/` from scratch:

1. **`goroutines.go`** *(Maps to: Goroutines, WaitGroups, Atomic Counters, Mutexes, Stateful Goroutines)*
   - Spawn `N` concurrent goroutines synchronized with `sync.WaitGroup` (never `time.Sleep`!). Verify closure/loop-variable capture behavior and run under `go run -race`.
   - Implement the **same concurrent counter / key-value store three ways** and compare readability and `-race` safety:
     1. Lock-free `atomic.Int64` counter (`sync/atomic`).
     2. `sync.Mutex` / `sync.RWMutex` protecting a `map[string]int`.
     3. **Stateful owner goroutine** (an actor goroutine owning a private `map[string]int` and serving `readOp`/`writeOp` request structs carrying response channels).
2. **`channels.go`** *(Maps to: Channels, Buffering, Synchronization, Directions, Select, Timeouts, Non-Blocking Ops, Closing, Range, Timers, Tickers, Worker Pools, Rate Limiting)*
   - Build a clean multi-stage drill file (or sub-functions called from `main` / tests) covering:
     - Unbuffered synchronization handshake vs. buffered channel queue.
     - Directional channel pipeline: `producer(out chan<- Job)` → `worker(in <-chan Job, out chan<- Result)` → consumer ranging until closed.
     - `select` multiplexing with a **timeout** (`time.NewTimer` / `context.WithTimeout`) and a **non-blocking** send/receive using `default:`.
     - **Timers & Tickers**: cancel a `time.NewTimer` before firing, and run a periodic `time.NewTicker` stopped cleanly via `ticker.Stop()` and a `done` channel.
     - **Bounded Worker Pool**: `W` workers pulling from a `jobs` channel, writing to `results`, coordinated with `sync.WaitGroup` and `context.Context` cancellation so zero goroutines leak on early abort.
     - **Bursty Channel Rate Limiter**: pre-filled buffered token channel (`cap = 3`) refilled by a `time.Ticker` (`200ms`), handling a burst of incoming requests with non-blocking load shedding when exhausted.

---

## Go by Example Companion Drills (18/18 Covered)

This module is the core concurrency spine of [`gobyexample.com`](https://gobyexample.com/) — verify every single one under `go test -race`:

- [ ] **Goroutines** — spawning concurrent functions (`goroutines.go`).
- [ ] **Channels** — unbuffered send/receive rendezvous (`channels.go`).
- [ ] **Channel Buffering** — bounded buffered queue capacity (`channels.go`).
- [ ] **Channel Synchronization** — `done := make(chan struct{})` completion signaling (`channels.go`).
- [ ] **Channel Directions** — `chan<- T` and `<-chan T` compile-time safety (`channels.go`).
- [ ] **Select** — awaiting multiple channel operations simultaneously (`channels.go`).
- [ ] **Timeouts** — bounding waits via `select` + timer/`ctx.Done()` (`channels.go`).
- [ ] **Non-Blocking Channel Operations** — `select` with `default:` for try-send / try-receive (`channels.go`).
- [ ] **Closing Channels** — sender-only `close(ch)` and `v, ok := <-ch` check (`channels.go`).
- [ ] **Range over Channels** — draining a channel until closed (`channels.go`).
- [ ] **Timers** — one-shot `time.NewTimer` + early `Stop()` (`channels.go`).
- [ ] **Tickers** — periodic `time.NewTicker` + clean `Stop()` (`channels.go`).
- [ ] **Worker Pools** — bounded concurrency pool over `jobs` / `results` channels (`channels.go`).
- [ ] **WaitGroups** — `wg.Add` / `defer wg.Done()` / `wg.Wait()` (`goroutines.go`).
- [ ] **Rate Limiting** — steady ticker limiter & bursty buffered token limiter (`channels.go`).
- [ ] **Atomic Counters** — `atomic.Uint64` / `atomic.Int64` lock-free increments (`goroutines.go`).
- [ ] **Mutexes** — `sync.Mutex` critical sections around shared map state (`goroutines.go`).
- [ ] **Stateful Goroutines** — channel-owned private state actor pattern (`goroutines.go`).

---

## Module Ponder Questions

1. **Mechanism & Contrast**: Why does Go avoid `async`/`await` function coloring while TypeScript and Python `asyncio` require it — and what runtime cost pays for it? *(See [Q3.1](../ponder-questions.md#q31-no-async-function-coloring-06_concurrency))*
2. **Failure Mode**: A spawned goroutine sends a result on an unbuffered channel, but the caller timed out in `select` and returned early. What happens to that goroutine forever, and what are the two fixes? *(See [Q3.2](../ponder-questions.md#q32-the-forgotten-sender-goroutine-leak-06_concurrency))*
3. **Boundary & Restraint**: Compare `sync.Mutex` vs. a **stateful owner goroutine**: when is each genuinely cleaner, faster, and easier to debug? *(See [Q3.3](../ponder-questions.md#q33-mutex-vs-stateful-owner-goroutine-06_concurrency))*
4. **Failure Mode**: In a bursty channel rate limiter, what breaks when 10,000 requests hit in 1 second if callers block unconditionally on `<-burstyLimiter`? *(See [Q3.4](../ponder-questions.md#q34-bursty-channel-rate-limiter-ticker-leaks-06_concurrency))*

---

## Bridge to System Design

Every distributed-systems stability mechanism in [`CONCEPTS.md`](https://codeberg.org/Cindor/cindor-docs/src/branch/main/CONCEPTS.md) and [System Design](../../../system-design/index.md) has a direct Go concurrency counterpart:

- **Bounded Worker Pools & Buffered Channels** → **Backpressure & Bulkheads** (capping in-flight work so overload degrades gracefully instead of OOM-crashing).
- **Non-Blocking `select` (`default:`)** → **Load Shedding** (failing fast with HTTP `429`/`503` when queues are full).
- **Bursty Channel Rate Limiter & Sharded Mutexes** → **Token-Bucket Rate Limiting** (Phase 5 Primitive #1 — see [Q5.1](../ponder-questions.md#q51-scaling-an-in-memory-rate-limiter)).
- **WaitGroups + `context.Context`** → **Graceful Shutdown & Fan-Out/Fan-In Cancellation** (aborting redundant RPC branches when one fails or times out).

---

[← 09 · Generics](../09_generics/index.md) · [Go Hub](../index.md) · Next Module (Phase 3): [**10 · Standard Library →**](../10_stdlib/index.md)
