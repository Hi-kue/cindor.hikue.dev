---
title: "13 · Concurrency"
date: Wednesday 23rd December 2026 18:45:00
modified_date: Wednesday 23rd December 2026 18:45:00
summary: Phase 4 module guide covering POSIX threads, mutexes, condition variables, atomics and the C memory model.
tags:
    - index
    - c
    - phase-4
    - concurrency
    - threads
    - atomics
    - cindor
    - cindor-docs
hidden: false
is_index?: true
---

# 13 · Concurrency

**Phase 4** · [Roadmap](../roadmap.md#phase-4-systems-programming) · [Concepts Refresher](../concepts-to-brush-up.md#7-talking-to-the-operating-system) · [Ponder Bank](../ponder-questions.md#phase-4-systems-programming)

## Module Objective & Pass Gate

C gives you operating-system threads and shared memory. There are no goroutines or channels, so you build the coordination yourself.

!!! tip "Pass Gate"
    You pass this module when you can write all four stubs from a blank file, run them clean under ThreadSanitizer, and state for each shared variable which lock or atomic protects it.

---

## Mental-Model Refresh (Python & Go → C)

- **A thread is not a goroutine.** Each has its own kernel thread and a large reserved stack (8 MiB by default on typical Linux). Use a pool rather than one thread per task.
- **A data race is undefined behavior**, not just a stale read. The compiler may assume that races do not occur.
- **`volatile` does not synchronize threads.** Use a mutex or `<stdatomic.h>`.
- **Condition variables need a loop.** Wakeups can be spurious, so wait with `while (!ready)`, never `if`.
- **A channel is a mutex, two condition variables and a ring buffer.** Building one shows you what Go provides.
- **Memory order matters once you leave locks.** Start with sequentially consistent atomics and relax only with a measured reason.

---

## Blank-File Coding Prompts (Existing Stubs)

Implement each untouched stub in `vault/languages/c/13_concurrency/` from scratch:

1. **`threads.c`**: create and join
    - Sum an array in parallel, giving each thread its own argument struct. First pass `&i` from the loop, and explain the bug.
2. **`mutexes.c`**: protect shared state
    - Race a counter, observe the wrong total, confirm it with `-fsanitize=thread`, then fix it.
    - Create a deadlock with two locks, inspect it in `gdb` with `thread apply all bt`, and fix it with a lock order.
3. **`condition_vars.c`**: a bounded queue
    - Build a blocking queue with `push`, `pop` and `close`, modelled on a buffered Go channel. Use it for a worker pool that shuts down cleanly.
4. **`atomics.c`**: lock-free basics
    - Write a counter and a stop flag. Publish data with release/acquire ordering and explain what each side guarantees.

---

## Standard Header Companion Drills

- [ ] **`<stdatomic.h>`**: `atomic_int`, `atomic_fetch_add`, compare-exchange, memory orders (`atomics.c`).
- [ ] **`<threads.h>`**: port one program from pthreads. It is optional in the standard, so check `__STDC_NO_THREADS__` (`threads.c`).

---

## Module Ponder Questions

1. **Failure Mode**: Why must `pthread_cond_wait` sit inside a `while` loop, and why does it take the mutex? *(See [Q4.2](../ponder-questions.md#q42-waiting-in-a-loop-13_concurrency))*
2. **Mechanism**: Two threads update *different* counters in the same struct, and it is slow. Why? *(See [Q4.3](../ponder-questions.md#q43-false-sharing-13_concurrency))*
3. **Cross-Language Contrast**: What would 100,000 goroutines look like as pthreads, and which resource runs out first?
4. **Restraint**: When is a mutex a better choice than a lock-free structure?

---

[← 12 · Systems Programming (POSIX)](../12_systems_posix/index.md) · [C Hub](../index.md) · Next Module: [**14 · Networking →**](../14_networking/index.md)
