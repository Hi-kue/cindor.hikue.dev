---
title: "06 · Memory & Ownership"
date: Wednesday 23rd December 2026 18:45:00
modified_date: Wednesday 23rd December 2026 18:45:00
summary: Phase 2 module guide covering storage duration, malloc and free, ownership conventions, leaks, use-after-free and arena allocation.
tags:
    - index
    - c
    - phase-2
    - memory
    - ownership
    - cindor
    - cindor-docs
hidden: false
is_index?: true
---

# 06 · Memory & Ownership

**Phase 2** · [Roadmap](../roadmap.md#phase-2-memory-the-build-model) · [Concepts Refresher](../concepts-to-brush-up.md#3-memory-ownership-lifetimes) · [Ponder Bank](../ponder-questions.md#phase-2-memory-the-build-model)

## Module Objective & Pass Gate

There is no garbage collector. For every allocation, you decide who frees it and when, and you make that decision visible in the API.

!!! tip "Pass Gate"
    You pass this module when you can write all four stubs from a blank file, run them clean under AddressSanitizer, and name the owner of every pointer in your code without hesitating.

---

## Mental-Model Refresh (Python & Go → C)

- **Four storage durations**: automatic (until the block ends), static (whole program), allocated (`malloc` until `free`), and thread. The first three cover nearly all early code.
- **No escape analysis.** Go moves `&local` to the heap for you. C gives you a dangling pointer.
- **`malloc` returns uninitialized memory** and can return `NULL`. `calloc` zeroes memory and is the safer choice for arrays because it checks the size multiplication.
- **`free` does not change your pointer.** It still holds the old address, and using it is undefined.
- **Ownership is documentation plus naming.** Common convention: `x_create`/`x_destroy` transfer ownership; `x_init`/`x_deinit` work on caller storage; a `const T *` parameter is borrowed.
- **Grouped lifetimes are simpler than individual ones.** An arena allocates many objects and frees them all at once.

---

## Blank-File Coding Prompts (Existing Stubs)

Implement each untouched stub in `vault/languages/c/06_memory/` from scratch:

1. **`storage.c`**: where things live
    - Print addresses of a local, a `static`, a global, a string literal and a heap block. Compare them with `/proc/self/maps`.
2. **`heap.c`**: allocate, grow, release
    - Use the `T *p = malloc(n * sizeof *p)` idiom and check for `NULL` and multiplication overflow.
    - Grow a buffer with `realloc` through a temporary pointer. Explain what `p = realloc(p, n)` leaks on failure.
    - Trigger a leak, a double free and a use-after-free, one at a time, and read each sanitizer report in full.
3. **`ownership.c`**: rules in the API
    - Write a `Person` with an owned name string: `create`, `destroy`, and a deep `clone`. Make `destroy(NULL)` safe, like `free(NULL)`.
4. **`arena.c`**: one lifetime for many objects
    - Build a bump allocator over a fixed block with correct alignment, `arena_alloc`, and `arena_reset`. Report exhaustion instead of overrunning.

---

## Standard Header Companion Drills

- [ ] **`<stdlib.h>` part 3**: `malloc`, `calloc`, `realloc`, `aligned_alloc`, `free` (`heap.c`).
- [ ] **`<stddef.h>`**: `max_align_t` (`arena.c`).

---

## Module Ponder Questions

1. **Failure Mode**: What is wrong with `buf = realloc(buf, new_size);`? *(See [Q2.1](../ponder-questions.md#q21-the-realloc-leak-06_memory))*
2. **Mechanism**: Why can a use-after-free pass every test and then corrupt unrelated data in production? *(See [Q2.2](../ponder-questions.md#q22-use-after-free-that-works-06_memory))*
3. **Cross-Language Contrast**: Go's collector frees you from ownership bugs. Which resources does it *not* manage for you?
4. **Restraint**: When is an arena the wrong tool?

---

[← 05 · Structs, Unions & Enums](../05_structs_unions/index.md) · [C Hub](../index.md) · Next Module: [**07 · Preprocessor, Headers & Linking →**](../07_compilation_linking/index.md)
