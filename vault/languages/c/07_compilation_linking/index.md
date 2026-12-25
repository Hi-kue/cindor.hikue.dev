---
title: "07 · Preprocessor, Headers & Linking"
date: Wednesday 23rd December 2026 18:45:00
modified_date: Wednesday 23rd December 2026 18:45:00
summary: Phase 2 module guide covering translation units, macros, headers, internal and external linkage, and static and shared libraries.
tags:
    - index
    - c
    - phase-2
    - preprocessor
    - linker
    - headers
    - cindor
    - cindor-docs
hidden: false
is_index?: true
---

# 07 · Preprocessor, Headers & Linking

**Phase 2** · [Roadmap](../roadmap.md#phase-2-memory-the-build-model) · [Concepts Refresher](../concepts-to-brush-up.md#4-the-compilation-model) · [Ponder Bank](../ponder-questions.md#phase-2-memory-the-build-model)

## Module Objective & Pass Gate

C has no modules or packages. It has text inclusion, separately compiled files and a linker. Understanding those three is what lets you move from one file to many.

!!! tip "Pass Gate"
    You pass this module when you can build the `mathx` example by hand as objects, as a static library and as a shared library, and can say whether a given error came from the preprocessor, compiler, linker or loader.

---

## Mental-Model Refresh (Python & Go → C)

- **`#include` pastes text.** It is not `import`. A header should contain declarations, and the matching `.c` file the definitions.
- **A translation unit is one `.c` file after preprocessing.** The compiler sees one at a time and trusts your declarations about the others.
- **Everything is exported by default.** A file-scope function has external linkage unless marked `static`. Go's capital letter rule is the reverse mindset.
- **One definition.** Two external definitions of the same name produce a `multiple definition` link error; none produces `undefined reference`.
- **Macros substitute tokens** with no knowledge of types or scope. Parenthesize arguments, and beware of evaluating them twice.
- **Every header needs a guard**: `#ifndef`/`#define`/`#endif`, or the widely supported `#pragma once`.

---

## Blank-File Coding Prompts (Existing Stubs)

Implement each untouched stub in `vault/languages/c/07_compilation_linking/` from scratch:

1. **`macros.c`**: use and misuse
    - Write `SQUARE(x)` badly, break it with `SQUARE(1 + 2)` and `SQUARE(i++)`, then replace it with a `static inline` function.
    - Write a logging macro that captures `__FILE__` and `__LINE__`, wrapped in `do { } while (0)`. Inspect it with `gcc -E`.
2. **`mathx.h`, `mathx.c`, `main.c`**: a three-file program
    - Declare two public functions in the header, define them plus one `static` helper in the source, and call them from `main.c`.
    - Include `mathx.h` from `mathx.c`, and see how that catches a mismatched signature.
    - Build a static library with `ar` and a shared library with `-fPIC -shared`. Inspect symbols with `nm` and dependencies with `ldd`.
3. **`linkage.c`**: `static`, `extern` and errors
    - Provoke `undefined reference` and `multiple definition` on purpose, and write down what each message told you.

---

## Standard Header Companion Drills

- [ ] **`<stdnoreturn.h>`**: `noreturn` on a `die()` helper (`macros.c`).
- [ ] **`<tgmath.h>`**: see how type-generic macros look, then write one with `_Generic` (`macros.c`).

---

## Module Ponder Questions

1. **Mechanism**: Why does `undefined reference` name a function but not a source line you can fix directly? *(See [Q2.3](../ponder-questions.md#q23-compiler-error-or-linker-error-07_compilation_linking))*
2. **Failure Mode**: What happens if a struct changes in a header but only some `.c` files are rebuilt? *(See [Q2.4](../ponder-questions.md#q24-stale-objects-07_compilation_linking))*
3. **Predict**: What does `#define DOUBLE(x) x + x` give for `DOUBLE(2) * 3`?
4. **Restraint**: Which macros in your code could be functions, enums or `const` values instead?

---

[← 06 · Memory & Ownership](../06_memory/index.md) · [C Hub](../index.md) · Next Module: [**08 · Error Handling →**](../08_error_handling/index.md)
