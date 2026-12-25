---
title: "11 · Undefined Behavior & Safety"
date: Wednesday 23rd December 2026 18:45:00
modified_date: Wednesday 23rd December 2026 18:45:00
summary: Phase 3 module guide covering undefined behavior, integer safety, strict aliasing, sanitizers, fuzzing and defensive C.
tags:
    - index
    - c
    - phase-3
    - undefined-behavior
    - security
    - cindor
    - cindor-docs
hidden: false
is_index?: true
---

# 11 · Undefined Behavior & Safety

**Phase 3** · [Roadmap](../roadmap.md#phase-3-building-safe-programs) · [Concepts Refresher](../concepts-to-brush-up.md#5-undefined-behavior-the-optimizer) · [Ponder Bank](../ponder-questions.md#phase-3-building-safe-programs)

## Module Objective & Pass Gate

Undefined behavior is the contract between you and the optimizer: you promise it never happens, and the compiler builds on that promise. This module teaches you to keep it, and to use tools that tell you when you have not.

!!! tip "Pass Gate (End of Phase 3)"
    You pass this module, and unlock **Phase 4**, when you can write all four stubs from a blank file, explain why an overflow check can be deleted by the optimizer, and pass the **Phase 3 Gate** (`tinykv` v2, persistent and fuzzed).

---

## Mental-Model Refresh (Python & Go → C)

- **Three different words.** *Undefined*: anything may happen. *Unspecified*: one of several valid results. *Implementation-defined*: the compiler documents its choice.
- **Go panics on a bad index; C continues.** The failure may surface much later, somewhere else.
- **Signed overflow is undefined; unsigned overflow wraps.** Check *before* the operation, not after.
- **"It works" is not evidence.** A different compiler version, flag or neighbor function can change the outcome.
- **Strict aliasing**: accessing an object through an incompatible pointer type is undefined. Use `memcpy` to reinterpret bytes; compilers optimize it well.
- **Sanitizers only see code that runs.** They need good tests, and fuzzing gives you inputs you would not have written.

---

## Blank-File Coding Prompts (Existing Stubs)

Implement each untouched stub in `vault/languages/c/11_undefined_behavior/` from scratch:

1. **`ub_catalog.c`**: a field guide
    - Write one small function per case: out-of-bounds read, use of an uninitialized value, signed overflow, oversized shift, `NULL` dereference, unsequenced modification. Select one by argument.
    - For each, record the compiler warning, the `-O0` and `-O2` results, and the sanitizer report.
2. **`integer_safety.c`**: checked arithmetic
    - Write `bool add_int(int a, int b, int *out)` with a precondition check. Compare it with `__builtin_add_overflow`.
    - Guard an allocation of `count * size` where `count` came from a file.
3. **`aliasing.c`**: reinterpreting bytes
    - Read the bits of a `float` through a cast pointer and through `memcpy`. Compare the generated assembly at `-O2`.
4. **`sanitizers.c`**: a parser worth fuzzing
    - Parse a length-prefixed record from a byte buffer. Test with Address and UndefinedBehavior sanitizers, then fuzz it with libFuzzer (Clang) or AFL++.

---

## Safety Companion Drills

- [ ] Build with `-fanalyzer` (GCC) or run `clang-tidy`, and triage every finding.
- [ ] Run one program under Valgrind and AddressSanitizer, and note what each catches that the other does not.
- [ ] Read the introduction to the [SEI CERT C Coding Standard](https://wiki.sei.cmu.edu/confluence/display/c/SEI+CERT+C+Coding+Standard) and apply five rules to your own code.
- [ ] Find out what `-D_FORTIFY_SOURCE=2` and `-fstack-protector-strong` do. They limit damage; they do not fix bugs.

---

## Module Ponder Questions

1. **Mechanism**: Why may a compiler reduce `if (x + 1 < x)` to `if (0)` for a signed `x`? *(See [Q3.3](../ponder-questions.md#q33-the-vanishing-overflow-check-11_undefined_behavior))*
2. **Failure Mode**: `malloc(count * size)` succeeds, yet the following loop overruns the buffer. How? *(See [Q3.4](../ponder-questions.md#q34-the-allocation-that-was-too-small-11_undefined_behavior))*
3. **Cross-Language Contrast**: What does Go pay to define signed overflow and check bounds? What does C get in return for not doing so?
4. **Restraint**: When are `-fwrapv` or `-fno-strict-aliasing` reasonable project decisions?

---

## Phase 3 Gate Capstone

Complete the [Phase 3 Pass Gate](../roadmap.md#phase-3-building-safe-programs): **`tinykv` v2** with your own hash map, an append-only log on disk, checksums and a fuzzed record parser.

---

[← 10 · Standard Library](../10_stdlib/index.md) · [C Hub](../index.md) · Next Module (Phase 4): [**12 · Systems Programming (POSIX) →**](../12_systems_posix/index.md)
