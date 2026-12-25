---
title: C Learning Vault
date: Wednesday 23rd December 2026 18:45:00
modified_date: Wednesday 23rd December 2026 18:45:00
summary: Central hub for learning C from first principles - phased roadmap, concept refreshers, ponder questions and 17 recall-first modules, from a first program to large codebases.
tags:
    - index
    - cindor
    - cindor-docs
    - languages
    - c
status: new
hidden: false
is_index?: true
---

# C Learning Vault

Learn C from first principles, then keep going until you can work in codebases of any size. The track has the same layout as the [Go vault](../go/index.md): a hub, a roadmap, concept refreshers, a question bank, and numbered modules with blank files for you to fill in.

!!! tip "How to Use This Vault (Recall-First Rule)"
    Every numbered folder pairs a guide (`index.md`) with **blank stub files** next to it.

    - Read the refresher and the prompts, then write each stub without copying a solution.
    - Build with the shared warnings and sanitizers. From `vault/languages/c/`:

        ```bash
        gcc @compile_flags.txt -g -fsanitize=address,undefined 01_basics/hello.c -o /tmp/hello && /tmp/hello
        ```

    - Fix every warning, then answer the module's **Ponder Questions** before moving on.

---

## Core Curriculum Pillars

<div class="grid cards" markdown>

-   :lucide-map:{ .lg .middle } __Phased Roadmap__

    ---

    Phases 0–6 with pass gates, the **`tinykv`** thread project that grows from one file to a networked server, and a map of all 29 C17 standard headers.

    [:lucide-arrow-right: Open the roadmap](roadmap.md)

-   :lucide-brain-circuit:{ .lg .middle } __Concepts to Brush Up On__

    ---

    Seven mental models: bytes and objects, pointers, ownership, the compilation model, undefined behavior, contracts and the operating system.

    [:lucide-arrow-right: Read the refreshers](concepts-to-brush-up.md)

-   :lucide-message-circle-question:{ .lg .middle } __Deep Ponder Question Bank__

    ---

    The **5-Lens Ponder Rubric** and 22 questions with collapsible hints, grouped by phase.

    [:lucide-arrow-right: Start pondering](ponder-questions.md)

</div>

---

## Module Directory (17 Hands-On Folders)

Folder order is study order. The one exception is `16_tooling`, which you should dip into as soon as you need a `Makefile` or a debugger.

| Folder | Module | Phase | Existing Stubs |
| --- | --- | --- | --- |
| `01_basics` | [01 · Basics](01_basics/index.md) | Phase 1 | `hello.c`, `types.c`, `variables.c`, `constants.c`, `operators.c`, `functions.c` |
| `02_control_flow` | [02 · Control Flow](02_control_flow/index.md) | Phase 1 | `statements.c`, `loops.c`, `switch.c`, `goto_cleanup.c` |
| `03_pointers_arrays` | [03 · Pointers & Arrays](03_pointers_arrays/index.md) | Phase 1 | `pointers.c`, `arrays.c`, `pointer_arithmetic.c`, `function_pointers.c` |
| `04_strings` | [04 · Strings & Buffers](04_strings/index.md) | Phase 1 | `strings.c`, `buffers.c`, `parsing.c`, `unicode.c` |
| `05_structs_unions` | [05 · Structs, Unions & Enums](05_structs_unions/index.md) | Phase 1 | `structs.c`, `enums.c`, `unions.c`, `bitfields.c` |
| `06_memory` | [06 · Memory & Ownership](06_memory/index.md) | Phase 2 | `storage.c`, `heap.c`, `ownership.c`, `arena.c` |
| `07_compilation_linking` | [07 · Preprocessor, Headers & Linking](07_compilation_linking/index.md) | Phase 2 | `macros.c`, `mathx.h`, `mathx.c`, `main.c`, `linkage.c` |
| `08_error_handling` | [08 · Error Handling](08_error_handling/index.md) | Phase 2 | `return_codes.c`, `errno_lib.c`, `cleanup.c`, `assertions.c` |
| `09_data_structures` | [09 · Data Structures](09_data_structures/index.md) | Phase 3 | `dynamic_array.c`, `linked_list.c`, `hash_map.c`, `generic_containers.c` |
| `10_stdlib` | [10 · Standard Library](10_stdlib/index.md) | Phase 3 | `stdio_lib.c`, `time_lib.c`, `random_lib.c`, `math_lib.c` |
| `11_undefined_behavior` | [11 · Undefined Behavior & Safety](11_undefined_behavior/index.md) | Phase 3 | `ub_catalog.c`, `integer_safety.c`, `aliasing.c`, `sanitizers.c` |
| `12_systems_posix` | [12 · Systems Programming (POSIX)](12_systems_posix/index.md) | Phase 4 | `files.c`, `processes.c`, `signals.c`, `memory_mapping.c` |
| `13_concurrency` | [13 · Concurrency](13_concurrency/index.md) | Phase 4 | `threads.c`, `mutexes.c`, `condition_vars.c`, `atomics.c` |
| `14_networking` | [14 · Networking](14_networking/index.md) | Phase 4 | `tcp_client.c`, `tcp_server.c`, `event_loop.c`, `protocol.c` |
| `15_optimizations` | [15 · Optimization & Profiling](15_optimizations/index.md) | Phase 5 | `alignment.c`, `cache.c`, `profiling.c`, `assembly.c` |
| `16_tooling` | [16 · Tooling, Testing & Builds](16_tooling/index.md) | Phase 5 | `Makefile`, `CMakeLists.txt`, `Justfile`, `Dockerfile`, `test_runner.c` |
| `17_large_codebases` | [17 · Architecture & Large Codebases](17_large_codebases/index.md) | Phase 5 | `opaque.h`, `opaque.c`, `vtable.c`, `plugin.c`, `code_reading.md` |

---

## Which Phases for Which Codebase?

| Goal | Complete | You Can Then |
| --- | --- | --- |
| **Small** programs | Phases 0–2 | Write multi-file tools with clear ownership and clean error handling |
| **Medium** codebases | Phases 3–4 | Build libraries and servers that survive bad input and partial failure |
| **Large** codebases | Phase 5 | Design stable APIs, automate quality checks, and find your way in code you did not write |

---

## Companion References & Cross-Links

- [Books & References](00_books/index.md): what to read, and when.
- [cppreference: C](https://en.cppreference.com/w/c): the everyday language and library reference.
- [Linux man pages](https://man7.org/linux/man-pages/): the contract for every system call.
- [Compiler Explorer](https://godbolt.org/): see the assembly for any snippet.
- [Go Learning Vault](../go/index.md): the sibling track, useful for contrast.
- [Study Routine (`PLAN.md`)](https://codeberg.org/Cindor/cindor-docs/src/branch/main/PLAN.md): daily blocks and AI usage rules.
- [Languages Index](../index.md)
