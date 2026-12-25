---
title: "09 · Data Structures"
date: Wednesday 23rd December 2026 18:45:00
modified_date: Wednesday 23rd December 2026 18:45:00
summary: Phase 3 module guide covering dynamic arrays, linked lists, hash maps and the ways C expresses generic containers.
tags:
    - index
    - c
    - phase-3
    - data-structures
    - cindor
    - cindor-docs
hidden: false
is_index?: true
---

# 09 · Data Structures

**Phase 3** · [Roadmap](../roadmap.md#phase-3-building-safe-programs) · [Concepts Refresher](../concepts-to-brush-up.md#3-memory-ownership-lifetimes) · [Ponder Bank](../ponder-questions.md#phase-3-building-safe-programs)

## Module Objective & Pass Gate

The standard library has no list or map. You will build the ones Python and Go gave you for free, and learn what they cost.

!!! tip "Pass Gate"
    You pass this module when you can write all four stubs from a blank file, run them clean under sanitizers with randomized operations, and state the ownership rule for keys and values in your hash map.

---

## Mental-Model Refresh (Python & Go → C)

- **`append` is a function you write.** A dynamic array is `{ data, len, cap }`, the same three words as a Go slice header, plus growth.
- **Growth moves memory.** After a `realloc`, pointers to old elements are invalid. Store indices when an array can grow.
- **Linked lists are rarely the fast choice.** Each node is a separate allocation and a likely cache miss. They earn their place with stable addresses and O(1) removal.
- **Containers need an ownership rule.** Does the map copy the key, or borrow it? Decide, and write it in the header.
- **Generics are a trade-off** between `void *` (flexible, unchecked), macros (typed, harder to debug) and hand-written copies (clear, repetitive).

---

## Blank-File Coding Prompts (Existing Stubs)

Implement each untouched stub in `vault/languages/c/09_data_structures/` from scratch:

1. **`dynamic_array.c`**: grow by a factor
    - Implement `push`, `pop`, `get`, `reserve` and `free` for `int`. Count reallocations for a million pushes at growth factors of 1.5 and 2, then at "+1".
2. **`linked_list.c`**: singly and intrusive
    - Implement insert, remove and reverse. Write remove once with a `prev` pointer and once with a pointer to a pointer.
    - Embed the link node inside a user struct and recover the struct with `offsetof` (the `container_of` idea).
3. **`hash_map.c`**: string keys
    - Implement open addressing with linear probing, FNV-1a hashing, resizing, and deletion that keeps later lookups correct.
    - Test it against a simple array-based model with random operations.
4. **`generic_containers.c`**: three approaches
    - Build the same stack with `void *` elements, with an element-size byte buffer, and with a type-generating macro. Compare error messages when misused.

---

## Beyond the Standard Library

- [ ] Ring buffer with a fixed capacity (`generic_containers.c`).
- [ ] Binary heap as a priority queue, on top of your dynamic array (`dynamic_array.c`).
- [ ] Binary search tree, including freeing it without deep recursion (`linked_list.c`).

---

## Module Ponder Questions

1. **Failure Mode**: You keep `int *first = &vec.data[0]`, then push. When does this break? *(See [Q3.1](../ponder-questions.md#q31-pointer-invalidation-09_data_structures))*
2. **Mechanism**: Why does growing by a constant factor give amortized O(1) pushes, while adding a constant amount does not?
3. **Failure Mode**: In linear probing, why can't you simply mark a deleted slot as empty?
4. **Restraint**: For 20 items, when does a linear scan beat a hash map?

---

[← 08 · Error Handling](../08_error_handling/index.md) · [C Hub](../index.md) · Next Module: [**10 · Standard Library →**](../10_stdlib/index.md)
