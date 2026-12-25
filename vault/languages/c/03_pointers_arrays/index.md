---
title: "03 · Pointers & Arrays"
date: Wednesday 23rd December 2026 18:45:00
modified_date: Wednesday 23rd December 2026 18:45:00
summary: Phase 1 module guide covering addresses, dereferencing, array decay, pointer arithmetic, const correctness and function pointers.
tags:
    - index
    - c
    - phase-1
    - pointers
    - arrays
    - cindor
    - cindor-docs
hidden: false
is_index?: true
---

# 03 · Pointers & Arrays

**Phase 1** · [Roadmap](../roadmap.md#phase-1-core-language) · [Concepts Refresher](../concepts-to-brush-up.md#2-pointers-arrays) · [Ponder Bank](../ponder-questions.md#phase-1-core-language)

## Module Objective & Pass Gate

This module is the center of C. A pointer is a value that holds an address *and* a type that says how to interpret what is there. Go slowly and draw every example.

!!! tip "Pass Gate"
    You pass this module when you can write all four stubs from a blank file, draw memory for `int a[4]` and `int *p = a`, explain why `sizeof` gives different answers for each, and read `int (*cmp)(const void *, const void *)` aloud.

---

## Mental-Model Refresh (Python & Go → C)

- **Pointers work as in Go, without the safety net.** `&` and `*` mean the same thing, but C permits arithmetic, does no bounds checking, and will happily hand you a dangling address.
- **An array is not a pointer, but it decays into one.** In most expressions `a` becomes `&a[0]`. The exceptions include `sizeof a` and `&a`.
- **Length is lost at function boundaries.** `void f(int a[10])` really declares `int *a`. There is no slice header, so pass `(ptr, len)` yourself.
- **Arithmetic is scaled by type.** `p + 1` moves by `sizeof *p` bytes, and `a[i]` is defined as `*(a + i)`.
- **Valid range**: you may *form* a pointer one past the end of an array, but not dereference it. Going further is undefined even without a dereference.
- **Read `const` right to left.** `const int *p` is a pointer to constant data; `int *const p` is a constant pointer.

---

## Blank-File Coding Prompts (Existing Stubs)

Implement each untouched stub in `vault/languages/c/03_pointers_arrays/` from scratch:

1. **`pointers.c`**: addresses and indirection
    - Write `swap`, first by value (it fails) and then by pointer. Print addresses with `%p` and a `(void *)` cast.
    - Use a pointer to a pointer to let a function change where the caller's pointer points.
2. **`arrays.c`**: storage and decay
    - Print `sizeof` for an array in its own scope and again inside a function that receives it. Write an `ARRAY_LEN` macro and break it with a pointer.
    - Lay out a 2D array and prove from addresses that it is row-major.
3. **`pointer_arithmetic.c`**: walking memory
    - Rewrite an indexed loop as a `begin`/`end` pointer loop. Compute a length with pointer subtraction (`ptrdiff_t`).
    - View an `int` as bytes through `unsigned char *` and determine your machine's endianness.
    - Read one element past the end and compare a plain build with `-fsanitize=address`.
4. **`function_pointers.c`**: behavior as data
    - Sort an array with `qsort` and your own comparator. Avoid `return a - b`, and explain why.
    - Build a small command table that maps names to handlers, with a `void *ctx` argument standing in for a closure.

---

## Standard Header Companion Drills

- [ ] **`<stddef.h>`**: `ptrdiff_t` and `NULL` (`pointer_arithmetic.c`).
- [ ] **`<stdlib.h>` part 1**: `qsort` and `bsearch` (`function_pointers.c`).

---

## Module Ponder Questions

1. **Predict**: Given `int a[10]`, what are `sizeof a`, `sizeof &a[0]`, and the difference in bytes between `a + 1` and `&a + 1`? *(See [Q1.3](../ponder-questions.md#q13-array-decay-03_pointers_arrays))*
2. **Failure Mode**: Why does returning `&local` sometimes *appear* to work? *(See [Q1.4](../ponder-questions.md#q14-dangling-stack-pointers-03_pointers_arrays))*
3. **Cross-Language Contrast**: What does a Go slice carry that a C pointer does not, and what class of bug does that remove?
4. **Restraint**: When is indexing clearer than pointer walking, and does the optimizer care?

---

[← 02 · Control Flow](../02_control_flow/index.md) · [C Hub](../index.md) · Next Module: [**04 · Strings & Buffers →**](../04_strings/index.md)
