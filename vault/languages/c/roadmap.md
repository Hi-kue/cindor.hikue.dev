---
title: C Roadmap - First Principles to Large Codebases
date: Wednesday 23rd December 2026 18:45:00
modified_date: Wednesday 23rd December 2026 18:45:00
summary: A phased, gate-driven C curriculum covering all 29 C17 standard headers, with a thread project that grows from one file to a production-style codebase.
tags:
    - c
    - roadmap
    - systems
    - cindor
    - cindor-docs
hidden: false
is_index?: false
---

# C From First Principles → Large Codebases

This roadmap takes C from "what is a program?" to working confidently in codebases you did not write. It assumes you already program in **Python** and have started **Go**, so it skips general programming and spends its time on what C leaves to you: memory, lifetimes, the build, undefined behavior and the operating system.

!!! note "Progression Rule (Aligned with `PLAN.md`)"
    Advance when you pass the gate, not when a week ends. You are ready for the next phase when you can:

    1. Pass the phase's **Concrete Gate** from a blank file, without copying solutions.
    2. Explain the underlying mechanism without notes.
    3. Say **when not to use** the feature or pattern.

    In C there is a fourth condition: the program builds with **zero warnings** and runs with **zero sanitizer reports**.

---

## Phased Overview

| Phase | Focus | Vault Modules | Concrete Gate ("Learned" Check) |
| --- | --- | --- | --- |
| **Phase 0** | Toolchain & First Build | `compile_flags.txt`, GCC/Clang, `gdb` | Take one file through every build stage by hand and catch a planted bug with a sanitizer. |
| **Phase 1** | Core Language | `01`–`05` | Expression calculator with a tokenizer and parser, using no heap. |
| **Phase 2** | Memory & the Build Model | `06`–`08` | `tinykv` v1: an in-memory store split into a library and a program. |
| **Phase 3** | Building Safe Programs | `09`–`11` | `tinykv` v2: your own hash map, a log on disk, and a fuzzed parser. |
| **Phase 4** | Systems Programming | `12`–`14` | `tinykv` v3: a TCP server with many clients and a clean shutdown. |
| **Phase 5** | Production & Large Codebases | `15`–`17` | `tinykv` v4: pluggable storage and full tooling, plus a change to an existing project. |
| **Phase 6** | Horizons *(Deferred)* | None yet | Pick one direction: kernel, embedded, language runtimes, or Zig/Rust. |

---

## From Small to Large Codebases

Each version of the thread project, **`tinykv`**, adds the skills that the next size of codebase demands:

| Version | Scale | New Pressure | Skill It Forces |
| --- | --- | --- | --- |
| **Calculator** (Phase 1) | Small, one file | Correct types and control flow | Reading and writing plain C |
| **v1** (Phase 2) | Small, several files | Who frees what? What goes in the header? | Ownership, linkage, error convention |
| **v2** (Phase 3) | Medium | Data outlives the process, and input may be corrupt | Containers, file formats, fuzzing |
| **v3** (Phase 4) | Medium | Many clients at once, partial failure | Processes, threads, sockets, protocols |
| **v4** (Phase 5) | Medium, built like a large one | Other people must be able to change it safely | API design, tests, automation, profiling |
| **Existing project** (Phase 5) | Large | You cannot hold it all in your head | Code reading, tracing, following conventions |

---

## Phase-by-Phase Execution Plan

### Phase 0: Toolchain & First Build

- **Install** a compiler, debugger and checkers. On Ubuntu or Debian: `sudo apt install build-essential gdb clang clang-format clang-tidy valgrind cmake`.
- **Use the shared flags.** `vault/languages/c/compile_flags.txt` plays the role that `go.mod` plays in the Go track: one place for settings. GCC and Clang read it with `@`, and `clangd` picks it up in your editor. From `vault/languages/c/`:

    ```bash
    gcc @compile_flags.txt -g -fsanitize=address,undefined 01_basics/hello.c -o /tmp/hello && /tmp/hello
    ```

- **Know your standard.** This track targets **C17**. C23 is the current standard and is worth learning as you go (`nullptr`, `constexpr`, `typeof`, `<stdckdint.h>`). GCC 14 and later accept `-std=c23`; GCC 13 calls it `-std=c2x`.
- **Watch the pipeline**: preprocess (`-E`), compile (`-S`), assemble (`-c`), link.

**Pass Gate**: Produce the output of each build stage for one file and describe it. Plant an out-of-bounds write, catch it with AddressSanitizer, then step to the same line in `gdb`.

---

### Phase 1: Core Language

**Modules**: [`01_basics`](01_basics/index.md) → [`02_control_flow`](02_control_flow/index.md) → [`03_pointers_arrays`](03_pointers_arrays/index.md) → [`04_strings`](04_strings/index.md) → [`05_structs_unions`](05_structs_unions/index.md)

**Core Mental Shifts**:

- Values are bytes with a type, and nothing is initialized for you.
- Integer conversions happen silently and can change a value's meaning.
- A pointer is an address with a type. An array becomes one when you pass it.
- A string is a convention, not a type.
- Structs have a physical layout that you can predict and measure.

**Phase 1 Pass Gate**:

1. Complete every stub and drill in Modules 01 to 05.
2. From a blank file, write a **command-line calculator** that evaluates `"2 * (3 + 4) - 1"`: a tokenizer, a tagged-union token, a recursive-descent parser with precedence, and clear messages for bad input and division by zero. Use no heap allocation.
3. Draw on paper the memory for an array, a pointer into it and a struct with padding.

---

### Phase 2: Memory & the Build Model

**Modules**: [`06_memory`](06_memory/index.md) → [`07_compilation_linking`](07_compilation_linking/index.md) → [`08_error_handling`](08_error_handling/index.md)

**Core Mental Shifts**:

- Every allocation has one owner, and the API says who it is.
- The compiler sees one file at a time; the linker joins them by name.
- Errors are values you must check, and cleanup is code you must write.

**Phase 2 Pass Gate**:

1. Complete every stub and drill in Modules 06 to 08.
2. Build **`tinykv` v1**: `kv.h` and `kv.c` as a library with `set`, `get` and `delete` over a simple array or list, plus a command-line program that uses only the header. Include a `Makefile`, a status enum and documented ownership for keys and values.
3. Run it with AddressSanitizer and report no leaks, including on forced allocation failures.

---

### Phase 3: Building Safe Programs

**Modules**: [`09_data_structures`](09_data_structures/index.md) → [`10_stdlib`](10_stdlib/index.md) → [`11_undefined_behavior`](11_undefined_behavior/index.md)

**Core Mental Shifts**:

- You build your own containers, so you choose their costs.
- File input is as untrusted as network input.
- The optimizer assumes your program has no undefined behavior.

**Phase 3 Pass Gate**:

1. Complete every stub and drill in Modules 09 to 11, and tick all 29 headers below.
2. Build **`tinykv` v2**: replace the storage with your hash map and add an append-only log with a length, a checksum and a defined byte order for each record. Rebuild the map from the log at startup, and stop cleanly at a truncated final record.
3. Fuzz the record parser for at least 30 minutes with no crashes or sanitizer reports.

---

### Phase 4: Systems Programming

**Modules**: [`12_systems_posix`](12_systems_posix/index.md) → [`13_concurrency`](13_concurrency/index.md) → [`14_networking`](14_networking/index.md)

**Core Mental Shifts**:

- System calls can do part of the work, be interrupted, or fail.
- Shared memory needs a stated rule for every variable.
- A server is a set of state machines, one for each connection.

**Phase 4 Pass Gate**:

1. Complete every stub and drill in Modules 12 to 14.
2. Build **`tinykv` v3**: a length-prefixed TCP protocol served by an event loop, `fsync` with a documented durability policy, limits on message size and connections, and a clean shutdown on `SIGTERM`.
3. Test it against slow clients, partial messages, oversized lengths and abrupt disconnects. Run any threaded parts clean under ThreadSanitizer.

---

### Phase 5: Production & Large Codebases

**Modules**: [`15_optimizations`](15_optimizations/index.md) → [`16_tooling`](16_tooling/index.md) → [`17_large_codebases`](17_large_codebases/index.md)

**Core Mental Shifts**:

- Measure, change one thing, then measure again.
- Whatever the language does not enforce, your tools and conventions must.
- Reading code well is a separate skill from writing it.

**Phase 5 Pass Gate**:

1. Complete every stub and drill in Modules 15 to 17.
2. Build **`tinykv` v4**: opaque public types, a storage interface with memory and log implementations, unit and integration tests, continuous integration with GCC, Clang and sanitizers, and one measured optimization.
3. Make a change to an existing C project of at least 10,000 lines: a bug fix, test or small feature that follows its conventions and passes its test suite. Submitting it upstream is optional.
4. Write an Architecture Decision Record for the most debatable choice in `tinykv`.

---

### Phase 6: Horizons *(Deferred)*

!!! tip "Earn This Phase First"
    Leave these until `tinykv` v4 is finished, then choose one.

- **Kernel and drivers**: no standard library, strict conventions, different failure costs.
- **Embedded**: fixed memory, hardware registers, and a legitimate use for `volatile`.
- **Language runtimes**: write an interpreter with a garbage collector, or extend CPython.
- **Zig and Rust**: see which problems from this track each one solves, and what it asks in return.

---

## C17 Standard Header Coverage Map (All 29 Headers)

The Go track measures coverage against Go by Example. C has a better yardstick: its standard library is small enough to cover completely. Each header is listed once, under the module that introduces it.

| Module | Headers | Count |
| --- | --- | --- |
| [`01_basics`](01_basics/index.md) | `<stdint.h>`, `<inttypes.h>`, `<limits.h>`, `<float.h>`, `<stdbool.h>`, `<stddef.h>`, `<stdarg.h>`, `<iso646.h>` | 8 |
| [`02_control_flow`](02_control_flow/index.md) | `<ctype.h>` | 1 |
| [`03_pointers_arrays`](03_pointers_arrays/index.md) | `<stdlib.h>` *(continued in 04, 06 and 10)* | 1 |
| [`04_strings`](04_strings/index.md) | `<string.h>`, `<uchar.h>`, `<wchar.h>`, `<wctype.h>` | 4 |
| [`05_structs_unions`](05_structs_unions/index.md) | `<stdalign.h>` | 1 |
| [`07_compilation_linking`](07_compilation_linking/index.md) | `<stdnoreturn.h>`, `<tgmath.h>` | 2 |
| [`08_error_handling`](08_error_handling/index.md) | `<errno.h>`, `<assert.h>`, `<setjmp.h>` | 3 |
| [`10_stdlib`](10_stdlib/index.md) | `<stdio.h>`, `<time.h>`, `<math.h>`, `<fenv.h>`, `<complex.h>`, `<locale.h>` | 6 |
| [`12_systems_posix`](12_systems_posix/index.md) | `<signal.h>` | 1 |
| [`13_concurrency`](13_concurrency/index.md) | `<stdatomic.h>`, `<threads.h>` | 2 |

Modules 06, 09, 11 and 14 to 17 go beyond the standard library. C23 adds two headers, `<stdbit.h>` and `<stdckdint.h>`; try the second in Module 11.

---

## Daily Study Cadence (Adapted from `PLAN.md`)

1. **Block 1, Recall & Drill (60m)**: Write one or two stubs from a blank file. Predict the output *and* the sanitizer result before running.
2. **Block 2, Concept & Ponder (60m)**: Read the matching section of [Concepts to Brush Up On](concepts-to-brush-up.md) and answer two [Ponder Questions](ponder-questions.md) in writing.
3. **Block 3, Thread Project & Log (60m)**: Move the calculator or `tinykv` forward, commit, and log what you got wrong and why.

---

## Next Steps

- Close the mental-model gaps: [**Concepts to Brush Up On**](concepts-to-brush-up.md)
- Test your reasoning: [**Deep Ponder Question Bank**](ponder-questions.md)
- Start coding: [**01 · Basics**](01_basics/index.md) · [Back to C Hub](index.md)
