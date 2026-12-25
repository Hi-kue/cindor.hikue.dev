---
title: "10 · Standard Library"
date: Wednesday 23rd December 2026 18:45:00
modified_date: Wednesday 23rd December 2026 18:45:00
summary: Phase 3 module guide covering buffered I/O, binary files, time, random numbers and floating-point math in the C standard library.
tags:
    - index
    - c
    - phase-3
    - stdlib
    - io
    - cindor
    - cindor-docs
hidden: false
is_index?: true
---

# 10 · Standard Library

**Phase 3** · [Roadmap](../roadmap.md#phase-3-building-safe-programs) · [Concepts Refresher](../concepts-to-brush-up.md#6-strings-errors-contracts) · [Ponder Bank](../ponder-questions.md#phase-3-building-safe-programs)

## Module Objective & Pass Gate

The C standard library is small enough to know completely. Learn what it contains, what it leaves out, and which functions to avoid.

!!! tip "Pass Gate"
    You pass this module when you can write all four stubs from a blank file, process a file larger than memory in constant space, and tick every header in the [coverage map](../roadmap.md#c17-standard-header-coverage-map-all-29-headers).

---

## Mental-Model Refresh (Python & Go → C)

- **`FILE *` is a buffered stream**, similar to `bufio` around a Go `os.File`. Data may sit in your process until `fflush` or `fclose`.
- **`fgetc` returns `int`, not `char`**, so that `EOF` is distinct from every byte value.
- **`feof` reports the past.** It becomes true only after a read fails. Loop on the read's return value instead.
- **`gets` was removed in C11** because it cannot be used safely. Avoid `scanf("%s")` without a width for the same reason. Read a line, then parse it.
- **`rand` is not for security.** On Linux, use `getrandom` for keys and tokens.
- **The library stops at files and streams.** Directories, processes and sockets come from POSIX (Modules 12 and 14).

---

## Blank-File Coding Prompts (Existing Stubs)

Implement each untouched stub in `vault/languages/c/10_stdlib/` from scratch:

1. **`stdio_lib.c`**: streams
    - Write a `wc` clone that counts lines, words and bytes with `fread` in fixed-size chunks. Compare your output with the real tool.
    - Read lines of any length with `fgets` and a growing buffer.
    - Write a record to a binary file with an explicit byte order, then read it back and validate it.
2. **`time_lib.c`**: clocks and calendars
    - Format the current time as ISO 8601 with `strftime`. Measure elapsed time with `clock_gettime(CLOCK_MONOTONIC)` and say why wall time is wrong for this.
3. **`random_lib.c`**: pseudo-random numbers
    - Seed a generator for reproducible tests, produce a range without modulo bias, and shuffle an array.
4. **`math_lib.c`**: floating point
    - Link with `-lm`. Explore `NAN`, `INFINITY`, and `isnan`, and sum many small numbers naively and with Kahan summation.

---

## Standard Header Companion Drills

- [ ] **`<stdio.h>`**: `fopen`, `fread`, `fwrite`, `fgets`, `fseek`, `setvbuf` (`stdio_lib.c`).
- [ ] **`<stdlib.h>` part 4**: `exit`, `atexit`, `getenv`, `rand` (`random_lib.c`).
- [ ] **`<time.h>`**: `time`, `gmtime`, `strftime`, `clock` (`time_lib.c`).
- [ ] **`<math.h>`, `<fenv.h>`, `<complex.h>`**: rounding, exceptions, complex numbers (`math_lib.c`).
- [ ] **`<locale.h>`**: how the locale changes decimal points in `printf` and `strtod` (`stdio_lib.c`).

---

## Module Ponder Questions

1. **Predict**: Why does `while (!feof(f))` usually process the last line twice? *(See [Q3.2](../ponder-questions.md#q32-the-feof-loop-10_stdlib))*
2. **Mechanism**: Your program prints without a newline, then crashes, and the text never appears. Where was it?
3. **Failure Mode**: What goes wrong with `char c; while ((c = fgetc(f)) != EOF)`? Consider signed and unsigned `char`.
4. **Cross-Language Contrast**: Which parts of Go's `io` package have no C counterpart, and what do C programs do instead?

---

[← 09 · Data Structures](../09_data_structures/index.md) · [C Hub](../index.md) · Next Module: [**11 · Undefined Behavior & Safety →**](../11_undefined_behavior/index.md)
