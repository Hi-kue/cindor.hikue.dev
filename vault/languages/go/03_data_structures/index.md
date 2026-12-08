---
title: "03 · Data Structures"
date: Monday 7th December 2026 18:30:00
modified_date: Monday 7th December 2026 18:30:00
summary: Phase 1 module guide covering fixed-size value arrays, 3-word slice headers and aliasing traps, maps, and generic sorting with slices.Sort and slices.SortFunc.
tags:
    - index
    - go
    - phase-1
    - data-structures
    - cindor
    - cindor-docs
hidden: false
is_index?: true
---

# 03 · Data Structures

**Phase 1** · [Roadmap](../roadmap.md#phase-1-core-syntax-data-structures-memory-model) · [Concepts Refresher](../concepts-to-brush-up.md#1-memory-values-data-layout) · [Ponder Bank](../ponder-questions.md#phase-1-syntax-data-structures-memory-model)

## Module Objective & Pass Gate

Internalize the physical memory model behind Go's three built-in collection types (`array`, `slice`, `map`) and modern generic sorting (`slices.Sort`, `slices.SortFunc`). Most subtle bugs written by Python/TypeScript newcomers in Go come from misunderstanding slice headers and map semantics.

!!! tip "Pass Gate"
    You pass this module when you can write all three `.go` stubs + sorting drills from a blank file, predict slice aliasing vs. reallocation on paper by tracking `(ptr, len, cap)`, prevent backing-array memory leaks, and sort custom structs cleanly with `slices.SortFunc` and `cmp.Compare`.

---

## Mental-Model Refresh (Python & TypeScript → Go)

- **Arrays (`[N]T`) are fixed-size values**: Length is part of the type (`[3]int` and `[4]int` are incompatible types), and assigning or passing an array copies every element. In practice, arrays are used for fixed-size byte buffers (like `[32]byte` SHA-256 hashes) or backing storage for slices.
- **Slices (`[]T`) are 3-word headers (`ptr`, `len`, `cap`)**: Passing a slice copies only 24 bytes (on 64-bit), *not* the elements — both slices point at the same backing array until `append` exceeds `cap` and allocates a new array.
- **Preallocation matters**: Calling `make([]T, 0, expectedCap)` avoids repeated backing-array reallocations and copies in hot paths.
- **`nil` slice vs. empty slice**: A `nil` slice (`var s []int`) has `len == 0`, `cap == 0`, and works with `append` and `range`. Its only subtle difference from `[]int{}` shows up in `encoding/json` (`null` vs. `[]`).
- **Maps (`map[K]V`)**: Reference-like header pointing to hash buckets. Keys must be `comparable`. Reading a missing key returns the zero value (use `v, ok := m[k]` to check presence). Writing to a `nil` map **panics**. Iteration order is deliberately randomized; map values are **not addressable** (`&m[k]` is illegal).
- **Modern sorting (`slices` + `cmp`)**: Prefer `slices.Sort`, `slices.SortFunc`, and `cmp.Compare` / `cmp.Or` over older `sort.Slice` boilerplate.

---

## Blank-File Coding Prompts (Existing Stubs)

Implement each untouched `.go` stub in `vault/languages/go/03_data_structures/` from scratch:

1. **`arrays.go`** *(Maps to: Arrays)*
   - Declare 1D and 2D fixed-size arrays (`[4]int`, `[2][3]int`), pass an array to a function by value vs. by pointer (`*[4]int`), and prove that value passing copies all elements while pointer passing mutates the original.
   - Show that comparable arrays (`[4]int == [4]int`) support direct equality comparison and can be used as `map` keys (unlike slices!).
2. **`slices.go`** *(Maps to: Slices, Sorting, Sorting by Functions)*
   - Build a helper that prints `len`, `cap`, and element address (`&s[0]`) as you `append` items from 0 to 20 — observe Go's capacity growth curve and when the backing-array pointer moves.
   - Reproduce and then **fix** two classic traps:
     1. Sub-slice append aliasing (`sub := base[1:3]`, then `append(sub, 99)` overwriting `base[3]`) — fix using full-slice expression `base[1:3:3]` or `slices.Clone`.
     2. Backing-array retention leak (slicing 8 bytes out of a large buffer vs. copying into a fresh slice).
   - **Sorting drills**: Sort `[]int` and `[]string` with `slices.Sort` and check `slices.IsSorted`; then sort a slice of structs (e.g., `LogEntry{Severity, Timestamp, Message}`) by multiple tie-breaking keys using `slices.SortFunc` + `cmp.Or` / `cmp.Compare`.
3. **`maps.go`** *(Maps to: Maps)*
   - Build a word-frequency counter using `make(map[string]int)`, demonstrating comma-ok presence checks, `delete(m, k)`, `clear(m)`, and deterministic sorted output by extracting keys into a slice and sorting with `slices.Sort`.
   - Demonstrate why `m[k].Field = x` fails to compile when map values are non-pointer structs (unaddressable map values), and compare the two clean patterns: reassigning the whole struct (`v := m[k]; v.Count++; m[k] = v`) vs. storing `*Struct`.

---

## Go by Example Companion Drills (5/5 Covered)

- [ ] **Arrays** — value semantics, fixed-size types, 2D arrays (`arrays.go`).
- [ ] **Slices** — `make`, `append`, `copy`, sub-slicing, `slices.Equal`/`slices.Clone` (`slices.go`).
- [ ] **Maps** — `make`, comma-ok lookups, `delete`, `clear`, `maps.Equal` (`maps.go`).
- [ ] **Sorting** — `slices.Sort` and `slices.IsSorted` on ordered built-ins (`slices.go`).
- [ ] **Sorting by Functions** — `slices.SortFunc` + `cmp.Compare` on custom structs (`slices.go`).

---

## Module Ponder Questions

1. **Predict & Mechanism**: When `f(s []int)` calls `s = append(s, 99)`, why does the caller never see `len(s)` increase — yet a wider slice sharing the same backing array might silently have one of its elements overwritten? *(See [Q1.1](../ponder-questions.md#q11-slice-header-aliasing-03_data_structures))*
2. **Failure Mode**: How can keeping a tiny 10-byte sub-slice alive pin a 100 MB buffer on the heap indefinitely? *(See [Q1.2](../ponder-questions.md#q12-backing-array-retention-leak-03_data_structures))*
3. **Mechanism**: Why does Go forbid taking the address of a map element (`&m["key"]`)? *(Hint: think about what happens to element addresses when a hash table grows and rehashes buckets.)*
4. **Cross-Language Contrast**: Python `dict` preserves insertion order and JS `Map` preserves insertion order; why does Go intentionally randomize `map` iteration? *(See [Q1.6](../ponder-questions.md#q16-map-non-determinism-zero-values-03_data_structures))*

---

[← 02 · Control Flow](../02_control_flow/index.md) · [Go Hub](../index.md) · Next Module: [**04 · Pointers, Structs & Memory →**](../04_pointers_structs/index.md)
