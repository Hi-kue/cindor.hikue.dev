---
title: "08 · Error Handling"
date: Wednesday 23rd December 2026 18:45:00
modified_date: Wednesday 23rd December 2026 18:45:00
summary: Phase 2 module guide covering return codes, errno, error propagation, cleanup on failure and assertions.
tags:
    - index
    - c
    - phase-2
    - errors
    - errno
    - cindor
    - cindor-docs
hidden: false
is_index?: true
---

# 08 · Error Handling

**Phase 2** · [Roadmap](../roadmap.md#phase-2-memory-the-build-model) · [Concepts Refresher](../concepts-to-brush-up.md#6-strings-errors-contracts) · [Ponder Bank](../ponder-questions.md#phase-2-memory-the-build-model)

## Module Objective & Pass Gate

C has no exceptions and no `error` type. You choose a convention, apply it everywhere, and make ignoring an error look wrong.

!!! tip "Pass Gate (End of Phase 2)"
    You pass this module, and unlock **Phase 3**, when you can write all four stubs from a blank file, make a multi-step function release everything on every failure path, and pass the **Phase 2 Gate** (`tinykv` as a multi-file library).

---

## Mental-Model Refresh (Python & Go → C)

- **Go's `(value, err)` becomes a status return plus an out parameter**: `Status kv_get(const Kv *kv, const char *key, Value *out)`.
- **`errno` is only meaningful after a failure**, and only when the function's documentation says it sets it. Save it at once, because the next call may overwrite it.
- **Conventions vary by function.** `malloc` returns `NULL`, POSIX calls return `-1`, and pthreads functions return the error number directly. Read the man page's RETURN VALUE section every time.
- **Assertions are for bugs, errors are for the world.** `assert` vanishes under `NDEBUG`, so never put required work or input validation in one.
- **Libraries report; programs decide.** A library that calls `exit` takes the decision away from its caller.

---

## Blank-File Coding Prompts (Existing Stubs)

Implement each untouched stub in `vault/languages/c/08_error_handling/` from scratch:

1. **`return_codes.c`**: a project-wide status type
    - Define an enum with `OK = 0`, a `status_str` function, and two layers of calls that propagate failures. Try `__attribute__((warn_unused_result))`.
2. **`errno_lib.c`**: system errors
    - Fail to open a file in three ways (missing, no permission, is a directory) and print each reason with `strerror`.
    - Show `errno` being overwritten by an intervening call, then fix it.
3. **`cleanup.c`**: partial failure
    - Acquire three resources. Add a "fail at step N" switch and prove with AddressSanitizer that every path is clean.
    - Check the result of `fclose` on a file you wrote, and explain what it can report.
4. **`assertions.c`**: invariants
    - Assert preconditions at run time and a struct size at compile time with `_Static_assert`. Rebuild with `-DNDEBUG` and note what changed.

---

## Standard Header Companion Drills

- [ ] **`<errno.h>`**: `errno`, `ENOENT`, `EACCES`, `EINTR` (`errno_lib.c`).
- [ ] **`<assert.h>`**: `assert` and `static_assert` (`assertions.c`).
- [ ] **`<setjmp.h>`**: read about `setjmp`/`longjmp` and why it skips your cleanup (`cleanup.c`).

---

## Module Ponder Questions

1. **Failure Mode**: Why can a disk-full error first appear at `fclose`? *(See [Q2.5](../ponder-questions.md#q25-the-error-you-find-at-fclose-08_error_handling))*
2. **Mechanism**: How can `errno` be usable from several threads if it looks like a global?
3. **Cross-Language Contrast**: What does Go's `%w` wrapping provide that a status enum loses, and how could you recover some of it?
4. **Restraint**: Should a program try to recover from a failed 32-byte `malloc`? When does your answer change?

---

## Phase 2 Gate Capstone

Complete the [Phase 2 Pass Gate](../roadmap.md#phase-2-memory-the-build-model): **`tinykv` v1**, an in-memory key-value store split into a library and a command-line program.

---

[← 07 · Preprocessor, Headers & Linking](../07_compilation_linking/index.md) · [C Hub](../index.md) · Next Module (Phase 3): [**09 · Data Structures →**](../09_data_structures/index.md)
