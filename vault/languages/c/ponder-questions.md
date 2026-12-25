---
title: Deep Ponder Question Bank (C)
date: Wednesday 23rd December 2026 18:45:00
modified_date: Wednesday 23rd December 2026 18:45:00
summary: The 5-Lens Ponder Rubric and a phased question bank on C fundamentals, memory, undefined behavior, systems programming and large codebases.
tags:
    - c
    - ponder
    - learning
    - cindor
    - cindor-docs
hidden: false
is_index?: false
---

# Deep Ponder Question Bank

Reading C is not the same as predicting it. Use these questions to check whether your mental model matches the machine.

---

## The 5-Lens Ponder Rubric

| Lens | Core Question to Ask Yourself | What It Trains |
| --- | --- | --- |
| **1. Predict First** | *What will this print, allocate or corrupt?* | Exposes misconceptions before the compiler does. |
| **2. Underlying Mechanism** | *What do the compiler, linker, libc and kernel each do here?* | Turns syntax into systems intuition. |
| **3. Failure Mode** | *What if the input is hostile, memory runs out, or a call half-succeeds?* | Builds defensive habits. |
| **4. Cross-Language Contrast** | *What would Python or Go do for me here, and at what cost?* | Shows what a runtime is for. |
| **5. Boundary & Restraint** | *When should I not use this?* | Prevents clever code. |

!!! tip "How to Run a 10-Minute Ponder Session"
    1. Pick **two questions** from your current phase.
    2. Write your answer **before** opening the hint.
    3. Prove it with a short program. Build it with sanitizers, and compare `-O0` with `-O2`.
    4. If you were wrong, log *"Got wrong, and why"*.

    One caution for C: an experiment that behaves well does not prove the code is valid. For undefined behavior, trust the standard and the sanitizers over the output.

---

## Phase 1: Core Language

*(Modules: [`01_basics`](01_basics/index.md), [`02_control_flow`](02_control_flow/index.md), [`03_pointers_arrays`](03_pointers_arrays/index.md), [`04_strings`](04_strings/index.md), [`05_structs_unions`](05_structs_unions/index.md))*

### Q1.1 — The Signed Comparison Trap (`01_basics`)

!!! question "Predict & Mechanism"
    What does `if (-1 < 1u)` do, and why? Where could the same conversion hide in `for (int i = 0; i < strlen(s) - 1; i++)` when `s` is empty?

    ??? tip "Checkpoint Hint"
        The usual arithmetic conversions turn `-1` into `UINT_MAX`, so the comparison is false. In the loop, `strlen(s) - 1` is unsigned and wraps to `SIZE_MAX` for an empty string, so the loop runs far out of bounds. Write `i + 1 < len` instead.

### Q1.2 — Evaluation Order (`02_control_flow`)

!!! question "Mechanism"
    In `printf("%d %d", next(), next())`, which call runs first? How is that different from `i = i++ + 1`?

    ??? tip "Checkpoint Hint"
        The order of evaluating arguments is unspecified, so either call may go first, but each completes. `i = i++ + 1` modifies `i` twice without sequencing, which is undefined: the whole program loses its guarantees. `&&`, `||`, `?:` and the comma operator do fix an order.

### Q1.3 — Array Decay (`03_pointers_arrays`)

!!! question "Predict"
    For `int a[10]` with 4-byte `int` and 8-byte pointers, predict `sizeof a`, `sizeof &a[0]`, and how far `a + 1` and `&a + 1` each move.

    ??? tip "Checkpoint Hint"
        `40`, `8`, 4 bytes, and 40 bytes. `a` decays to `int *`, but `&a` has type `int (*)[10]`, so adding one skips the entire array. Inside a function whose parameter is written `int a[10]`, `sizeof a` is `8`.

### Q1.4 — Dangling Stack Pointers (`03_pointers_arrays`)

!!! question "Failure Mode & Contrast"
    A function returns `&local`. Why might the caller read the right value once and garbage the next time? Why is the same code correct in Go?

    ??? tip "Checkpoint Hint"
        The object's lifetime ends at return, so any use is undefined. In practice the bytes often remain until another call reuses that stack space. GCC may even return a null pointer instead. Go's escape analysis places such variables on the heap.

### Q1.5 — `strncpy` and the Missing Terminator (`04_strings`)

!!! question "Failure Mode"
    `char dst[8]; strncpy(dst, src, sizeof dst);` For which inputs is `dst` not a string, and what is the clearest safe replacement?

    ??? tip "Checkpoint Hint"
        When `strlen(src) >= 8`, no terminator is written. `snprintf(dst, sizeof dst, "%s", src)` always terminates for a nonzero size, and a return value `>= sizeof dst` reports truncation. `strncpy` was designed for fixed-width fields.

### Q1.6 — Struct Padding (`05_structs_unions`)

!!! question "Predict & Restraint"
    Why is `{char, int, char}` usually 12 bytes, but `{int, char, char}` 8? When should you *not* reorder fields?

    ??? tip "Checkpoint Hint"
        The `int` needs 4-byte alignment, which adds 3 bytes before it. The struct size must also be a multiple of 4 so that arrays stay aligned, which adds 3 at the end. Do not reorder when the layout is a public ABI, or when grouping fields that are used together matters more than size.

---

## Phase 2: Memory & the Build Model

*(Modules: [`06_memory`](06_memory/index.md), [`07_compilation_linking`](07_compilation_linking/index.md), [`08_error_handling`](08_error_handling/index.md))*

### Q2.1 — The `realloc` Leak (`06_memory`)

!!! question "Failure Mode"
    What happens to the original block when `buf = realloc(buf, n)` fails?

    ??? tip "Checkpoint Hint"
        `realloc` returns `NULL` and leaves the old block allocated, but you have just overwritten its only pointer. Assign to a temporary, check it, then update `buf`. The caller can still use the old data.

### Q2.2 — Use-After-Free That "Works" (`06_memory`)

!!! question "Mechanism"
    Why can code that reads freed memory pass every test? What does AddressSanitizer change to expose it?

    ??? tip "Checkpoint Hint"
        `free` usually leaves most of the bytes in place, so reads look correct until the allocator reuses the block for something else. AddressSanitizer marks freed memory as poisoned, delays its reuse, and checks each access.

### Q2.3 — Compiler Error or Linker Error? (`07_compilation_linking`)

!!! question "Mechanism"
    You declare `int add(int, int);`, call it, and get `undefined reference to 'add'`. Why did compilation succeed?

    ??? tip "Checkpoint Hint"
        The declaration told the compiler all it needed to generate the call. Only the linker looks for the definition. Check that the right `.o` file or library is on the link line, that static libraries come after the objects that use them, and that the function is not `static`.

### Q2.4 — Stale Objects (`07_compilation_linking`)

!!! question "Failure Mode"
    You add a field in the middle of a struct in `kv.h`. The build runs and links without errors, but the program crashes. What happened?

    ??? tip "Checkpoint Hint"
        Some `.c` files were not recompiled, so two object files disagree about field offsets. The linker cannot detect this. Generate header dependencies (`-MMD -MP`) so that each affected file rebuilds.

### Q2.5 — The Error You Find at `fclose` (`08_error_handling`)

!!! question "Failure Mode"
    Every `fprintf` succeeded. How can the data still be lost, and does checking `fclose` prove that it survived a power cut?

    ??? tip "Checkpoint Hint"
        `fprintf` may only fill a buffer in your process, so the real write, and an error such as a full disk, can occur at `fclose`. Success there means the kernel accepted the data. Surviving power loss needs `fflush` followed by `fsync` on the descriptor.

---

## Phase 3: Building Safe Programs

*(Modules: [`09_data_structures`](09_data_structures/index.md), [`10_stdlib`](10_stdlib/index.md), [`11_undefined_behavior`](11_undefined_behavior/index.md))*

### Q3.1 — Pointer Invalidation (`09_data_structures`)

!!! question "Failure Mode & Contrast"
    You hold a pointer to `vec.data[0]` and push one more element. Why is the bug intermittent? What happens in the same situation in Go?

    ??? tip "Checkpoint Hint"
        The pointer breaks only when the push exceeds capacity and `realloc` moves the block. In Go, the old array stays alive while something refers to it, so you get stale data rather than invalid memory. Store an index, or reserve the capacity first.

### Q3.2 — The `feof` Loop (`10_stdlib`)

!!! question "Predict"
    Why does `while (!feof(f)) { fgets(buf, sizeof buf, f); puts(buf); }` usually print the last line twice?

    ??? tip "Checkpoint Hint"
        The end-of-file flag is set by a read that fails, not by reaching the end. After the last good line, `feof` is still false, the next `fgets` fails, and `buf` keeps its old contents. Use `while (fgets(buf, sizeof buf, f))`, then check `ferror`.

### Q3.3 — The Vanishing Overflow Check (`11_undefined_behavior`)

!!! question "Mechanism"
    For `int x`, why may the compiler delete `if (x + 1 < x) return ERROR;`? Write a check that it must keep.

    ??? tip "Checkpoint Hint"
        Signed overflow is undefined, so the compiler may assume that `x + 1` is always greater than `x`, making the condition false. Test before adding: `if (x == INT_MAX)`. For general sums, use `__builtin_add_overflow`, or C23's `ckd_add`.

### Q3.4 — The Allocation That Was Too Small (`11_undefined_behavior`)

!!! question "Failure Mode"
    A file header says `count = 0x4000000000000001`, and you call `malloc(count * 4)`. What size is requested on a 64-bit system?

    ??? tip "Checkpoint Hint"
        The product wraps to 4 bytes. The allocation succeeds and the loop writes far past it. Reject `count > SIZE_MAX / size`, and also enforce a sensible application limit. `calloc` checks the multiplication in modern C libraries.

---

## Phase 4: Systems Programming

*(Modules: [`12_systems_posix`](12_systems_posix/index.md), [`13_concurrency`](13_concurrency/index.md), [`14_networking`](14_networking/index.md))*

### Q4.1 — The Pipe That Never Ends (`12_systems_posix`)

!!! question "Mechanism & Failure Mode"
    The parent creates a pipe and forks a reader and a writer. The writer exits, but the reader hangs. Why?

    ??? tip "Checkpoint Hint"
        A reader sees end-of-file only when *every* copy of the write end is closed. `fork` duplicated it into the parent and the reader itself. Each process should close the ends it does not use.

### Q4.2 — Waiting in a Loop (`13_concurrency`)

!!! question "Mechanism"
    Why write `while (!ready) pthread_cond_wait(&cv, &mu);` instead of `if`? Why does the call need the mutex?

    ??? tip "Checkpoint Hint"
        A wakeup may be spurious, or another thread may consume the state first, so check again. The wait releases the mutex and sleeps as one atomic step. Otherwise a signal could arrive between your check and your sleep, and be lost.

### Q4.3 — False Sharing (`13_concurrency`)

!!! question "Mechanism"
    Two threads each increment their own atomic counter in one struct. It is correct, but slower than one thread. Why?

    ??? tip "Checkpoint Hint"
        Both counters sit on the same cache line, commonly 64 bytes, and that line bounces between cores on every write. Align each counter to its own line, or keep local totals and combine them at the end.

### Q4.4 — TCP Has No Messages (`14_networking`)

!!! question "Predict & Contrast"
    A client sends two 10-byte messages. What sizes can the server's `recv` calls return?

    ??? tip "Checkpoint Hint"
        Any split of the 20 bytes: 20; 10 and 10; 3 and 17; or many small reads. TCP preserves order, not boundaries. Buffer input for each connection and extract complete frames. Go's `conn.Read` behaves in the same way.

---

## Phase 5: Production & Large Codebases

*(Modules: [`15_optimizations`](15_optimizations/index.md), [`16_tooling`](16_tooling/index.md), [`17_large_codebases`](17_large_codebases/index.md))*

### Q5.1 — Same Work, Different Speed (`15_optimizations`)

!!! question "Mechanism"
    Summing a large matrix by column can be several times slower than by row. The additions are identical, so what differs?

    ??? tip "Checkpoint Hint"
        C stores rows contiguously. Row order uses every value in each cache line and suits the prefetcher. Column order jumps a full row each time and may use one value per line loaded. If the matrix fits in cache, the gap shrinks.

### Q5.2 — Why Hide a Struct? (`17_large_codebases`)

!!! question "Mechanism & Restraint"
    A header exposes only `typedef struct Kv Kv;`. What can you now change freely, and what does the caller give up?

    ??? tip "Checkpoint Hint"
        Size and fields can change without recompiling callers, who only hold a pointer. In exchange, callers cannot place the object on the stack, creation usually needs an allocation, and field access costs a function call unless link-time optimization removes it.

### Q5.3 — Joining a Large Codebase (`17_large_codebases`)

!!! question "Boundary & Restraint"
    On your first day in a 200,000-line C project, you find a function that handles errors in a way you dislike. What should you find out before changing it?

    ??? tip "Checkpoint Hint"
        Find out whether it is the project's convention, who calls it, and what the tests cover. `git log` and `git blame` often explain why. Consistency usually beats a local improvement, so propose a new convention separately from your fix.

---

## Next Steps

- Review the mechanics: [**Concepts to Brush Up On**](concepts-to-brush-up.md)
- Follow the sequence and gates: [**Roadmap**](roadmap.md)
- Pick a module: [**C Hub**](index.md)
