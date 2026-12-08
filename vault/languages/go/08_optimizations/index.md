---
title: "08 · Optimizations & Profiling"
date: Monday 7th December 2026 19:00:00
modified_date: Monday 7th December 2026 19:00:00
summary: Phase 4 module guide covering table-driven tests, testing.B benchmarks, struct alignment and padding, escape analysis with -gcflags="-m", and pprof CPU/heap/block profiling.
tags:
    - index
    - go
    - phase-4
    - optimizations
    - profiling
    - system-design
    - cindor
    - cindor-docs
hidden: false
is_index?: true
---

# 08 · Optimizations & Profiling

**Phase 4** · [Roadmap](../roadmap.md#phase-4-production-go-networking-sql-profiling-ostooling) · [Concepts Refresher](../concepts-to-brush-up.md#6-measurement-profiling-build-tooling) · [Ponder Bank](../ponder-questions.md#phase-4-production-go-networking-sql-profiling-ostooling)

## Module Objective & Pass Gate

Learn to **measure before optimizing**: write table-driven tests and benchmarks, predict where the compiler places memory, and prove one optimization with before/after numbers.

!!! tip "Pass Gate"
    You pass this module when, from blank files, you can write all three `.go` stubs plus a table-driven `testing.T` suite and `testing.B` benchmarks. You must also (1) predict `unsafe.Sizeof` for a struct before running it, (2) explain every `escapes to heap` line `-gcflags="-m"` prints for your code, and (3) show one optimization with a `pprof` profile and `-benchmem` numbers taken before and after the change.

---

## Mental-Model Refresh (Python & TypeScript → Go)

- **You can see the cost model.** In Python and JS, the VM hides allocation and layout. In Go you can ask the compiler (`-gcflags="-m"`), the runtime (`pprof`, `runtime.MemStats`) and the type system (`unsafe.Sizeof/Alignof/Offsetof`) what a line of code costs.
- **Alignment and padding**: each field sits at an offset that is a multiple of its alignment, and the struct size is rounded up to its largest field alignment. Field *order* changes the size, not the logic. Think of it as C `struct` layout, which is also how Zig lays out `extern struct`.
- **Escape analysis**: a value stays on the stack unless the compiler can't prove it dies with the function. Returning `&x`, storing in an interface, capturing in a goroutine or closure that outlives the frame, and unknown-size `make` all push it to the heap. Heap means GC pressure.
- **Benchmarks are statistics**: one run proves nothing. Use `-count`, `benchstat`, `-benchmem`, and defeat dead-code elimination by sinking results into a package-level variable.
- **Profile first**: guessing the hot path is wrong more often than right. CPU profile shows *where time goes*, heap profile shows *who allocates*, block/mutex profiles show *who waits*.

---

## Blank-File Coding Prompts (Existing Stubs)

Implement each untouched `.go` stub in `vault/languages/go/08_optimizations/` from scratch. Test and benchmark files are the learner's to create beside the stubs (`*_test.go`) when you run the drills; the stubs hold the subject code.

1. **`alignment.go`**
   - Define two structs holding the *same* fields (`bool`, `int64`, `bool`, `int32`, `bool`, `string`), one in a wasteful order and one reordered.
   - Before running anything, write down the predicted `Sizeof`, `Alignof` and each field `Offsetof` on paper. Then print them with `unsafe` and reconcile every difference.
   - Allocate a slice of 1,000,000 of each and compare `runtime.MemStats.HeapAlloc`. State in one sentence why cache-line density also speeds up iteration.
2. **`escape.go`**
   - Write 5 tiny functions that each exhibit a *different* escape cause: returning a pointer, assigning to an `interface{}` / `fmt.Println` argument, capturing in an escaping closure, sending a pointer on a channel, and a `make([]T, n)` with non-constant `n`.
   - Add one control function whose value stays on the stack. Run `go build -gcflags="-m -m"` and annotate each compiler message in a comment *after* you predicted it.
   - Refactor one escaping function so it no longer allocates (for example pass a destination buffer in) and confirm with the compiler output and `-benchmem`.
3. **`profiling.go`**
   - Build a deliberately slow workload (for example string concatenation in a loop, a map rebuilt per call, or a regex compiled inside a hot function).
   - Wire up CPU and heap profiling two ways: `runtime/pprof` to a file for a CLI run, and `net/http/pprof` behind a separate debug listener for a server.
   - Read the profile with `go tool pprof` (`top`, `list <func>`, and the flame graph/`-http` view), make **one** change, and record the before/after in a comment.

---

## Go by Example Companion Drills (1/1 Covered)

- [ ] **Testing and Benchmarking** — table-driven `testing.T` with `t.Run` subtests and `t.Helper()`, `t.Cleanup`, `t.TempDir`, `testing.B` with `b.ReportAllocs()` / `-benchmem`, `b.Loop()` (Go 1.24+) or the classic `for i := 0; i < b.N; i++` loop, plus `go test -race -cover` and a short fuzz target. Put these in `*_test.go` files next to `alignment.go`, `escape.go` and `profiling.go`.

!!! note "Beyond Go by Example"
    Go by Example only has one testing page. This module's real depth is alignment, escape analysis and `pprof`. None of these is on gobyexample.com, and all are core to Phase 5 tail-latency work.

---

## Module Ponder Questions

1. **Predict**: Why can reordering three fields inside a struct cut memory usage nearly in half without changing a single line of logic? Compute the padding by hand. *(See [Q4.4](../ponder-questions.md#q44-struct-field-alignment-padding-08_optimizations))*
2. **Mechanism**: A function returns `&Point{}` and another returns `Point{}`. Which one allocates, why can `-gcflags="-m"` say "does not escape" for an inlined version of the first, and what does inlining have to do with it?
3. **Failure Mode**: Your benchmark reports `0.3 ns/op`. What did the compiler probably do, and how do you fix the benchmark?
4. **Boundary & Restraint**: When should you *not* optimize allocations? What evidence from `pprof` do you want before touching a line, and what is the readability cost you are willing to pay?
5. **Cross-Language Contrast**: How would you look for the same kind of waste in Python (`tracemalloc`, `cProfile`) or Node (`--prof`, heap snapshots), and what can Go tell you statically that they can't?

---

## Bridge to System Design

- **Tail latency (p95/p99)** → GC pauses and allocation rate drive tail spikes. Reducing allocations on the hot path is often the cheapest p99 win. See [Q5.2](../ponder-questions.md#q52-50000-concurrent-connections-go-vs-python-vs-nodejs).
- **Capacity planning** → bytes per object × object count. Struct size directly sets how many cache entries fit in a node, linking to the cache primitive in Phase 5 ([Q5.3](../ponder-questions.md#q53-cache-stampede-singleflight)).
- **Observability** → `pprof` endpoints, benchmark baselines in CI and `-benchmem` regressions are the Go form of the SLO/measurement discipline in [`CONCEPTS.md`](https://codeberg.org/Cindor/cindor-docs/src/branch/main/CONCEPTS.md) and [System Design](../../../system-design/index.md).
- **Thread project** → this module supplies the *measured optimization* required by the Phase 4 gate on the URL shortener.

---

[← 12 · Databases](../12_databases/index.md) · [Go Hub](../index.md) · Next Module (Phase 4): [**13 · Tooling, OS & Builds →**](../13_tooling/index.md)
