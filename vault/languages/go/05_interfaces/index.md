---
title: "05 · Interfaces"
date: Monday 7th December 2026 18:30:00
modified_date: Monday 7th December 2026 18:30:00
summary: Phase 2 module guide covering Go's implicit structural interfaces, consumer-side interface design, method sets, type assertions, and the (type, value) typed-nil trap.
tags:
    - index
    - go
    - phase-2
    - interfaces
    - cindor
    - cindor-docs
hidden: false
is_index?: true
---

# 05 · Interfaces

**Phase 2** · [Roadmap](../roadmap.md#phase-2-composition-error-design-generics) · [Concepts Refresher](../concepts-to-brush-up.md#2-type-system-idioms-composition-without-inheritance) · [Ponder Bank](../ponder-questions.md#phase-2-interfaces-error-handling-generics)

## Module Objective & Pass Gate

Internalize Go's **implicit, consumer-owned interfaces** — the backbone of decoupled, testable Go architecture — and understand the exact 2-word `(type, data)` representation that explains both method-set rules and the infamous typed-`nil` trap.

!!! tip "Pass Gate"
    You pass this module when you can write `interfaces.go` from a blank file, define a tiny consumer-side storage interface satisfied by two concrete structs without an `implements` keyword, add a compile-time interface satisfaction guard (`var _ Iface = (*Impl)(nil)`), and explain cold why a typed-`nil` inside an interface is not `== nil`.

---

## Mental-Model Refresh (Python & TypeScript → Go)

- **Structural typing like TypeScript, checked at compile time like Java — owned by the caller**: A type satisfies an interface simply by implementing its methods. Unlike Java, you define the interface **where it is consumed**, not next to the struct implementing it (*"Accept interfaces, return structs"*).
- **Keep interfaces tiny (1–3 methods)**: The standard library's most powerful abstractions (`io.Reader`, `io.Writer`, `fmt.Stringer`, `error`) each have **one** method. Compose larger interfaces by embedding smaller ones (`io.ReadWriteCloser`).
- **Method-set rule**:
  - A pointer `*T` has the method set of **both** value receivers `(T)` and pointer receivers `(*T)`.
  - A non-pointer value `T` has **only** value-receiver methods `(T)`.
  - That is why assigning `var i Iface = myStruct` fails to compile if any method of `Iface` uses a pointer receiver `*MyStruct`.
- **Two-word `(type, value)` header**: Every interface variable stores `(concreteTypeDescriptor, dataPointer)`. It equals `nil` **only** when both words are `nil`.
- **Avoid `any` (`interface{}`) unless truly dynamic**: Overusing `any` throws away static type safety; use concrete types, small interfaces, or constrained generics (`09_generics`) instead.

---

## Blank-File Coding Prompts (Existing Stubs)

Implement the untouched `.go` stub in `vault/languages/go/05_interfaces/` from scratch:

1. **`interfaces.go`** *(Maps to: Interfaces)*
   - Define a tiny consumer-side interface `LinkStore` with two methods (`Save(code, url string) error`, `Find(code string) (string, bool)`).
   - Implement two concrete structs that satisfy `LinkStore` implicitly: an in-memory `MemoryStore` (backed by a `map`) and a `ReadOnlyMockStore` (or `SliceStore`). Add compile-time verification lines `var _ LinkStore = (*MemoryStore)(nil)`.
   - Write a service function `ShortenAndLookup(s LinkStore, ...)` that operates solely on the interface, proving both implementations swap seamlessly.
   - Implement `fmt.Stringer` (`String() string`) on a domain struct and practice safe **type assertions** (`v, ok := x.(ConcreteType)`) alongside a type `switch`.
   - **Typed-`nil` reproduction**: Deliberately construct a function that returns a typed `nil` pointer (`var p *MemoryStore = nil`) wrapped in a `LinkStore` (or `error`) interface, assert `iface != nil` is `true`, and document the fix (`return nil`).

---

## Go by Example Companion Drills (1/1 Covered)

- [ ] **Interfaces** — implicit satisfaction, interface values, small-interface composition, type assertions, and compile-time checks (`interfaces.go`).

---

## Module Ponder Questions

1. **Cross-Language Contrast**: Why does Go favor consumer-defined implicit interfaces over Java's provider-defined `implements`, and what discoverability trade-off does it introduce? *(See [Q2.1](../ponder-questions.md#q21-implicit-consumer-side-interfaces-05_interfaces))*
2. **Predict & Mechanism**: How can `err != nil` be `true` when the concrete pointer stored inside `err` is `nil`? *(See [Q2.2](../ponder-questions.md#q22-the-typed-nil-interface-trap-05_interfaces-07_error_handling))*
3. **Mechanism**: Why can a pointer `*Counter` satisfy an interface whose method has a value receiver `(Counter)`, while a value `Counter` cannot satisfy an interface whose method has a pointer receiver `(*Counter)`?
4. **Restraint**: Why is creating a 12-method `UserServiceInterface` with only one implementation in the same package considered an anti-pattern in Go?

---

[← 04 · Pointers, Structs & Memory](../04_pointers_structs/index.md) · [Go Hub](../index.md) · Next Module (Phase 2): [**07 · Error Handling →**](../07_error_handling/index.md)
