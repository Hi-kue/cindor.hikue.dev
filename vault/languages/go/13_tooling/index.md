---
title: "13 · Tooling, OS & Builds"
date: Monday 7th December 2026 19:00:00
modified_date: Monday 7th December 2026 19:00:00
summary: Phase 4 module guide covering build tags, go:embed, CLI args/flags/subcommands, env vars, os/exec, syscall.Exec, signals, os.Exit, cross-compilation, Makefile/Justfile and multi-stage Docker builds.
tags:
    - index
    - go
    - phase-4
    - tooling
    - os
    - system-design
    - cindor
    - cindor-docs
hidden: false
is_index?: true
---

# 13 · Tooling, OS & Builds

**Phase 4** · [Roadmap](../roadmap.md#phase-4-production-go-networking-sql-profiling-ostooling) · [Concepts Refresher](../concepts-to-brush-up.md#6-measurement-profiling-build-tooling) · [Ponder Bank](../ponder-questions.md#phase-4-production-go-networking-sql-profiling-ostooling)

## Module Objective & Pass Gate

Turn a Go program into a shippable, well-behaved binary: a CLI with flags and subcommands, embedded assets, correct signal handling and exit codes, reproducible builds, and a small container image.

!!! tip "Pass Gate"
    You pass this module when, from blank files, you can write `tags.go` plus the `Makefile`, `Justfile` and Dockerfile stubs, and complete all 9 mapped drills. Your CLI must have `serve`/`migrate`/`stats`-style subcommands, config from flags **and** env, a graceful shutdown on `SIGINT`/`SIGTERM`, and a correct exit code. A multi-stage image should run as a non-root user.

!!! warning "Two pre-existing quirks to check before you start"
    1. The stub is named **`Dockefile`** (typo, missing `r`). Docker's default is `Dockerfile`. Leave the stub as is and build with `docker build -f 13_tooling/Dockefile .`, or rename it yourself when you reach this step.
    2. `go.mod` declares `go 1.27.1`. Run `go version` and make sure your toolchain is at least that new (or let `GOTOOLCHAIN=auto` fetch it) before expecting `go build ./...` to work.

---

## Mental-Model Refresh (Python & TypeScript → Go)

- **One static binary.** No interpreter, virtualenv or `node_modules` on the target. Go cross-compiles from any host by setting `GOOS`/`GOARCH`, and with `CGO_ENABLED=0` the result runs in a `scratch` or distroless image.
- **Build tags select code at compile time**: `//go:build linux && amd64` (plus filename suffixes like `_windows.go`) replaces `if sys.platform == ...` runtime checks and dead-code bundling in JS.
- **`//go:embed` bakes files into the binary** (`string`, `[]byte`, or `embed.FS`), so migrations, templates and static assets ship with the program, unlike runtime file reads that break when the working directory changes.
- **`flag` is simple on purpose.** Subcommands are separate `flag.NewFlagSet`s dispatched on `os.Args[1]`. Think `argparse` subparsers without the framework. Config precedence you should decide and document: flags > env > defaults.
- **Two ways to run another program**: `os/exec` **spawns a child** and you stay alive (like `subprocess.run`). `syscall.Exec` **replaces your process image** (the `exec()` syscall): same PID, nothing after it runs on success.
- **Signals arrive on a channel** (`signal.Notify`) or cancel a context (`signal.NotifyContext`). Handle `SIGINT` and `SIGTERM`, since containers send `SIGTERM` and wait a grace period before `SIGKILL`.
- **`os.Exit` skips `defer`.** The runtime exits immediately, so deferred cleanup, flushes and `Close()` calls never run. Do the work in a `run() error` function and call `os.Exit` only in `main`.

---

## Blank-File Coding Prompts (Existing Stubs)

Implement each untouched file in `vault/languages/go/13_tooling/` from scratch:

1. **`tags.go`** *(Maps to: Embed Directive, Command-Line Arguments/Flags/Subcommands, Environment Variables, Spawning/Exec'ing Processes, Signals, Exit)*
   - Add a build-tag constraint at the top, and write down which files are included for `GOOS=linux` vs. `GOOS=windows` (`go list -f '{{.GoFiles}}'`, `go build -tags`).
   - Use `//go:embed` for one file (`string`) and one directory (`embed.FS`), then list and read from the `FS`.
   - Implement a `main` that is only `os.Exit(run(os.Args[1:]))`. `run` dispatches subcommands through separate `FlagSet`s, reads env fallbacks (`os.LookupEnv`), and returns exit codes (`0` ok, `2` usage, `1` failure).
   - Drill the process APIs: spawn a command with `exec.CommandContext`, capture stdout/stderr separately, check `*exec.ExitError`, and pipe one command into another. Then replace the process with `syscall.Exec` and observe that code after it never runs.
   - Drill signals: `signal.NotifyContext(ctx, os.Interrupt, syscall.SIGTERM)`, finish in-flight work within a deadline, then exit.
2. **`Makefile`**
   - Targets: `build`, `test` (with `-race`), `vet`, `fmt`, `bench`, `cover`, `clean`, each marked `.PHONY`. Inject a version via `-ldflags "-X main.version=$(VERSION)"`, and add `build-linux`/`build-darwin` cross-compile targets.
3. **`Justfile`**
   - The same developer tasks as the Makefile, using recipes with parameters and defaults (for example `just run subcmd`). Compare the ergonomics against `make` in a short comment.
4. **`Dockefile`** *(sic)*
   - Multi-stage build: a `golang` builder stage that caches modules (`go mod download` before copying source) and builds with `CGO_ENABLED=0 -trimpath`, then a `scratch` or distroless final stage running as a non-root `USER`.
   - Add a `.dockerignore`-style checklist in a comment, and `EXPOSE`/`ENTRYPOINT` using exec form so signals reach your process (PID 1 rules).

---

## Go by Example Companion Drills (9/9 Covered)

All drills live as functions or subcommands inside `tags.go` (**no new `.go` files**):

- [ ] **Embed Directive** — `//go:embed` for files, directories and `embed.FS` (`tags.go`).
- [ ] **Command-Line Arguments** — `os.Args`, argument slicing, and why `os.Args[0]` differs under `go run` (`tags.go`).
- [ ] **Command-Line Flags** — `flag.String/Int/Bool/Duration`, `flag.Parse`, `flag.Usage` (`tags.go`).
- [ ] **Command-Line Subcommands** — `flag.NewFlagSet` per subcommand and per-command help (`tags.go`).
- [ ] **Environment Variables** — `os.Getenv` vs. `os.LookupEnv`, `os.Environ`, `os.Setenv` (`tags.go`).
- [ ] **Spawning Processes** — `os/exec`: `Command`, `Output`, `CombinedOutput`, stdin pipes, `Start`/`Wait` (`tags.go`).
- [ ] **Exec'ing Processes** — `syscall.Exec` with `exec.LookPath` and an explicit `argv`/`envv` (`tags.go`).
- [ ] **Signals** — `signal.Notify` and `signal.NotifyContext` (`tags.go`).
- [ ] **Exit** — `os.Exit(code)` and its bypass of `defer` (`tags.go`).

---

## Module Ponder Questions

1. **Mechanism**: What is the fundamental OS difference between spawning a child with `os/exec` and replacing the current process with `syscall.Exec`? What happens to the PID, open file descriptors and the Go runtime? *(See [Q4.5](../ponder-questions.md#q45-osexec-vs-syscallexec-13_tooling))*
2. **Failure Mode**: Why does calling `os.Exit(1)` inside `main` silently skip every `defer`, and how does the `run() error` pattern fix it? Why is ignoring `Close()` on a writable file a durability bug? *(See [Q2.4](../ponder-questions.md#q24-defer-timing-writable-close-durability-07_error_handling-13_tooling))*
3. **Failure Mode**: Your container ignores `docker stop` and is killed after 10 s. Name two causes (PID 1 signal handling, shell-form `ENTRYPOINT`, missing handler) and the fix for each.
4. **Predict**: What does `go build` select if a package has `x_linux.go`, `x_windows.go` and a `//go:build !linux` file, and what fails to compile on macOS?
5. **Boundary & Restraint**: When is `embed.FS` the wrong choice (large or frequently changing assets), and when is a `flag`-only CLI outgrown (`cobra`, config files)?

---

## Bridge to System Design

- **Graceful shutdown & deployments** → handling `SIGTERM`, draining in-flight requests and failing readiness first is the core of zero-downtime rollouts described in [`CONCEPTS.md`](https://codeberg.org/Cindor/cindor-docs/src/branch/main/CONCEPTS.md) and the [System Design](../../../system-design/index.md) hub.
- **Twelve-factor config** → env/flag precedence and secrets-not-in-image is how the same artifact runs in every environment.
- **Reproducible builds & small images** → `-trimpath`, pinned base images, and static binaries shrink attack surface and cold-start time, directly useful for the Phase 5 load-test setup.
- **Process supervision** → `os/exec` plus context timeouts is how workers and sidecars run subprocesses safely, and the same exit-code discipline feeds orchestrators' restart policies.

---

## Phase 4 Gate Capstone

Finish with the [Phase 4 Pass Gate](../roadmap.md#phase-4-production-go-networking-sql-profiling-ostooling): the single-node **URL shortener** (`shortlink`) with timeouts, middleware, pooled SQL storage, subcommands, embedded migrations, graceful shutdown and one measured optimization. Then continue to the Phase 5 bridge in the [System Design](../../../system-design/index.md) hub.

---

[← 08 · Optimizations & Profiling](../08_optimizations/index.md) · [Go Hub](../index.md) · Next (Phase 5): [**System Design with Go →**](../roadmap.md#phase-5-system-design-with-go-the-bridge)
