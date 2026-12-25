---
title: "16 · Tooling, Testing & Builds"
date: Wednesday 23rd December 2026 18:45:00
modified_date: Wednesday 23rd December 2026 18:45:00
summary: Phase 5 module guide covering Make, CMake, debugging, unit tests, static analysis, continuous integration and containers.
tags:
    - index
    - c
    - phase-5
    - tooling
    - testing
    - build
    - cindor
    - cindor-docs
hidden: false
is_index?: true
---

# 16 · Tooling, Testing & Builds

**Phase 5** · [Roadmap](../roadmap.md#phase-5-production-large-codebases) · [Concepts Refresher](../concepts-to-brush-up.md#4-the-compilation-model) · [Ponder Bank](../ponder-questions.md#phase-5-production-large-codebases)

## Module Objective & Pass Gate

C ships without a standard build tool, test runner, formatter or package manager. A professional C project assembles these deliberately, and makes them one command away.

!!! tip "Pass Gate"
    You pass this module when a fresh clone of `tinykv` can be built, tested under sanitizers, formatted and linted with one command each, and changing a header rebuilds exactly the files that use it.

!!! note "Use This Module Early"
    Return here whenever you need it. Write a basic `Makefile` as soon as Module 07 gives you more than one source file, and learn `gdb` during Phase 1. Phase 5 is where you complete the set.

---

## Mental-Model Refresh (Python & Go → C)

- **`go build` becomes a build system.** Make describes files and dependencies. CMake generates build files for Make or Ninja and is common in larger, cross-platform projects.
- **`go test -race` becomes separate builds.** Address and Thread sanitizers cannot be combined, so keep one configuration for each.
- **`gofmt` becomes `clang-format`** with a checked-in `.clang-format` file. The style is your choice, so make it once.
- **`go.mod` has no direct equivalent.** Dependencies come from system packages with `pkg-config`, vendored source, or managers such as vcpkg and Conan.
- **A debugger is a normal tool in C.** Learn `break`, `watch`, `bt`, `print` and how to open a core dump.

---

## Blank-File Coding Prompts (Existing Stubs)

Implement each untouched stub in `vault/languages/c/16_tooling/` from scratch:

1. **`Makefile`**: dependency-driven builds
    - Add `all`, `test`, `asan`, `tsan`, `fmt` and `clean`, with outputs in a separate build directory. Use pattern rules, and `-MMD -MP` for automatic header dependencies.
2. **`CMakeLists.txt`**: the same project, portable
    - Define a library, an executable and a test target. Use `target_compile_options` instead of global flags, and export `compile_commands.json`.
3. **`Justfile`**: developer shortcuts
    - Wrap common commands. State in a comment what Make does that `just` does not try to do.
4. **`Dockerfile`**: a small image
    - Use a multi-stage build with a non-root user. Compare a dynamically linked binary with a static one, and note the trade-offs of static glibc.
5. **`test_runner.c`**: a tiny test harness
    - Write `CHECK` and `RUN_TEST` macros that report file and line, continue after a failure and set the exit code. Then evaluate an existing framework such as Unity or cmocka.

---

## Companion Drills

- [ ] Debug a crash from a core dump, without rerunning the program.
- [ ] Use a `gdb` watchpoint to find who overwrites a variable.
- [ ] Set up continuous integration that builds with GCC and Clang, with `-Werror` and sanitizers.
- [ ] Measure test coverage with `--coverage` and `gcov`.
- [ ] Cross-compile a program for another architecture and run it with QEMU.

---

## Module Ponder Questions

1. **Failure Mode**: What does a Makefile without header dependencies eventually do to you? *(See [Q2.4](../ponder-questions.md#q24-stale-objects-07_compilation_linking))*
2. **Mechanism**: Why might a bug vanish when you add `-g -O0`, or run under a debugger?
3. **Restraint**: Why is `-Werror` useful in continuous integration but unfriendly in a released source package?
4. **Cross-Language Contrast**: What does the lack of a standard package manager change about how C projects choose dependencies?

---

[← 15 · Optimization & Profiling](../15_optimizations/index.md) · [C Hub](../index.md) · Next Module: [**17 · Architecture & Large Codebases →**](../17_large_codebases/index.md)
