---
title: "02 · Control Flow"
date: Wednesday 23rd December 2026 18:45:00
modified_date: Wednesday 23rd December 2026 18:45:00
summary: Phase 1 module guide covering truthiness, loops, switch fallthrough, short-circuit evaluation and disciplined goto.
tags:
    - index
    - c
    - phase-1
    - control-flow
    - cindor
    - cindor-docs
hidden: false
is_index?: true
---

# 02 · Control Flow

**Phase 1** · [Roadmap](../roadmap.md#phase-1-core-language) · [Concepts Refresher](../concepts-to-brush-up.md#1-the-machine-model-bytes-objects) · [Ponder Bank](../ponder-questions.md#phase-1-core-language)

## Module Objective & Pass Gate

Control flow will feel familiar, so spend your attention on the parts that differ from Python and Go: truthiness, implicit fallthrough, unsequenced side effects, and `goto` as a legitimate cleanup tool.

!!! tip "Pass Gate"
    You pass this module when you can write all four stubs from a blank file, explain why `i = i++ + 1` is not worth reasoning about, and draw the jumps in a single-exit cleanup function.

---

## Mental-Model Refresh (Python & Go → C)

- **Zero is false, everything else is true.** This covers integers, pointers and floats. `if (p)` means "`p` is not `NULL`".
- **Assignment is an expression.** `if (x = 0)` compiles and is always false. `-Wall` warns about it.
- **`switch` falls through by default**, the opposite of Go. End every case with `break` or `return`, and comment deliberate fallthrough.
- **`&&` and `||` short-circuit left to right**, so `p && p->len > 0` is safe. Most other operators have *no* defined operand order.
- **`goto` is how C does `defer`.** Jumping forward to one cleanup label is idiomatic in large C projects, including the Linux kernel. Jumping backward to fake a loop is not.

---

## Blank-File Coding Prompts (Existing Stubs)

Implement each untouched stub in `vault/languages/c/02_control_flow/` from scratch:

1. **`statements.c`**: conditions
    - Test integers, pointers and characters for truth. Use short-circuiting to guard a pointer access.
    - Write one readable ternary and one that should have been an `if`.
2. **`loops.c`**: all three loops
    - Write `for`, `while` and `do while` versions of a digit counter. Which one handles `0` without a special case?
    - Iterate an array backward with an unsigned index, correctly. Break out of nested loops two different ways.
3. **`switch.c`**: dispatch on an enum
    - Build a tokenizer step that classifies a character as digit, space, operator or other, using grouped cases.
    - Switch over an `enum` with no `default`, add a new enumerator, and see what `-Wswitch` tells you.
4. **`goto_cleanup.c`**: single-exit cleanup
    - Open a file and allocate two buffers. On any failure, release exactly what was acquired, in reverse order.
    - Write it first with nested `if`s, then with `goto`, and compare.

---

## Standard Header Companion Drills

- [ ] **`<ctype.h>`**: `isdigit`, `isspace`, `toupper`, and why the argument must be cast to `unsigned char` (`switch.c`).

---

## Module Ponder Questions

1. **Mechanism**: Why can `f() + g()` call `g` first, while `f() && g()` cannot? *(See [Q1.2](../ponder-questions.md#q12-evaluation-order-02_control_flow))*
2. **Failure Mode**: What does omitting `default` buy you when switching over an enum, and what does it cost if the value came from a file?
3. **Cross-Language Contrast**: Compare Go's `defer` with `goto cleanup`. What can go wrong in one that cannot in the other?
4. **Restraint**: When is an early `return` clearer than `goto cleanup`?

---

[← 01 · Basics](../01_basics/index.md) · [C Hub](../index.md) · Next Module: [**03 · Pointers & Arrays →**](../03_pointers_arrays/index.md)
