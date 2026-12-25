---
title: "12 · Systems Programming (POSIX)"
date: Wednesday 23rd December 2026 18:45:00
modified_date: Wednesday 23rd December 2026 18:45:00
summary: Phase 4 module guide covering file descriptors, processes, pipes, signals and memory mapping on POSIX systems.
tags:
    - index
    - c
    - phase-4
    - posix
    - linux
    - os
    - cindor
    - cindor-docs
hidden: false
is_index?: true
---

# 12 · Systems Programming (POSIX)

**Phase 4** · [Roadmap](../roadmap.md#phase-4-systems-programming) · [Concepts Refresher](../concepts-to-brush-up.md#7-talking-to-the-operating-system) · [Ponder Bank](../ponder-questions.md#phase-4-systems-programming)

## Module Objective & Pass Gate

C is the language Unix interfaces are written in. Here you meet directly the system calls that Python's `os` and Go's `os`, `os/exec` and `syscall` packages wrap.

!!! tip "Pass Gate"
    You pass this module when you can write all four stubs from a blank file, handle short reads, short writes and `EINTR` everywhere, and trace your own program with `strace` and explain each line.

---

## Mental-Model Refresh (Python & Go → C)

- **A file descriptor is a small integer** that indexes a per-process table. Files, pipes, sockets and terminals all share the same `read`/`write`/`close` calls.
- **`read` and `write` may transfer less than you asked for.** Loop until done. Go's `os.File.Write` did this for you.
- **`fork` returns twice**, once in each process. `exec` replaces the program and returns only on failure.
- **Someone must `wait`.** An exited child remains a zombie until its parent collects the status.
- **Signal handlers interrupt arbitrary code.** Very few functions are safe inside one, and `printf` and `malloc` are not. Set a `volatile sig_atomic_t` flag and return.
- **POSIX is not standard C.** With `-std=c17`, define `_POSIX_C_SOURCE 200809L` before any include to see these declarations.

---

## Blank-File Coding Prompts (Existing Stubs)

Implement each untouched stub in `vault/languages/c/12_systems_posix/` from scratch:

1. **`files.c`**: unbuffered I/O
    - Write `read_full` and `write_full`, then a `cp` clone. Compare its speed at 1-byte and 64 KiB buffers, and count system calls with `strace -c`.
    - Replace a file atomically: write a temporary file, `fsync`, then `rename`.
2. **`processes.c`**: `fork`, `exec`, `wait`
    - Run a command and report its exit status or the signal that killed it. Then connect two commands with `pipe` and `dup2`, closing every unused end.
3. **`signals.c`**: clean shutdown
    - Use `sigaction` to stop a loop on `SIGINT` and `SIGTERM`, finishing the current unit of work first.
4. **`memory_mapping.c`**: files as memory
    - Count newlines in a large file with `mmap` and with `read`. Measure both, and handle the empty file case.

---

## Companion Drills

- [ ] **`<signal.h>`**: `sig_atomic_t`, `raise`, and why `sigaction` replaced `signal` (`signals.c`).
- [ ] **Directories**: `opendir`, `readdir`, `stat` (`files.c`).
- [ ] **Mini shell**: combine processes, pipes and signals into a prompt that runs `a | b > file` (`processes.c`).

---

## Module Ponder Questions

1. **Failure Mode**: In a pipeline, why does the reader hang if the parent keeps the write end open? *(See [Q4.1](../ponder-questions.md#q41-the-pipe-that-never-ends-12_systems_posix))*
2. **Mechanism**: What does `fork` copy, and how does copy-on-write make it affordable?
3. **Predict**: You `printf("hi")` without a newline, then `fork`. Why might "hi" appear twice?
4. **Restraint**: When is plain `read` a better choice than `mmap`?

---

[← 11 · Undefined Behavior & Safety](../11_undefined_behavior/index.md) · [C Hub](../index.md) · Next Module: [**13 · Concurrency →**](../13_concurrency/index.md)
