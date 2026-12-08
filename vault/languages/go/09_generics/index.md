---
title: "09 · Generics"
date: Monday 7th December 2026 18:30:00
modified_date: Monday 7th December 2026 18:30:00
summary: Phase 2 module guide covering Go type parameters, comparable and ~T union constraints, generic data structures and iter.Seq[T] iterators, and restraint vs. interfaces.
tags:
    - index
    - go
    - phase-2
    - generics
    - cindor
    - cindor-docs
hidden: false
is_index?: true
---

# 09 · Generics

**Phase 2** · [Roadmap](../roadmap.md#phase-2-composition-error-design-generics) · [Concepts Refresher](../concepts-to-brush-up.md#2-type-system-idioms-composition-without-inheritance) · [Ponder Bank](../ponder-questions.md#phase-2-interfaces-error-handling-generics)

## Module Objective & Pass Gate

Use Go generics cleanly for reusable data structures, slice/map utilities, and type-safe push iterators — while exercising strong restraint so you don't drag TypeScript type-gymnastics or premature Java-style generic abstractions into Go.

!!! tip "Pass Gate (End of Phase 2)"
    You pass this module — and unlock **Phase 3** — when you complete both `.go` stubs from a blank file, implement a generic data structure with an `iter.Seq[T]` iterator, explain `~T` approximation constraints and `comparable`, and complete the **Phase 2 Gate** (`LinkStore` interface + two implementations + structured errors + one restrained generic helper).

---

## Mental-Model Refresh (Python & TypeScript → Go)

- **Type parameters live in square brackets**: `func MapKeys[K comparable, V any](m map[K]V) []K`. Type inference usually lets callers omit explicit type arguments (`MapKeys(counts)`).
- **Constraints are just interfaces**:
  - `any` — alias for `interface{}` (no operations guaranteed).
  - `comparable` — supports `==` and `!=` (required for `map` keys or equality searches).
  - `cmp.Ordered` — supports `<`, `<=`, `>`, `>=` (integers, floats, strings).
  - **Type-set unions & `~T` approximation**: `type Number interface { ~int | ~int64 | ~float64 }`. The tilde `~` allows *defined types whose underlying type is `int`* (e.g., `type UserID int` or `type Millis int64`) to satisfy the constraint!
- **Key Go limitations compared to TypeScript**:
  - Methods on a struct **cannot** introduce their own new type parameters (only the receiver struct type can be parameterized: `type Stack[T any] struct`).
  - There are no conditional types, mapped types, or type-level string manipulation — Go optimizes for readability and fast compilation.
- **Restraint rule**: Reach for generics when writing the exact same logic for multiple concrete data types (containers, `slices`, `maps`, generic `Result`/cache helpers). When varying *behavior*, use a tiny interface instead.

---

## Blank-File Coding Prompts (Existing Stubs)

Implement each untouched `.go` stub in `vault/languages/go/09_generics/` from scratch:

1. **`type_params.go`** *(Maps to: Generics + Generic `iter.Seq[T]` Iterators)*
   - Implement a generic **linked list or fixed-capacity `RingBuffer[T any]`** with `Push(v T)`, `Pop() (T, bool)`, and `Len() int` (handling the zero value `var zero T` idiomatically when empty).
   - Add an `All() iter.Seq[T]` method returning a generic Go 1.23+ push iterator over the stored elements, and verify early `break` stops iteration cleanly.
   - Implement generic collection helpers `Keys[K comparable, V any](m map[K]V) []K` and `Filter[T any](in []T, keep func(T) bool) []T`.
2. **`constraints.go`** *(Maps to: Generics)*
   - Define a custom `Number` constraint using `~int | ~int64 | ~float64` and write a generic `Sum[T Number](vals []T) T` and `Clamp[T cmp.Ordered](v, lo, hi T) T`.
   - Create a defined type `type LatencyMs int64` and prove empirically that `Sum([]LatencyMs{12, 34})` compiles **with** `~int64` and fails **without** the tilde `~`.
   - Write a generic `Contains[T comparable](xs []T, target T) bool` and compare its signature against `slices.Contains` in the standard library.

---

## Go by Example Companion Drills (1/1 Covered)

- [ ] **Generics** — generic functions, generic struct types (`List[T]` / `RingBuffer[T]`), `comparable` / `~T` constraints, and generic `iter.Seq[T]` iteration (`type_params.go`, `constraints.go`).

---

## Module Ponder Questions

1. **Boundary & Restraint**: Compare `func ReadAll[R io.Reader](r R) ([]byte, error)` against `func ReadAll(r io.Reader) ([]byte, error)`. Why is the non-generic interface version almost always better? *(See [Q2.5](../ponder-questions.md#q25-generics-vs-interfaces-09_generics))*
2. **Mechanism**: What does the tilde `~` in `type Integer interface { ~int | ~int64 }` actually permit, and what breaks for callers defining `type UserID int64` if you forget it?
3. **Predict**: Inside a generic function `func First[T any](xs []T) (T, bool)`, why can't you write `return nil, false` when `xs` is empty — and what is the idiomatic Go way to return `T`'s zero value?
4. **Cross-Language Contrast**: Why did Go deliberately disallow type parameters on individual methods (`func (s *Service) Decode[T any](...)`) while TypeScript and Java allow generic methods?

---

## Phase 2 Gate Capstone

Before jumping into Phase 3 concurrency, complete the [Phase 2 Pass Gate](../roadmap.md#phase-2-composition-error-design-generics): build the consumer-owned `LinkStore` interface with two implementations, `%w` wrapped sentinel + custom errors verified via `errors.Is`/`errors.As`, and one restrained generic helper from a blank file.

---

[← 07 · Error Handling](../07_error_handling/index.md) · [Go Hub](../index.md) · Next Module (Phase 3): [**06 · Concurrency →**](../06_concurrency/index.md)
