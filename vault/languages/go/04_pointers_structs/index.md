---
title: "04 · Pointers, Structs & Memory"
date: Monday 7th December 2026 18:30:00
modified_date: Monday 7th December 2026 18:30:00
summary: Phase 1 module guide covering pointers, value vs. pointer receivers, structs, zero-value design, struct embedding (composition), and stack vs. heap allocation intuition.
tags:
    - index
    - go
    - phase-1
    - pointers
    - structs
    - memory
    - cindor
    - cindor-docs
hidden: false
is_index?: true
---

# 04 · Pointers, Structs & Memory

**Phase 1** · [Roadmap](../roadmap.md#phase-1-core-syntax-data-structures-memory-model) · [Concepts Refresher](../concepts-to-brush-up.md#1-memory-values-data-layout) · [Ponder Bank](../ponder-questions.md#phase-1-syntax-data-structures-memory-model)

## Module Objective & Pass Gate

Understand how Go lays out structs in memory, when to use value vs. pointer semantics, how methods and struct embedding work without OOP inheritance, and how the Go compiler decides between stack and heap allocation.

!!! tip "Pass Gate (End of Phase 1)"
    You pass this module — and unlock **Phase 2** — when you complete all three `.go` stubs from a blank file, verify stack vs. heap escape decisions with `go build -gcflags="-m"`, and pass the **Phase 1 Gate** (CLI log parser + bounded LRU cache with `iter.Seq2`).

---

## Mental-Model Refresh (Python & TypeScript → Go)

- **Pointers are explicit and safe**: `&x` obtains the address of `x`; `*p` reads/writes through it. There is no pointer arithmetic, and Go automatically dereferences `p.Field` for struct pointers (no `->` operator).
- **Value vs. pointer receivers**:
  - Use a **pointer receiver** `func (s *Store) Add(...)` when the method mutates state, when the struct contains a non-copyable field (like `sync.Mutex`), or when the struct is large.
  - Use a **value receiver** `func (p Point) Distance(...)` for small, immutable value types (`time.Time`, coordinates, money).
  - **Consistency rule**: If *any* method on `T` needs a pointer receiver, give *all* methods on `T` pointer receivers so the method set stays uniform (critical for interfaces in Module 05!).
- **Struct embedding ≠ inheritance**: Embedding `Base` inside `Wrapper` promotes `Base`'s fields and methods for convenient composition, but `Wrapper` is **not** a subtype of `Base` and there is no virtual dispatch.
- **Stack vs. heap**: Returning `&localStruct` from a function in Go is completely memory-safe (unlike C/C++ dangling pointers!) — Go's escape analysis automatically promotes `localStruct` to the heap. That safety is great, **and** understanding when values escape lets you keep hot paths allocation-free (deepened in Module 08).

---

## Blank-File Coding Prompts (Existing Stubs)

Implement each untouched `.go` stub in `vault/languages/go/04_pointers_structs/` from scratch:

1. **`pointers.go`** *(Maps to: Pointers)*
   - Contrast `zeroVal(n int)` vs. `zeroPtr(n *int)` by printing addresses (`%p`) and mutated results.
   - Demonstrate safe `nil`-pointer checks before dereferencing, and write a method on a pointer receiver that explicitly guards `if n == nil` (proving Go lets you call pointer-receiver methods on a `nil` pointer — e.g., recursive linked-list `Len()`!).
2. **`structs.go`** *(Maps to: Structs, Methods, Struct Embedding)*
   - Design a struct with a **usable zero value** (e.g., a bounded `RingBuffer` or `URLStats` struct) plus an optional `New...` constructor when invariants must be validated.
   - Implement both value-receiver and pointer-receiver methods on separate small vs. stateful structs, and verify what happens when mutating inside a value receiver.
   - Build a **struct embedding** example (e.g., `AuditEntry` embedding `TimestampMeta` + `Actor`) showing promoted fields/methods, field shadowing when the outer struct defines the same method name, and proving that a promoted method still dispatches on the embedded receiver.
3. **`memory.go`** *(Maps to: Stack vs. Heap Intuition & Value Semantics)*
   - Write two paired factory functions: `newUserValue() User` (returns by value) and `newUserPtr() *User` (returns `&User{...}`).
   - Run `go build -gcflags="-m" memory.go` and inspect which variables stay on the stack vs. `"escapes to heap"`.
   - Print `unsafe.Sizeof` and `unsafe.Offsetof` for a small struct to preview how fields sit contiguously in memory (connecting forward to `08_optimizations/alignment.go` and Zig's struct layout).

---

## Go by Example Companion Drills (4/4 Covered)

- [ ] **Pointers** — `&`, `*`, pass-by-value vs. pass-by-pointer (`pointers.go`).
- [ ] **Structs** — struct literals, anonymous structs, zero-value initialization (`structs.go`).
- [ ] **Methods** — value vs. pointer receivers and automatic dereferencing (`structs.go`).
- [ ] **Struct Embedding** — promoted fields/methods, shadowing, and composition over inheritance (`structs.go`).

---

## Module Ponder Questions

1. **Mechanism & Restraint**: Why can passing `*SmallStruct` sometimes be *slower* than passing `SmallStruct` by value? *(See [Q1.4](../ponder-questions.md#q14-when-pointers-make-code-slower-04_pointers_structs))*
2. **Cross-Language Contrast**: If `Admin` embeds `User`, and `User.Describe()` calls `u.Role()`, why does `admin.Describe()` still call `User.Role()` even when `Admin` defines its own `Role()` method? *(See [Q1.7](../ponder-questions.md#q17-struct-embedding-is-not-inheritance-04_pointers_structs))*
3. **Predict**: Why is returning `&localVar` a catastrophic dangling-pointer bug in C and Zig, yet completely safe in Go — and what runtime cost pays for that safety?
4. **Failure Mode**: What goes wrong if you copy a struct by value that contains a `sync.Mutex` field after the mutex has been used? *(Check with `go vet`!)*

---

## Phase 1 Gate Capstone

Before moving into Phase 2, complete the [Phase 1 Pass Gate](../roadmap.md#phase-1-core-syntax-data-structures-memory-model): build the **CLI log-line parser** and **bounded LRU cache** (`map` + doubly-linked struct pointers + `iter.Seq2`) from a blank file.

---

[← 03 · Data Structures](../03_data_structures/index.md) · [Go Hub](../index.md) · Next Module (Phase 2): [**05 · Interfaces →**](../05_interfaces/index.md)
