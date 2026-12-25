---
title: "01 · Basics"
date: Monday 7th December 2026 18:30:00
modified_date: Monday 7th December 2026 18:30:00
summary: Phase 1 module guide covering Go packages, values, variables, untyped constants, iota enums, functions, closures, recursion, and UTF-8 strings vs. runes.
tags:
    - index
    - go
    - phase-1
    - basics
    - cindor
    - cindor-docs
hidden: false
is_index?: true
---

# 01 · Basics

**Phase 1** · [Roadmap](../roadmap.md#phase-1-core-syntax-data-structures-memory-model) · [Concepts Refresher](../concepts-to-brush-up.md#1-memory-values-data-layout) · [Ponder Bank](../ponder-questions.md#phase-1-syntax-data-structures-memory-model)

## Module Objective & Pass Gate

Build clean muscle memory for Go's static type system, zero values, untyped constants, `iota` enums, multi-value function signatures, closures, and UTF-8 string/rune semantics without falling back on Python or TypeScript habits.

!!! tip "Pass Gate"
    You pass this module when you can write all five `.go` stubs and companion drills from a blank file without autocomplete, explain why `len("é") != 1`, explain untyped vs. typed constants, and predict closure capture behavior before running `go run`.

---

## Mental-Model Refresh (Python & TypeScript → Go)

- **Zero values instead of `None`/`undefined`**: Every declared variable (`var n int`, `var s string`, `var ok bool`) initializes deterministically to its zero value (`0`, `""`, `false`).
- **No implicit numeric coercions**: Go refuses `int + float64` or `int32 + int64` without an explicit conversion (`float64(n)`). *Untyped constants* (`const pi = 3.14159`), however, hold arbitrary precision at compile time and adapt to the target type where used.
- **Exported vs. unexported visibility**: There is no `public`/`private` keyword — an uppercase first letter (`ParseLine`) is exported across packages; lowercase (`parseLine`) is package-private.
- **UTF-8 strings vs. runes**: A Go `string` is an immutable byte sequence (`[]byte` view), **not** an array of characters (Python) or UTF-16 code units (JS/TS). Indexing `s[i]` yields a `byte`; iterating `for i, r := range s` decodes UTF-8 `rune` (`int32`) code points.
- **Closures capture variables by reference**: Just like JS/Python closures, capturing a local variable lets it outlive its function frame (escaping to the heap).

---

## Blank-File Coding Prompts (Existing Stubs)

Implement each untouched `.go` stub in `vault/languages/go/01_basics/` from scratch:

1. **`hello.go`** *(Maps to: Hello World)*
   - Build a minimal executable entry point (`package main`, `func main()`) that prints a greeting along with your Go runtime version (`runtime.Version()`) and target OS/architecture (`runtime.GOOS`, `runtime.GOARCH`).
   - Run it three ways: `go run hello.go`, `go build`, and `go vet`.
2. **`types.go`** *(Maps to: Values, Strings and Runes)*
   - Demonstrate Go's core value types (`bool`, `int`/`int64`/`uint8`, `float64`, `byte`, `rune`, `string`) and explicit conversions between numeric types.
   - Take a multi-byte UTF-8 string containing ASCII, accented Latin (`"café"`), and an emoji (`"🚀"`). Print its byte length (`len(s)`), its rune count (`utf8.RuneCountInString(s)`), raw bytes via indexing, and decoded `(byteOffset, rune, utf8.RuneLen)` pairs using `for range`.
3. **`variables.go`** *(Maps to: Variables)*
   - Contrast `var` declarations (zero-initialized and explicit type), short variable declarations (`:=`), multi-variable assignment/swapping (`a, b = b, a`), and block shadowing (`:=` inside an inner `{}` block vs. outer scope).
   - Verify with `go vet` and prove to yourself why unused local variables are compile-time errors in Go.
4. **`constants.go`** *(Maps to: Constants, Enums)*
   - Define untyped numeric constants and show how one untyped constant can be assigned to both `int64` and `float64` without a cast, whereas a typed constant cannot.
   - Define a typed **LogLevel enum** (`type LogLevel int`) using `const` + `iota` (`Debug`, `Info`, `Warn`, `Error`), plus a byte-size bitmask (`KB`, `MB`, `GB` using `1 << (10 * iota)`), and attach a `String() string` method for readable printing.
5. **`functions.go`** *(Maps to: Functions, Multiple Return Values, Variadic Functions, Closures, Recursion)*
   - Write a function returning **multiple values** (e.g., `divMod(a, b int) (int, int, bool)`), a **variadic function** (`sum(nums ...int) int`) called both with inline arguments and an unpacked slice (`nums...`), a **closure factory** (`makeCounter(start int) func() int`) returning two independent counters, and a clean **recursive** function (e.g., factorial or recursive directory/tree depth) alongside a note on when iteration is safer in Go (no tail-call optimization).

---

## Go by Example Companion Drills (11/11 Covered)

Check off every mapped [`gobyexample.com`](https://gobyexample.com/) topic for this module as you verify it in your stubs or quick scratch tests:

- [ ] **Hello World** — compile & run `package main` (`hello.go`).
- [ ] **Values** — string concatenation, integer vs. float division, boolean short-circuiting (`types.go`).
- [ ] **Variables** — zero values, `var` vs. `:=`, multi-declaration (`variables.go`).
- [ ] **Constants** — arbitrary-precision untyped constants vs. typed constants (`constants.go`).
- [ ] **Enums** — typed `int` enum with `iota` + `String()` method (`constants.go`).
- [ ] **Functions** — typed parameters, shared-type shorthand `(a, b int)` (`functions.go`).
- [ ] **Multiple Return Values** — comma-ok / `(value, err)` idioms and `_` blank identifier (`functions.go`).
- [ ] **Variadic Functions** — `...T` parameters and forwarding `slice...` (`functions.go`).
- [ ] **Closures** — stateful closure factory & observing shared captured state (`functions.go`).
- [ ] **Recursion** — recursive function & self-referencing closure (`var fib func(int) int`) (`functions.go`).
- [ ] **Strings and Runes** — `len` bytes vs. `utf8.RuneCountInString`, `utf8.DecodeRuneInString`, and `for range` over UTF-8 (`types.go`).

---

## Module Ponder Questions

Apply the [5-Lens Ponder Rubric](../ponder-questions.md#the-5-lens-ponder-rubric):

1. **Predict & Contrast**: In `"a🚀b"`, what are the exact byte indices yielded by `for i, r := range "a🚀b"`, and why is Go's UTF-8 design faster for network/JSON I/O than Python's or JS's string representation? *(See [Q1.3](../ponder-questions.md#q13-utf-8-bytes-vs-runes-01_basics))*
2. **Mechanism**: Why does Go allow `const huge = 1 << 100` to compile even though no 64-bit integer can hold `1 << 100`, and when does the compiler reject it?
3. **Failure Mode**: Because Go has **no guaranteed tail-call optimization (TCO)**, what happens to a goroutine's stack if you write a deeply recursive parser over untrusted input?
4. **Restraint**: Why does Go forbid unused local variables and unused imports as hard compile errors instead of warnings?

---

[Go Hub](../index.md) · Next Module: [**02 · Control Flow →**](../02_control_flow/index.md)
