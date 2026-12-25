---
title: "05 · Structs, Unions & Enums"
date: Wednesday 23rd December 2026 18:45:00
modified_date: Wednesday 23rd December 2026 18:45:00
summary: Phase 1 module guide covering struct layout and padding, enums, tagged unions, bit fields and designated initializers.
tags:
    - index
    - c
    - phase-1
    - structs
    - unions
    - layout
    - cindor
    - cindor-docs
hidden: false
is_index?: true
---

# 05 · Structs, Unions & Enums

**Phase 1** · [Roadmap](../roadmap.md#phase-1-core-language) · [Concepts Refresher](../concepts-to-brush-up.md#1-the-machine-model-bytes-objects) · [Ponder Bank](../ponder-questions.md#phase-1-core-language)

## Module Objective & Pass Gate

Build your own types, and know what they look like in memory. Structs are how C programs are organized, and tagged unions are how C models "one of these".

!!! tip "Pass Gate (End of Phase 1)"
    You pass this module, and unlock **Phase 2**, when you can write all four stubs from a blank file, predict `sizeof` for a mixed struct on paper, and pass the **Phase 1 Gate** (expression calculator).

---

## Mental-Model Refresh (Python & Go → C)

- **Structs are values, as in Go.** Assignment and argument passing copy every byte. That copy is shallow: pointers inside are shared.
- **`p->field` is `(*p).field`.** Go dereferences automatically; C makes you say it.
- **No methods.** Write functions that take the struct pointer first: `stack_push(Stack *s, int v)`. The prefix is your namespace.
- **You cannot compare structs with `==`**, and `memcmp` also compares padding bytes, which may differ. Compare field by field.
- **Enums are integers.** Nothing stops an out-of-range value, so validate at the boundary.
- **A union stores one member at a time in shared space.** Pair it with an enum tag and check the tag before every read.

---

## Blank-File Coding Prompts (Existing Stubs)

Implement each untouched stub in `vault/languages/c/05_structs_unions/` from scratch:

1. **`structs.c`**: definition and layout
    - Use designated initializers (`{ .x = 1 }`), and note what omitted fields become.
    - Print `sizeof` and `offsetof` for `{char, int, char}` and `{int, char, char}`. Explain each byte.
    - Copy a struct that holds a pointer, and demonstrate the aliasing that follows.
2. **`enums.c`**: named states
    - Model a connection state machine with a `to_string` function. Reject invalid integers when converting input to the enum.
3. **`unions.c`**: tagged unions
    - Define a `Value` that is an int, a double or a string, with a tag. Write `value_print` as a `switch` over the tag.
4. **`bitfields.c`**: packed flags
    - Implement the same permission flags as a bit field and as masks on a `uint8_t`. State why masks are the right choice for file and network formats.

---

## Standard Header Companion Drills

- [ ] **`<stddef.h>`**: `offsetof` (`structs.c`).
- [ ] **`<stdalign.h>`**: `alignof` and `alignas` (`structs.c`).

---

## Module Ponder Questions

1. **Predict**: Why is `{char, int, char}` typically 12 bytes and `{int, char, char}` 8? *(See [Q1.6](../ponder-questions.md#q16-struct-padding-05_structs_unions))*
2. **Failure Mode**: You `fwrite` a struct to disk and read it on another machine. Name three things that can differ.
3. **Cross-Language Contrast**: How does a tagged union compare with a Go interface plus a type switch?
4. **Restraint**: When should a struct be passed by value rather than by `const` pointer?

---

## Phase 1 Gate Capstone

Complete the [Phase 1 Pass Gate](../roadmap.md#phase-1-core-language): a command-line **expression calculator** with a tokenizer, a tagged-union token type and a recursive-descent parser, using no heap allocation.

---

[← 04 · Strings & Buffers](../04_strings/index.md) · [C Hub](../index.md) · Next Module (Phase 2): [**06 · Memory & Ownership →**](../06_memory/index.md)
