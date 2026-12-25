---
title: "02 · Control Flow"
date: Monday 7th December 2026 18:30:00
modified_date: Monday 7th December 2026 18:30:00
summary: Phase 1 module guide covering Go's unified for loop, short-statement conditionals, no-fallthrough and type switches, range over built-ins, and Go 1.23+ iter.Seq push iterators.
tags:
    - index
    - go
    - phase-1
    - control-flow
    - cindor
    - cindor-docs
hidden: false
is_index?: true
---

# 02 · Control Flow

**Phase 1** · [Roadmap](../roadmap.md#phase-1-core-syntax-data-structures-memory-model) · [Concepts Refresher](../concepts-to-brush-up.md#2-type-system-idioms-composition-without-inheritance) · [Ponder Bank](../ponder-questions.md#phase-1-syntax-data-structures-memory-model)

## Module Objective & Pass Gate

Master Go's intentionally minimal control-flow constructs — especially short-statement variable scoping, expressionless and type `switch` statements, `range` value-copy semantics, and modern Go 1.23+ push iterators (`iter.Seq`).

!!! tip "Pass Gate"
    You pass this module when you can write all three `.go` stubs plus a custom `iter.Seq` push iterator from a blank file, handle early `break` cleanly inside the iterator, and predict loop-variable scoping and value-copy behavior without running code first.

---

## Mental-Model Refresh (Python & TypeScript → Go)

- **Only one loop keyword (`for`)**: Go has no `while` or `do-while`. A bare `for cond { ... }` is `while`, and `for { ... }` is `while (true)`.
- **No ternary operator (`a ? b : c`)**: Go intentionally omits ternary expressions to keep branching flat and readable.
- **Short-statement scoping in `if` and `switch`**: `if v, ok := m[k]; ok { ... }` scopes `v` and `ok` strictly to the `if`/`else` chain — preventing temporary variables from leaking into the enclosing function.
- **No implicit `switch` fallthrough**: Unlike C/JS/TS, Go `switch` breaks automatically after a matching `case`. Multiple values belong in one comma-separated case (`case 'a', 'e', 'i':`), and `fallthrough` is an explicit, rarely used keyword.
- **`for range` copies values**: In `for i, elem := range slice`, `elem` is a **copy** of `slice[i]`. Mutating `elem` does **not** mutate `slice[i]` — write through `slice[i]` when mutating in place.
- **Push iterators (`iter.Seq` / `iter.Seq2`)**: Unlike Python `yield` or JS `function*` (pull-based generators), Go 1.23+ iterators are push functions `func(yield func(T) bool)` that receive a callback representing the loop body.

---

## Blank-File Coding Prompts (Existing Stubs)

Implement each untouched `.go` stub in `vault/languages/go/02_control_flow/` from scratch:

1. **`loops.go`** *(Maps to: For, Range over Built-in Types, Range over Iterators)*
   - Implement all four `for` forms: classic 3-clause `for i := 0; i < n; i++`, condition-only (`while`-style), infinite `for { ... }` with labeled `break`/`continue` out of a nested loop, and `for i := range 10` (Go 1.22+ integer range).
   - Demonstrate `for range` over a slice, a map, and a UTF-8 string — proving in code that mutating the copied loop value `v` leaves a slice of structs unchanged unless indexed (`xs[i]`).
   - Implement a custom **push iterator** returning `iter.Seq[int]` (e.g., a Fibonacci generator or filtered range) and verify that `break`ing out of `for v := range fib()` stops generation immediately because `yield(v)` returns `false`.
2. **`statements.go`** *(Maps to: If/Else)*
   - Practice Go's **guard-clause / happy-path-left** style: validate inputs with early `return`s instead of deeply nested `else` pyramids.
   - Use `if initStmt; cond` scoping (e.g., parsing a number or looking up a map entry) and verify that the variable is accessible in `else if`/`else` branches but unavailable after the closing brace.
3. **`switch.go`** *(Maps to: Switch)*
   - Write three distinct `switch` forms:
     1. Value `switch` with multi-value cases (`case "sat", "sun":`).
     2. Tagless (expressionless) `switch { case score >= 90: ... }` as a cleaner replacement for long `if / else if` chains.
     3. **Type switch** (`switch v := x.(type) { ... }`) inspecting an `any` value across `int`, `string`, `[]byte`, and `default`.

---

## Go by Example Companion Drills (5/5 Covered)

- [ ] **For** — 3-clause, condition-only, infinite, `continue`/`break`, and `for range N` (`loops.go`).
- [ ] **If/Else** — short-statement init scoping and flat early-return guards (`statements.go`).
- [ ] **Switch** — multi-expression cases, tagless `switch`, and type `switch` (`switch.go`).
- [ ] **Range over Built-in Types** — slice, map, and UTF-8 string iteration semantics (`loops.go`).
- [ ] **Range over Iterators** — custom `iter.Seq[T]` push iterator with early-`break` cleanup (`loops.go`).

---

## Module Ponder Questions

1. **Mechanism & Contrast**: How does `for x := range myIter` stop early on `break` in Go's push-iterator model (`iter.Seq[T]`), and what happens if your iterator ignores `yield`'s boolean return value? *(See [Q1.5](../ponder-questions.md#q15-push-iterators-vs-pythonjs-generators-02_control_flow))*
2. **Predict**: Prior to Go 1.22, capturing a `for` loop variable inside a closure or goroutine was Go's #1 footgun because the variable was reused across iterations. What changed in Go 1.22, and why should you still understand the old behavior when reading older codebases?
3. **Failure Mode**: If you iterate `for _, item := range items` where `items` is a `[]LargeStruct` (e.g., 4 KB per element), what extra work happens on every iteration, and how does `for i := range items` avoid it?
4. **Restraint**: When is a simple slice return (`[]T`) clearer and faster than writing a custom `iter.Seq[T]` iterator?

---

[← 01 · Basics](../01_basics/index.md) · [Go Hub](../index.md) · Next Module: [**03 · Data Structures →**](../03_data_structures/index.md)
