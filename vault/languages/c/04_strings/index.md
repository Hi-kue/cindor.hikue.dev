---
title: "04 · Strings & Buffers"
date: Wednesday 23rd December 2026 18:45:00
modified_date: Wednesday 23rd December 2026 18:45:00
summary: Phase 1 module guide covering NUL-terminated strings, buffer sizing, safe formatting, number parsing and UTF-8 bytes.
tags:
    - index
    - c
    - phase-1
    - strings
    - buffers
    - cindor
    - cindor-docs
hidden: false
is_index?: true
---

# 04 · Strings & Buffers

**Phase 1** · [Roadmap](../roadmap.md#phase-1-core-language) · [Concepts Refresher](../concepts-to-brush-up.md#6-strings-errors-contracts) · [Ponder Bank](../ponder-questions.md#phase-1-core-language)

## Module Objective & Pass Gate

C has no string type. It has a convention: bytes in an array, ending in a zero byte. Every string function trusts that convention, and buffer overflows happen when it is broken.

!!! tip "Pass Gate"
    You pass this module when you can write all four stubs from a blank file, account for the terminator in every buffer size, and parse an integer from untrusted text while detecting empty input, trailing junk and overflow.

---

## Mental-Model Refresh (Python & Go → C)

- **`strlen` walks the string.** It is O(n) every call, unlike `len(s)` in Go or Python. Calling it in a loop condition can make a linear loop quadratic.
- **Capacity and length are different numbers**, and you track both. `"abc"` needs 4 bytes.
- **String literals are read-only.** `char *s = "hi"; s[0] = 'H';` is undefined behavior. `char s[] = "hi";` makes a writable copy.
- **`==` compares addresses.** Use `strcmp`, which returns `0` for equal.
- **`strncpy` is not a safe `strcpy`.** It may leave the result unterminated. Prefer `snprintf` and check its return value for truncation.
- **C strings cannot contain a zero byte.** Binary data needs an explicit length and the `mem*` functions.

---

## Blank-File Coding Prompts (Existing Stubs)

Implement each untouched stub in `vault/languages/c/04_strings/` from scratch:

1. **`strings.c`**: rebuild the basics
    - Implement your own `strlen`, `strcmp`, `strchr` and a bounded copy that always terminates and reports truncation. Test against the library versions.
2. **`buffers.c`**: sized output
    - Build a path from two parts with `snprintf` into a fixed buffer, and treat truncation as an error.
    - Define a `{ const char *ptr; size_t len; }` string view, and print it with `%.*s`.
3. **`parsing.c`**: untrusted text to values
    - Wrap `strtol` in `bool parse_int(const char *s, int *out)` that checks `errno`, the end pointer and the range. Explain why `atoi` cannot do this.
    - Split a `key=value` line without modifying the input, then compare with `strtok`.
4. **`unicode.c`**: bytes versus characters
    - Count bytes and code points in `"café🚀"` by skipping UTF-8 continuation bytes. Compare with Go's `rune` loop.

---

## Standard Header Companion Drills

- [ ] **`<string.h>`**: `str*` and `mem*` families, and `memcpy` versus `memmove` on overlap (`strings.c`).
- [ ] **`<stdlib.h>` part 2**: `strtol`, `strtoull`, `strtod` (`parsing.c`).
- [ ] **`<uchar.h>`, `<wchar.h>`, `<wctype.h>`**: know what they offer and why many programs keep plain UTF-8 `char` instead (`unicode.c`).

---

## Module Ponder Questions

1. **Failure Mode**: `strncpy(dst, src, sizeof dst)` compiles cleanly. For which `src` does the next `strlen(dst)` read out of bounds? *(See [Q1.5](../ponder-questions.md#q15-strncpy-and-the-missing-terminator-04_strings))*
2. **Mechanism**: What does `snprintf` return when the output does not fit, and how does that enable a measure-then-allocate pattern?
3. **Failure Mode**: Why is `printf(user_input)` a security hole and `printf("%s", user_input)` not?
4. **Cross-Language Contrast**: What does Go gain by storing a length with each string, and what does it pay?

---

[← 03 · Pointers & Arrays](../03_pointers_arrays/index.md) · [C Hub](../index.md) · Next Module: [**05 · Structs, Unions & Enums →**](../05_structs_unions/index.md)
