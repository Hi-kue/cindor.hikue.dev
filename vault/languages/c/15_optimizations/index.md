---
title: "15 · Optimization & Profiling"
date: Wednesday 23rd December 2026 18:45:00
modified_date: Wednesday 23rd December 2026 18:45:00
summary: Phase 5 module guide covering benchmarking, cache behavior, data layout, profiling and reading compiler output.
tags:
    - index
    - c
    - phase-5
    - performance
    - profiling
    - cindor
    - cindor-docs
hidden: false
is_index?: true
---

# 15 · Optimization & Profiling

**Phase 5** · [Roadmap](../roadmap.md#phase-5-production-large-codebases) · [Concepts Refresher](../concepts-to-brush-up.md#1-the-machine-model-bytes-objects) · [Ponder Bank](../ponder-questions.md#phase-5-production-large-codebases)

## Module Objective & Pass Gate

C makes speed possible, not automatic. Learn to measure first, then to change the data layout or algorithm that the measurement points to.

!!! tip "Pass Gate"
    You pass this module when you can write all four stubs from a blank file and present one real improvement to `tinykv` with before and after numbers, a profile, and an explanation of the cause.

---

## Mental-Model Refresh (Python & Go → C)

- **Benchmark optimized builds.** `-O0` numbers say little about `-O2` behavior. Add `-g`, which does not change the optimization level, so that profiles show names.
- **The optimizer deletes unused work.** If a benchmark takes zero time, its result was probably never used. Go's `testing.B` has the same trap; C has no built-in harness.
- **Memory access dominates many programs.** A main-memory access costs on the order of a hundred times an L1 cache hit. Contiguous data wins.
- **`inline` and `register` are hints at most.** `restrict` is a promise, and breaking it is undefined behavior.
- **Profile, don't guess.** `perf` plays the role `pprof` plays in Go.

---

## Blank-File Coding Prompts (Existing Stubs)

Implement each untouched stub in `vault/languages/c/15_optimizations/` from scratch:

1. **`alignment.c`**: smaller structs
    - Reorder a struct to remove padding, then measure a scan over ten million of them in each layout.
2. **`cache.c`**: access patterns
    - Sum a large matrix by row and by column. Compare an array of structs with a struct of arrays when only one field is read.
3. **`profiling.c`**: find the hotspot
    - Write a program with one deliberately slow function. Find it with `perf record` and `perf report`, fix it and measure again. Report a median over several runs.
4. **`assembly.c`**: read the output
    - Compare a summing loop at `-O0`, `-O2` and `-O3`, locally with `-S` or on [Compiler Explorer](https://godbolt.org/). Identify inlining and vectorization.

---

## Companion Drills

- [ ] Compare `-O2`, `-O3`, `-march=native` and `-flto` on `tinykv`. Record which changes exceed the noise.
- [ ] Count allocations in a hot path, then remove them with the arena from Module 06.
- [ ] Collect cache and branch misses with `perf stat`.

---

## Module Ponder Questions

1. **Predict**: Row-wise and column-wise sums do the same additions. Why can one be several times slower? *(See [Q5.1](../ponder-questions.md#q51-same-work-different-speed-15_optimizations))*
2. **Mechanism**: What does `restrict` let the compiler do in `void add(float *a, const float *b, size_t n)`?
3. **Failure Mode**: Your microbenchmark improved by 40% and the application did not change. Give two explanations.
4. **Restraint**: What would make you reject a 5% speedup?

---

[← 14 · Networking](../14_networking/index.md) · [C Hub](../index.md) · Next Module: [**16 · Tooling, Testing & Builds →**](../16_tooling/index.md)
