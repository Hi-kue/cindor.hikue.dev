---
title: "01 · Basics"
date: Wednesday 23rd December 2026 18:45:00
modified_date: Wednesday 23rd December 2026 18:45:00
summary: Phase 1 module guide covering program structure, C's integer and floating types, conversions, initialization, constants, operators and functions.
tags:
    - index
    - c
    - phase-1
    - types
    - integers
    - cindor
    - cindor-docs
hidden: false
is_index?: true
---

# 01 · Basics

**Phase 1** · [Roadmap](../roadmap.md#phase-1-core-language) · [Concepts Refresher](../concepts-to-brush-up.md#1-the-machine-model-bytes-objects) · [Ponder Bank](../ponder-questions.md#phase-1-core-language)

## Module Objective & Pass Gate

Learn what a C program is made of, and know the size, range and signedness of every value you declare. Most C bugs that look mysterious later start here, in an integer conversion nobody noticed.

!!! tip "Pass Gate"
    You pass this module when you can write all six stubs from a blank file with zero warnings under `@compile_flags.txt`, state the width and range of each type you used, and predict the result of `-1 < 1u` before compiling.

---

## Mental-Model Refresh (Python & Go → C)

- **Uninitialized means garbage.** Go zeroes every variable and Python has no unset locals to read. In C, a local `int n;` holds an indeterminate value, and reading it is a bug. Initialize at declaration.
- **Type sizes vary by platform.** `int` is *at least* 16 bits (32 on mainstream desktops), and `long` is 64-bit on Linux but 32-bit on Windows. When width matters, use `<stdint.h>` types; for sizes and counts, use `size_t`.
- **C converts silently.** Go rejects `int32 + int64`. C promotes small types to `int` and then converts signed to unsigned when ranks match. `-Wall -Wextra -Wconversion` makes most of these visible.
- **`char` is a small integer.** Whether plain `char` is signed depends on the platform. Use `unsigned char` or `uint8_t` for raw bytes.
- **Everything is passed by value.** Functions receive copies. To let a function modify your variable, pass its address (Module 03).
- **Declaration before use.** The compiler reads top to bottom, so a function needs a prototype before its first call. In C17, write `void f(void)`; empty parentheses mean "unspecified arguments".

---

## Blank-File Coding Prompts (Existing Stubs)

Implement each untouched stub in `vault/languages/c/01_basics/` from scratch:

1. **`hello.c`**: the smallest complete program
    - Print a greeting plus `__STDC_VERSION__`, `__FILE__` and `__LINE__`. Return an exit code and read it back with `echo $?`.
    - Stop the build at each stage and look at the output: `gcc -E`, `gcc -S`, `gcc -c`, then link.
2. **`types.c`**: sizes, ranges, formats
    - Print `sizeof` and the min/max of every integer type using `<limits.h>` and `<stdint.h>`, with correct format specifiers (`%zu`, `PRId64`).
    - Show that `0.1 + 0.2 != 0.3`, and write a comparison that takes a tolerance.
3. **`variables.c`**: scope and initialization
    - Contrast block, file and `static` local variables. Show shadowing and let `-Wshadow` catch it.
    - Read an uninitialized local on purpose and find the warning that reports it.
4. **`constants.c`**: four ways to name a value
    - Compare `#define`, `const`, `enum` constants and literals with suffixes (`10UL`, `0x1F`). Which ones can size a file-scope array?
5. **`operators.c`**: arithmetic, bitwise, precedence
    - Set, clear, toggle and test bits in a `uint32_t` flag word. Explain why `flags & MASK == 0` is wrong.
    - Demonstrate truncating integer division and the sign of `%` with negative operands.
6. **`functions.c`**: prototypes, recursion, variadics
    - Return two results through pointer parameters. Write `sum_ints(size_t n, ...)` with `<stdarg.h>`, and note what happens if `n` lies.

---

## Standard Header Companion Drills

- [ ] **`<stdint.h>`, `<inttypes.h>`**: fixed-width types and their `printf` macros (`types.c`).
- [ ] **`<limits.h>`, `<float.h>`**: ranges, `DBL_EPSILON` (`types.c`).
- [ ] **`<stdbool.h>`, `<stddef.h>`**: `bool`, `size_t`, `NULL` (`variables.c`).
- [ ] **`<stdarg.h>`**: `va_start`, `va_arg`, `va_end` (`functions.c`).
- [ ] **`<iso646.h>`**: recognize `and`, `or`, `not` when you see them (`operators.c`).

---

## Module Ponder Questions

1. **Predict**: Is `-1 < 1u` true? Which operand is converted, and to what value? *(See [Q1.1](../ponder-questions.md#q11-the-signed-comparison-trap-01_basics))*
2. **Mechanism**: In C, `sizeof 'a'` is usually `4`. Why isn't it `1`?
3. **Failure Mode**: `for (size_t i = n - 1; i >= 0; i--)` never terminates normally. Why, and how would you rewrite it?
4. **Restraint**: When should you prefer plain `int` over `int32_t`?

---

[C Hub](../index.md) · Next Module: [**02 · Control Flow →**](../02_control_flow/index.md)
