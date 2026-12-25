---
title: "07 · Error Handling"
date: Monday 7th December 2026 18:30:00
modified_date: Monday 7th December 2026 18:30:00
summary: Phase 2 module guide covering explicit error values, sentinel errors, custom error types, %w wrapping, errors.Is/As, defer semantics, and panic/recover boundaries.
tags:
    - index
    - go
    - phase-2
    - errors
    - cindor
    - cindor-docs
hidden: false
is_index?: true
---

# 07 · Error Handling

**Phase 2** · [Roadmap](../roadmap.md#phase-2-composition-error-design-generics) · [Concepts Refresher](../concepts-to-brush-up.md#3-explicit-errors-deterministic-cleanup) · [Ponder Bank](../ponder-questions.md#phase-2-interfaces-error-handling-generics)

## Module Objective & Pass Gate

Shift completely from exception-driven `try`/`catch` control flow (Python, TypeScript, Java) to Go's explicit error values, structured wrapping, deterministic `defer` cleanup, and disciplined `panic`/`recover` boundaries.

!!! tip "Pass Gate"
    You pass this module when you can write all four `.go` stubs from a blank file, wrap and inspect multi-layer errors with `%w` + `errors.Is`/`errors.As`, avoid loop-scoped `defer` and ignored writable `Close()` bugs, and articulate the exact boundary between returning an `error` and `panic`.

---

## Mental-Model Refresh (Python & TypeScript → Go)

- **Errors are ordinary values**: `error` is simply a built-in one-method interface: `type error interface { Error() string }`. Returning `(T, error)` forces every caller to decide explicitly: handle, wrap and propagate, or intentionally ignore.
- **Wrap with context, never lose the root cause**:
  - `fmt.Errorf("save shortlink %q: %w", code, err)` wraps `err` so callers can still inspect it.
  - `errors.Is(err, ErrNotFound)` walks the entire wrap chain (including `errors.Join` trees) for sentinel equality.
  - `errors.As(err, &target)` extracts a typed custom error anywhere in the wrap chain.
  - Never compare wrapped errors with `err == ErrNotFound` or brittle `strings.Contains(err.Error(), ...)`.
- **`defer` rules to memorize**:
  1. Executes in **LIFO** order when the **enclosing function** returns (not when a `for` loop iteration ends).
  2. Arguments to a deferred call are evaluated **immediately** when `defer` runs, whereas variables referenced inside a deferred closure are evaluated at return time.
  3. Deferred functions can inspect or amend **named return values** (useful for capturing `f.Close()` errors on writable files!).
- **`panic` is not `throw`**: Use `panic` only for impossible programmer states or invalid startup invariants (`regexp.MustCompile`). Recover only at clean goroutine/server/package boundaries (`recover()` inside a `defer` on the *same* goroutine).

---

## Blank-File Coding Prompts (Existing Stubs)

Implement each untouched `.go` stub in `vault/languages/go/07_error_handling/` from scratch:

1. **`basic_errors.go`** *(Maps to: Errors, Defer)*
   - Write a multi-layer call chain (`parsePort` → `loadConfig` → `startApp`) that creates errors via `errors.New` and `fmt.Errorf`, wrapping lower-layer errors with `%w` and combining independent validation failures with `errors.Join`.
   - Demonstrate `defer` LIFO ordering, eager argument evaluation (`defer fmt.Println(x)` vs. `defer func() { fmt.Println(x) }()`), and capturing a writable file's `Close()` error via a named `(err error)` return value.
2. **`sentinel_errors.go`** *(Maps to: Errors)*
   - Define exported package-level sentinel errors (`ErrNotFound`, `ErrConflict`, `ErrInvalidURL`) using `errors.New`.
   - Wrap them two layers deep with `fmt.Errorf("...: %w", ErrNotFound)` and prove in code that `err == ErrNotFound` is `false` while `errors.Is(err, ErrNotFound)` is `true`.
3. **`custom_errors.go`** *(Maps to: Custom Errors)*
   - Define a structured custom error type (e.g., `ValidationError{Field, Reason string}` or `APIError{Code int, Op string, Err error}`) implementing `Error() string` and `Unwrap() error`.
   - Wrap it through a caller layer and extract its structured fields using `errors.As`.
   - Include a deliberate counterexample demonstrating the **typed-`nil` custom error bug** (`var e *ValidationError = nil; return e`) and its fix.
4. **`panics.go`** *(Maps to: Panic, Defer, Recover)*
   - Write a `Must...` helper that panics on an invalid programmer invariant, and a `safeExecute(fn func()) (err error)` boundary wrapper that uses `defer` + `recover()` to convert a panic into a returned `error` (including capturing the stack trace with `debug.Stack()`).
   - Verify empirically that a `recover()` in the parent goroutine does **not** catch a `panic` inside a spawned child goroutine (a crucial rule for Phase 3 concurrency!).

---

## Go by Example Companion Drills (5/5 Covered)

- [ ] **Errors** — `(T, error)` returns, `errors.New`, `fmt.Errorf("%w")`, `errors.Is` (`basic_errors.go`, `sentinel_errors.go`).
- [ ] **Custom Errors** — custom struct implementing `Error() string` + `errors.As` inspection (`custom_errors.go`).
- [ ] **Panic** — unrecoverable invariant failures (`panics.go`).
- [ ] **Defer** — LIFO cleanup, eager argument evaluation, named-return `Close()` error handling (`basic_errors.go`).
- [ ] **Recover** — catching panics inside a `defer`red function at a boundary (`panics.go`).

---

## Module Ponder Questions

1. **Failure Mode & Restraint**: When should you deliberately format a lower-level error with `%v` instead of wrapping it with `%w`? *(See [Q2.3](../ponder-questions.md#q23-error-wrapping-vs-string-formatting-07_error_handling))*
2. **Failure Mode**: Why can `for _, p := range paths { f, _ := os.Open(p); defer f.Close() }` crash a server with *"too many open files"*, and why is ignoring `f.Close()`'s error on a writable file a real durability bug? *(See [Q2.4](../ponder-questions.md#q24-defer-timing-writable-close-durability-07_error_handling-13_tooling))*
3. **Cross-Language Contrast**: How do Go's `(T, error)` values compare to Python/TS exceptions and Zig's error unions (`!T` + `try` + `errdefer`)? Which failure bugs become much harder to miss in Go and Zig?
4. **Failure Mode**: Why does an unrecovered `panic` inside a single background goroutine crash the **entire** Go process even if `main()` has a `defer recover()`?

---

[← 05 · Interfaces](../05_interfaces/index.md) · [Go Hub](../index.md) · Next Module (Phase 2): [**09 · Generics →**](../09_generics/index.md)
