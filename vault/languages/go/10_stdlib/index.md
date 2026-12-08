---
title: "10 · Standard Library"
date: Monday 7th December 2026 19:00:00
modified_date: Monday 7th December 2026 19:00:00
summary: Phase 3 module guide covering context, io streaming, JSON/XML, time, log/slog, strings, regex, templates, hashing, encoding, files, paths and number parsing.
tags:
    - index
    - go
    - phase-3
    - stdlib
    - io
    - system-design
    - cindor
    - cindor-docs
hidden: false
is_index?: true
---

# 10 · Standard Library

**Phase 3** · [Roadmap](../roadmap.md#phase-3-concurrency-standard-library-fluency) · [Concepts Refresher](../concepts-to-brush-up.md#5-io-composition-time-networking-os-database-reality) · [Ponder Bank](../ponder-questions.md#phase-3-concurrency-standard-library)

## Module Objective & Pass Gate

Become fluent in the parts of the standard library you will use every day: `context` for cancellation, `io.Reader`/`io.Writer` composition for streaming, `encoding/*`, `time`, `log/slog`, and the string/file/path toolbox. This module has the most `gobyexample.com` topics (22).

!!! tip "Pass Gate"
    You pass this module when you can write all four `.go` stubs plus all 22 mapped drills from a blank file, and build a streaming pipeline (file → `bufio.Scanner` → transform → `gzip`/`sha256` → file) that never holds the whole payload in memory. Your `context` usage must be leak-free under `go test -race`, and you must explain why `time.Time` `==` can fail.

---

## Mental-Model Refresh (Python & TypeScript → Go)

- **Everything streams through two tiny interfaces**: `io.Reader` (`Read(p []byte) (n int, err error)`) and `io.Writer`. Compression, hashing, base64, JSON and HTTP bodies all compose by wrapping one around another, unlike Python's `read()` returning whole strings or Node streams' event model.
- **`Read` contract**: it may return `n > 0` *and* an error, and may return fewer bytes than requested. Always process `p[:n]` before looking at `err`. `io.EOF` is a sentinel, not a failure.
- **`context.Context` is an explicit parameter**: the first argument of anything that blocks, does I/O or can be cancelled. Unlike Python's `asyncio` cancellation or JS `AbortSignal`, it is a value you pass, derive (`WithCancel`, `WithTimeout`, `WithDeadline`) and **always `defer cancel()`**. Never store it in a struct.
- **Time has two clocks**: `time.Now()` carries wall *and* monotonic readings. Use `Equal`, not `==`, to compare instants. Layouts use the reference time `Mon Jan 2 15:04:05 MST 2006` instead of `%Y-%m-%d`.
- **Structured logs are first-class**: `log/slog` gives key/value records, levels and swappable text/JSON handlers. Think `structlog` / `pino`, built in.
- **`encoding/json` uses struct tags and reflection**: unexported fields are ignored, `omitempty` has sharp edges, and `json.Decoder` streams while `json.Unmarshal` needs the full buffer.

---

## Blank-File Coding Prompts (Existing Stubs)

Implement each untouched `.go` stub in `vault/languages/go/10_stdlib/` from scratch:

1. **`context_lib.go`** *(Maps to: Context)*
   - Write a `fetch(ctx, id)`-style function that simulates slow work with a `select` on `ctx.Done()` and a timer. Call it with `WithTimeout`, with manual `WithCancel`, and with a parent cancelled midway. Print `ctx.Err()` and `context.Cause`.
   - Pass a request-scoped value with `WithValue` using an unexported key type, and write down why `string` keys are a bug.
   - Prove no goroutine leaks (compare `runtime.NumGoroutine()` before/after, or use a test helper).
2. **`io_lib.go`** *(Maps to: Reading Files, Writing Files, Line Filters, File Paths, Directories, Temporary Files and Directories, SHA256, Base64)*
   - Build a pipeline using only `io` primitives: `os.Open` → `io.TeeReader` (feeding a `sha256.New()` hasher) → `gzip.NewWriter` → `os.Create`. Print the hex digest and compare sizes.
   - Write a **line filter** with `bufio.Scanner` that upper-cases stdin. Then feed it a line longer than 64 KiB, observe `bufio.ErrTooLong`, and fix it with `scanner.Buffer` or by switching to `bufio.Reader`.
   - Add helpers using `io.Copy`, `io.LimitReader`, `io.MultiWriter` and `io.Pipe`. Check the `Close()` error of the writable file explicitly.
3. **`json_lib.go`** *(Maps to: JSON, XML)*
   - Define a struct with tags (`json:"name,omitempty"`, `json:"-"`) and a `time.Time` field. Marshal, unmarshal, and round-trip it, then decode an *unknown* shape into `map[string]any` and note what numbers become.
   - Implement a custom `MarshalJSON`/`UnmarshalJSON` pair (or `encoding.TextMarshaler`) for an `iota` enum from [`01_basics`](../01_basics/index.md).
   - Stream-decode a JSON array element by element with `json.Decoder` (`dec.Token`/`dec.Decode`) and `DisallowUnknownFields`. Repeat the same struct in XML.
4. **`math_lib.go`** *(Maps to: Random Numbers, Number Parsing, plus `math` and `math/big` basics)*
   - Generate values with `math/rand/v2` (seeded `PCG` for reproducible tests, default top-level functions otherwise). Write down why this is **not** for tokens or passwords (`crypto/rand`).
   - Parse numbers with `strconv.ParseInt`/`ParseFloat`/`Atoi` and handle `*strconv.NumError` via `errors.As`. Demonstrate float equality pitfalls with an epsilon comparison, and integer overflow wraparound.

---

## Go by Example Companion Drills (22/22 Covered)

These topics extend past the four stub names. Do them as extra functions inside the stub files above (**no new `.go` files**), or as subtests in a `*_test.go` beside them:

- [ ] **Context** — cancellation, deadlines, values (`context_lib.go`).
- [ ] **Logging (`log/slog`)** — `slog.New(slog.NewJSONHandler(...))`, levels, `With`, groups, and `slog.SetDefault` (`context_lib.go`).
- [ ] **String Functions** — `strings.Split/Join/Fields/Contains/HasPrefix/Replace/Builder/EqualFold` (`io_lib.go`).
- [ ] **String Formatting** — `fmt` verbs `%v %+v %#v %T %q %x %08.3f %-10s %w`, `Sprintf`, `Fprintf` to any `io.Writer` (`io_lib.go`).
- [ ] **Text Templates** — `text/template` with pipelines, `range`, `if`, custom `FuncMap` (`io_lib.go`).
- [ ] **Regular Expressions** — `regexp.MustCompile`, `FindAllStringSubmatch`, named groups, `ReplaceAllStringFunc`. Note RE2 has no backreferences, in exchange for linear-time matching (`io_lib.go`).
- [ ] **JSON** — marshal/unmarshal, tags, streaming (`json_lib.go`).
- [ ] **XML** — `encoding/xml` attrs, nesting, `xml:",chardata"` (`json_lib.go`).
- [ ] **Time** — `time.Now`, `Date`, `Add`, `Sub`, `Truncate`, `Equal`, `Before/After`, durations (`context_lib.go`).
- [ ] **Epoch** — `Unix`, `UnixMilli`, `UnixNano`, `time.Unix(...)` round-trips (`context_lib.go`).
- [ ] **Time Formatting / Parsing** — layouts, `time.Parse` vs. `ParseInLocation`, time zones via `LoadLocation` (`context_lib.go`).
- [ ] **Random Numbers (`math/rand/v2`)** — `IntN`, `Float64`, `NewPCG`, `Shuffle` (`math_lib.go`).
- [ ] **Number Parsing** — `strconv` bases, bit sizes and errors (`math_lib.go`).
- [ ] **URL Parsing** — `net/url`: scheme, host, port, query `Values`, `Query().Get`, escaping (`io_lib.go`).
- [ ] **SHA256 Hashes** — `sha256.New()` + `io.Copy`, `hex.EncodeToString` (`io_lib.go`).
- [ ] **Base64 Encoding** — `StdEncoding` vs. `URLEncoding` vs. `RawURLEncoding` (`io_lib.go`).
- [ ] **Reading Files** — `os.ReadFile`, `os.Open` + `Seek`/`Read`, `bufio.Reader` (`io_lib.go`).
- [ ] **Writing Files** — `os.WriteFile`, `os.Create`, `bufio.Writer` + `Flush`, `f.Sync()` (`io_lib.go`).
- [ ] **Line Filters** — `bufio.Scanner` over `os.Stdin` (`io_lib.go`).
- [ ] **File Paths** — `path/filepath` `Join/Base/Dir/Ext/Rel/Clean` and why not to use string concatenation (`io_lib.go`).
- [ ] **Directories** — `os.MkdirAll`, `os.ReadDir`, `filepath.WalkDir` (`io_lib.go`).
- [ ] **Temporary Files and Directories** — `os.CreateTemp`, `os.MkdirTemp`, `defer os.RemoveAll` (`io_lib.go`).

---

## Module Ponder Questions

1. **Failure Mode**: Why can comparing two `time.Time` values with `==` fail after a JSON round-trip even though both represent the same instant? What is the correct comparison? *(See [Q3.5](../ponder-questions.md#q35-timetime-wall-vs-monotonic-clock-surprise-10_stdlib))*
2. **Mechanism & Restraint**: Why is `io.ReadAll(resp.Body)` dangerous on untrusted input, and how do `io.LimitReader` / streaming `Decoder`s change the memory profile from O(file) to O(1)? *(See [Q3.6](../ponder-questions.md#q36-streaming-io-vs-ioreadall-10_stdlib))*
3. **Predict**: What does `json.Unmarshal` do with a field called `userID` when the struct field is unexported? And how will `1e3` and `9007199254740993` land in a `map[string]any`?
4. **Cross-Language Contrast**: Why does passing `ctx` explicitly everywhere feel noisy compared with Python/JS cancellation, and what bug class does that noise prevent?
5. **Failure Mode**: `bufio.Scanner` silently stops on a long line in a log-processing job. How does it surface, and when should you switch to `bufio.Reader.ReadLine`/`ReadString`?

---

## Bridge to System Design

- **Timeouts & cancellation** → `context` deadlines propagated across calls are the Go form of *deadline propagation* in distributed systems, preventing retry storms and wasted work.
- **Streaming & backpressure** → `io.Pipe`/`io.Copy` with bounded buffers is how you avoid memory blowups on large uploads and exports.
- **Observability** → `log/slog` with request IDs and structured attributes is the foundation of tracing/log correlation in the [System Design](../../../system-design/index.md) hub and [`CONCEPTS.md`](https://codeberg.org/Cindor/cindor-docs/src/branch/main/CONCEPTS.md).
- **Durable writes** → `bufio.Writer.Flush`, `File.Sync` and checked `Close()` are the building blocks of the Phase 5 WAL/Bitcask store ([Q5.4](../ponder-questions.md#q54-wal-bitcask-durability-vs-throughput)).

---

[← 06 · Concurrency](../06_concurrency/index.md) · [Go Hub](../index.md) · Next Module (Phase 4): [**11 · Networking & HTTP →**](../11_networking_http/index.md)
