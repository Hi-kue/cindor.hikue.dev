---
title: "11 · Networking & HTTP"
date: Monday 7th December 2026 19:00:00
modified_date: Monday 7th December 2026 19:00:00
summary: Phase 4 module guide covering raw TCP servers and framing, production http.Server and http.Client timeouts, connection reuse, body draining and middleware chaining.
tags:
    - index
    - go
    - phase-4
    - networking
    - http
    - system-design
    - cindor
    - cindor-docs
hidden: false
is_index?: true
---

# 11 · Networking & HTTP

**Phase 4** · [Roadmap](../roadmap.md#phase-4-production-go-networking-sql-profiling-ostooling) · [Concepts Refresher](../concepts-to-brush-up.md#5-io-composition-time-networking-os-database-reality) · [Ponder Bank](../ponder-questions.md#phase-4-production-go-networking-sql-profiling-ostooling)

## Module Objective & Pass Gate

Understand networking from the byte stream up: first a raw TCP server with your own framing, then production-safe `net/http` clients and servers with explicit timeouts and composable middleware.

!!! tip "Pass Gate"
    You pass this module when, from blank files, you can write all three `.go` stubs plus the TCP companion drill. Your HTTP server must set `ReadHeaderTimeout`, `ReadTimeout`, `WriteTimeout` and `IdleTimeout` and shut down gracefully. Your client must use its own timeout, drain and close bodies, and respect a context. Your middleware chain must pass `go test -race` using `httptest`.

---

## Mental-Model Refresh (Python & TypeScript → Go)

- **TCP is a byte stream, not a message stream.** One `conn.Read(buf)` may return half a message or three. You need explicit framing (delimiter, length prefix) and `bufio.Reader` / `io.ReadFull`. Python's `socket.recv` has the same trap, but frameworks usually hide it.
- **Goroutine-per-connection is the idiom.** Accept in a loop, `go handle(conn)`. There is no event loop to block, and blocking I/O is cheap because the runtime parks the goroutine. That is why Go servers don't need `async`/`await`.
- **`net/http` zero values are unsafe for production.** `http.Get`, `http.ListenAndServe` and `http.Client{}` have **no timeouts**. A slow client can hold a connection and goroutine forever (slowloris), and a hung upstream blocks your handler forever.
- **A handler is just `func(w http.ResponseWriter, r *http.Request)`**, so middleware is `func(http.Handler) http.Handler`. It is the same idea as Express/Koa or Django middleware, but typed and without a framework.
- **Connection reuse requires reading the body to EOF** and closing it. Skipping that makes the transport throw the connection away, so every request pays a new TCP/TLS handshake.
- **`r.Context()` is cancelled when the client disconnects** (or the server shuts down). Pass it down to everything you call.

---

## Blank-File Coding Prompts (Existing Stubs)

Implement each untouched `.go` stub in `vault/languages/go/11_networking_http/` from scratch:

1. **`client.go`** *(Maps to: HTTP Client)*
   - Build an `*http.Client` with an overall `Timeout` and a tuned `http.Transport` (`MaxIdleConnsPerHost`, `IdleConnTimeout`, `TLSHandshakeTimeout`, dial timeout).
   - Write `getJSON(ctx, url, out any) error` using `http.NewRequestWithContext`. Check `StatusCode`, cap the body with `io.LimitReader`, drain remaining bytes, and `defer resp.Body.Close()`.
   - Add retries with exponential backoff **and jitter** for idempotent requests only. Stop on `ctx.Done()`. Test against an `httptest.Server` that fails twice then succeeds.
2. **`server.go`** *(Maps to: HTTP Server, TCP Server)*
   - Create an `http.ServeMux` using Go 1.22+ method/wildcard patterns (`"GET /links/{id}"`, `r.PathValue("id")`) with a JSON handler and consistent error responses.
   - Build an `http.Server` with all four timeouts, `MaxHeaderBytes`, and graceful `Shutdown(ctx)` driven by `signal.NotifyContext` (the signal drill itself lives in [`13_tooling`](../13_tooling/index.md)).
   - **TCP companion** (same file, separate function): `net.Listen("tcp", ...)` → `Accept` loop → goroutine per `net.Conn`, speaking a newline-delimited protocol (`PING`, `ECHO x`, `SET k v`/`GET k`). Set per-connection `SetReadDeadline`, bound the line length, and handle clean disconnects.
3. **`middleware.go`** *(Maps to: HTTP Server middleware patterns)*
   - Write composable `func(http.Handler) http.Handler` middleware: request ID (stored via a typed context key), `slog` access log capturing status and duration (wrap `ResponseWriter`), panic recovery returning `500`, and a per-IP token-bucket limiter returning `429`.
   - Write a `Chain(h http.Handler, mws ...Middleware) http.Handler` helper. Document the execution order and test it with `httptest.NewRecorder`.

---

## Go by Example Companion Drills (3/3 Covered)

- [ ] **HTTP Client** — `http.Get` for learning only, then the production client above (`client.go`).
- [ ] **HTTP Server** — handlers, `ServeMux`, reading query/headers/body, and writing JSON (`server.go`).
- [ ] **TCP Server** — `net.Listen`, `Accept`, `net.Conn`, `bufio.NewReader(conn).ReadString('\n')`, goroutine per connection (`server.go`).

!!! note "Beyond Go by Example"
    Go by Example shows the happy path. This module adds server/client timeouts, body draining, deadlines on raw connections, graceful shutdown, middleware ordering, and `httptest`. Test with `curl`, `nc` and `httptest`, not just a browser.

---

## Module Ponder Questions

1. **Mechanism**: On a raw `net.Conn` TCP server, why is a single `conn.Read(buf)` *not* guaranteed to return one complete client message? Name two framing strategies and their trade-offs. *(See [Q4.1](../ponder-questions.md#q41-raw-tcp-framing-vs-http-11_networking_http))*
2. **Failure Mode**: Why is `http.Get(url)` dangerous in production backend code, and what happens to keep-alive connection pooling if you close `resp.Body` without draining it? *(See [Q4.2](../ponder-questions.md#q42-default-httpget-un-drained-response-bodies-11_networking_http))*
3. **Failure Mode**: Which of `ReadHeaderTimeout`, `ReadTimeout`, `WriteTimeout` and `IdleTimeout` stops a slowloris attacker, and why does `WriteTimeout` interact badly with streaming responses?
4. **Predict**: In `Chain(h, A, B, C)`, which middleware sees the request first? Where must panic-recovery sit relative to logging so panics are still logged?
5. **Boundary & Restraint**: When is the standard library `net/http` enough, and when does a router/framework earn its dependency? What does Go 1.22 `ServeMux` still lack?

---

## Bridge to System Design

- **Timeouts, retries & jitter** → the *retry storm* and *cascading failure* defenses in [`CONCEPTS.md`](https://codeberg.org/Cindor/cindor-docs/src/branch/main/CONCEPTS.md). Only retry idempotent operations, with a budget.
- **Rate-limiting middleware** → Token-bucket limiter at the edge, scaling story in [Q5.1](../ponder-questions.md#q51-scaling-an-in-memory-rate-limiter).
- **Connection limits & file descriptors** → the true ceiling for "50k connections" ([Q5.2](../ponder-questions.md#q52-50000-concurrent-connections-go-vs-python-vs-nodejs)).
- **Graceful shutdown & health checks** → `Shutdown` + readiness/liveness endpoints behind a load balancer. See the [System Design](../../../system-design/index.md) hub.

---

[← 10 · Standard Library](../10_stdlib/index.md) · [Go Hub](../index.md) · Next Module (Phase 4): [**12 · Databases →**](../12_databases/index.md)
