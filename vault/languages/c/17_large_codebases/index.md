---
title: "17 · Architecture & Large Codebases"
date: Wednesday 23rd December 2026 18:45:00
modified_date: Wednesday 23rd December 2026 18:45:00
summary: Phase 5 module guide covering API design, opaque types, module boundaries, ABI stability, plugins and reading large C projects.
tags:
    - index
    - c
    - phase-5
    - architecture
    - api-design
    - cindor
    - cindor-docs
hidden: false
is_index?: true
---

# 17 · Architecture & Large Codebases

**Phase 5** · [Roadmap](../roadmap.md#phase-5-production-large-codebases) · [Concepts Refresher](../concepts-to-brush-up.md#4-the-compilation-model) · [Ponder Bank](../ponder-questions.md#phase-5-production-large-codebases)

## Module Objective & Pass Gate

Large C programs stay manageable through discipline that the language does not enforce: narrow headers, clear ownership, consistent naming and controlled dependencies. You learn it by designing APIs and by reading good code.

!!! tip "Pass Gate (End of Phase 5)"
    You pass this module when you can write the four code stubs from a blank file, complete three entries in `code_reading.md`, and pass the **Phase 5 Gate** (`tinykv` v4 plus a contribution to code you did not write).

---

## Mental-Model Refresh (Python & Go → C)

- **An opaque type is C's private struct.** The header says `typedef struct Kv Kv;` and only the `.c` file knows the fields.
- **A struct of function pointers is C's interface.** Go builds the equivalent table for you; here you write it by hand.
- **Prefixes are packages.** `kv_open`, `kv_get` and `kv_close` avoid collisions in one global namespace.
- **API and ABI are different promises.** Adding a field to a *public* struct can break programs that were compiled earlier, even though their source still compiles.
- **Dependencies should form a tree, not a web.** Include what you use, and forward-declare when a pointer is enough.

---

## What Changes With Size

| Size | Typical Shape | What Keeps It Healthy |
| --- | --- | --- |
| **Small** (up to about 1,000 lines) | One to five files | Warnings on, sanitizers on, clear functions, a short `Makefile` |
| **Medium** (about 1,000 to 50,000) | Libraries plus programs | Opaque types, one error convention, unit tests, continuous integration, written ownership rules |
| **Large** (beyond that) | Subsystems with owners | Enforced layering, stable internal APIs, code review, fuzzing, static analysis, performance tracking |

The line counts are rough guides. The number of people changing the code matters as much as its length.

---

## Blank-File Coding Prompts (Existing Stubs)

Implement each untouched stub in `vault/languages/c/17_large_codebases/` from scratch:

1. **`opaque.h`, `opaque.c`**: hide the representation
    - Design a counter or string-builder API with `create`, `destroy` and documented ownership. Change the struct fields and show that callers do not need recompiling.
2. **`vtable.c`**: polymorphism by hand
    - Define a `Storage` interface with memory and file implementations, each with its own context. Compare with a Go interface value.
3. **`plugin.c`**: load code at run time
    - Load a shared library with `dlopen` and `dlsym`, and check a version number before calling anything else.
4. **`code_reading.md`**: a reading log
    - For each project, record how it builds, its main data structures, its ownership and error conventions, one request traced end to end, and one idea to adopt.

---

## Codebase Reading Ladder

- [ ] **Small**: [`kilo`](https://github.com/antirez/kilo), a terminal text editor in about 1,000 lines. Read all of it.
- [ ] **Medium**: [Lua](https://www.lua.org/source/), a complete language implementation with a carefully designed C API.
- [ ] **Large**: [Redis](https://github.com/redis/redis) or [SQLite](https://www.sqlite.org/arch.html). Follow one command or query from input to storage.
- [ ] **Very large**: the [Linux kernel](https://docs.kernel.org/process/coding-style.html). Read the coding style guide, then one small driver.

Start each one the same way: build it, run its tests, set a breakpoint, and trace one operation. Read outward from there instead of from the first file.

---

## Module Ponder Questions

1. **Mechanism**: Why can callers of an opaque type survive a change to its fields? *(See [Q5.2](../ponder-questions.md#q52-why-hide-a-struct-17_large_codebases))*
2. **Failure Mode**: Two libraries each define a non-`static` function called `log_message`. What happens at link time or at run time?
3. **Cross-Language Contrast**: Which of your conventions here would Go's compiler enforce for you?
4. **Restraint**: When does a function-pointer table make code worse than a plain `switch`?

---

## Phase 5 Gate Capstone

Complete the [Phase 5 Pass Gate](../roadmap.md#phase-5-production-large-codebases): **`tinykv` v4** with pluggable storage and full tooling, and a reviewed change to an existing C project.

---

[← 16 · Tooling, Testing & Builds](../16_tooling/index.md) · [C Hub](../index.md) · Next: [**Phase 6 Horizons →**](../roadmap.md#phase-6-horizons-deferred)
