---
title: Go Learning Vault
date: Monday 7th December 2026 18:30:00
modified_date: Monday 7th December 2026 18:30:00
summary: Central hub for Go mastery in Cindor Docs — phased roadmap, Python/TypeScript concept refreshers, Socratic ponder questions, and 13 recall-first topic modules.
tags:
    - index
    - cindor
    - cindor-docs
    - languages
    - go
status: new
hidden: false
is_index?: true
---

# Go Learning Vault

Welcome to the Go-first mastery track. This curriculum is designed for a developer who already has working fluency in **Python** and **TypeScript**, wants to build deep, automatic fluency in **Go**, and then wants to bridge directly into **System Design implemented in Go**.

!!! tip "How to Use This Vault (Recall-First Rule)"
    Every numbered folder (`01_basics` through `13_tooling`) pairs a conceptual Markdown guide (`index.md`) with **blank `.go` stub files** that live directly alongside it in the repository.

    - Read the mental-model refresher and coding prompts first — **never** copy-paste solutions.
    - Implement each `.go` stub from a blank file without autocomplete hiding the syntax.
    - Run `go vet ./...` and `go test -race ./...`, then answer the module's **Ponder Questions** out loud or in writing before moving on.

---

## Core Curriculum Pillars

Start here before diving into the module folders:

<div class="grid cards" markdown>

-   :lucide-map:{ .lg .middle } __Phased Roadmap__

    ---

    Phases 0–6 with concrete mastery gates, the evolving **URL Shortener** thread project, a complete **85-topic `gobyexample.com` coverage matrix**, and the deferred MyGo/polyglot horizon.

    [:lucide-arrow-right: Open the roadmap](roadmap.md)

-   :lucide-brain-circuit:{ .lg .middle } __Concepts to Brush Up On__

    ---

    The six mental-model shifts from Python and TypeScript to Go: memory layout, value semantics, structural interfaces, explicit errors, CSP concurrency, streaming I/O, OS/CLI primitives and profiling.

    [:lucide-arrow-right: Read the refreshers](concepts-to-brush-up.md)

-   :lucide-message-circle-question:{ .lg .middle } __Deep Ponder Question Bank__

    ---

    The **5-Lens Ponder Rubric** (`Predict`, `Mechanism`, `Failure Mode`, `Cross-Language Contrast`, `Boundary & Restraint`) and phased Socratic questions with collapsible hints.

    [:lucide-arrow-right: Start pondering](ponder-questions.md)

</div>

---

## Module Directory (13 Hands-On Folders)

Modules are listed in folder order with their assigned learning phase so you always know *when* to tackle them:

| Folder | Module | Phase | Existing Stubs |
| --- | --- | --- | --- |
| `01_basics` | [01 · Basics](01_basics/index.md) | Phase 1 | `hello.go`, `types.go`, `variables.go`, `constants.go`, `functions.go` |
| `02_control_flow` | [02 · Control Flow](02_control_flow/index.md) | Phase 1 | `loops.go`, `statements.go`, `switch.go` |
| `03_data_structures` | [03 · Data Structures](03_data_structures/index.md) | Phase 1 | `arrays.go`, `slices.go`, `maps.go` |
| `04_pointers_structs` | [04 · Pointers, Structs & Memory](04_pointers_structs/index.md) | Phase 1 | `pointers.go`, `structs.go`, `memory.go` |
| `05_interfaces` | [05 · Interfaces](05_interfaces/index.md) | Phase 2 | `interfaces.go` |
| `06_concurrency` | [06 · Concurrency](06_concurrency/index.md) | Phase 3 | `goroutines.go`, `channels.go` |
| `07_error_handling` | [07 · Error Handling](07_error_handling/index.md) | Phase 2 | `basic_errors.go`, `custom_errors.go`, `sentinel_errors.go`, `panics.go` |
| `08_optimizations` | [08 · Optimizations & Profiling](08_optimizations/index.md) | Phase 4 | `alignment.go`, `escape.go`, `profiling.go` |
| `09_generics` | [09 · Generics](09_generics/index.md) | Phase 2 | `type_params.go`, `constraints.go` |
| `10_stdlib` | [10 · Standard Library](10_stdlib/index.md) | Phase 3 | `context_lib.go`, `io_lib.go`, `json_lib.go`, `math_lib.go` |
| `11_networking_http` | [11 · Networking & HTTP](11_networking_http/index.md) | Phase 4 | `client.go`, `server.go`, `middleware.go` |
| `12_databases` | [12 · Databases (`database/sql`)](12_databases/index.md) | Phase 4 | `sqlite.go`, `postgres.go`, `mariadb.go` |
| `13_tooling` | [13 · Tooling, OS & Builds](13_tooling/index.md) | Phase 4 | `tags.go`, `Makefile`, `Justfile`, `Dockefile` |

!!! note "Study Order vs. Folder Numbering"
    Notice that **Phase 2** studies `05_interfaces`, `07_error_handling`, and `09_generics` *before* **Phase 3** jumps into `06_concurrency` and `10_stdlib`, and **Phase 4** pairs `08_optimizations` with `11_networking_http`, `12_databases`, and `13_tooling`. Mastering interfaces and explicit error values first makes concurrent and I/O-heavy Go dramatically clearer.

---

## Companion References & Cross-Links

- [Go by Example](https://gobyexample.com/) — All 85 canonical examples are cross-mapped inside the [Roadmap](roadmap.md#complete-gobyexamplecom-coverage-map-all-85-topics) and embedded as companion drills across Modules `01`–`13`.
- [Global Resource List (`RESOURCE.md`)](https://codeberg.org/Cindor/cindor-docs/src/branch/main/RESOURCE.md) — Official Go docs, *Learn Go with Tests*, *Go 101*, Dave Cheney's essays, and curated Go courses/books.
- [System Design Hub](../../system-design/index.md) & [System Design Concepts (`CONCEPTS.md`)](https://codeberg.org/Cindor/cindor-docs/src/branch/main/CONCEPTS.md) — Where Phase 5 carries your Go skills next.
- [Study Routine (`PLAN.md`)](https://codeberg.org/Cindor/cindor-docs/src/branch/main/PLAN.md) — Daily recall-first study blocks, AI usage guardrails, and engineering journal templates.
- [Languages Index](../index.md)
