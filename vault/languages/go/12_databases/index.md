---
title: "12 · Databases (database/sql)"
date: Monday 7th December 2026 19:00:00
modified_date: Monday 7th December 2026 19:00:00
summary: Phase 4 module guide covering database/sql connection pools, QueryContext cancellation, rows.Close() discipline, transactions and isolation across SQLite, PostgreSQL and MariaDB.
tags:
    - index
    - go
    - phase-4
    - databases
    - sql
    - system-design
    - cindor
    - cindor-docs
hidden: false
is_index?: true
---

# 12 · Databases (`database/sql`)

**Phase 4** · [Roadmap](../roadmap.md#phase-4-production-go-networking-sql-profiling-ostooling) · [Concepts Refresher](../concepts-to-brush-up.md#5-io-composition-time-networking-os-database-reality) · [Ponder Bank](../ponder-questions.md#phase-4-production-go-networking-sql-profiling-ostooling)

## Module Objective & Pass Gate

Use SQL from Go the way production services do: a tuned connection pool, context-aware queries, leak-free row iteration, explicit transactions, and a storage layer hidden behind the consumer-owned interface from [`05_interfaces`](../05_interfaces/index.md).

!!! tip "Pass Gate"
    You pass this module when, from blank files, you can write all three `.go` stubs against SQLite, PostgreSQL and MariaDB, using parameterized queries only. You must configure pool limits and explain each one, cancel an in-flight query through a context, and run a transaction with correct rollback on every error path. All of it must pass `go test -race`.

!!! note "Not on Go by Example"
    `gobyexample.com` has **no database topics (0/85)**. This module is entirely "beyond Go by Example", and it is the heart of the URL-shortener thread project.

---

## Mental-Model Refresh (Python & TypeScript → Go)

- **`*sql.DB` is a pool, not a connection.** It is safe for concurrent use, opens connections lazily, and should be created **once** and shared. Don't open and close it per request. It is closer to SQLAlchemy's engine or `pg.Pool` than to a `connection` object.
- **Pool knobs**: `SetMaxOpenConns` (hard cap, protects the DB), `SetMaxIdleConns`, `SetConnMaxLifetime` (survive failovers/LB), `SetConnMaxIdleTime`. Unlimited open connections is the default, and it is a production incident waiting to happen.
- **Drivers register themselves** via blank import (`_ "modernc.org/sqlite"`, `_ "github.com/jackc/pgx/v5/stdlib"`, `_ "github.com/go-sql-driver/mysql"`), then `sql.Open(driverName, dsn)`. `Open` doesn't connect, so call `PingContext`.
- **Always use the `Context` variants** (`QueryContext`, `ExecContext`, `BeginTx`). They tie query lifetime to the request so a client disconnect frees the connection.
- **`rows.Close()` returns the connection to the pool.** Forgetting it leaks the connection, and the pool slowly starves. `defer rows.Close()`, then check `rows.Err()` after the loop.
- **Nulls and scanning**: `sql.NullString`/`sql.Null[T]` or pointer targets. No ORM magic, so you map columns to fields explicitly.
- **Transactions**: `tx, err := db.BeginTx(ctx, opts)` pins one connection. `defer tx.Rollback()` is safe after `Commit` and makes every early return correct.

---

## Blank-File Coding Prompts (Existing Stubs)

Implement each untouched `.go` stub in `vault/languages/go/12_databases/` from scratch. All three satisfy the **same** small consumer-owned interface (for example `LinkStore` with `Create`, `Get`, `IncrementClicks`, and `List`) so you feel what's portable and what isn't:

1. **`sqlite.go`** *(local, zero-setup; the thread project's v1 store)*
   - Open a file DB in WAL mode with `busy_timeout` and foreign keys enabled via DSN pragmas. Create the schema with idempotent migrations.
   - Implement the store interface with parameterized queries. Handle "row not found" by mapping `sql.ErrNoRows` to **your own sentinel** (see [`07_error_handling`](../07_error_handling/index.md)).
   - Note why a single-writer database wants `SetMaxOpenConns` small for writes, and demonstrate a `database is locked` failure on purpose.
2. **`postgres.go`** *(Docker/local server)*
   - Connect via `pgx` (stdlib or native pool). Configure the pool, call `PingContext` with a timeout, and run the same store interface.
   - Use `$1`-style placeholders, `RETURNING`, `ON CONFLICT DO NOTHING/UPDATE`, and map a unique-violation error (SQLSTATE `23505`) to a "conflict" sentinel using `errors.As`.
   - Write a transactional "create link + audit row" function with `BeginTx`, `defer Rollback`, and `Commit`. Then run it with `sql.TxOptions{Isolation: sql.LevelSerializable}` and handle serialization-failure retries.
3. **`mariadb.go`** *(Docker/local server)*
   - Same interface via `go-sql-driver/mysql`. Note the differences: `?` placeholders, `parseTime=true`, `utf8mb4`, last-insert-id vs. `RETURNING`, and duplicate-key error `1062`.
   - Write one test that runs the **same table-driven contract tests** against all three stores (skip if the server isn't reachable) to prove the interface abstraction holds.

---

## Go by Example Companion Drills (0/0 — Beyond Go by Example)

No `gobyexample.com` topics map here, so these are the drills that stand in for them. Do them as extra functions in the stubs above (**no new `.go` files**):

- [ ] **Pool exhaustion**: set `SetMaxOpenConns(2)`, hold two connections open via un-closed `rows`, and watch the third query hang. Fix it with `rows.Close()` and a context timeout.
- [ ] **Cancellation**: start `SELECT pg_sleep(10)` (or a slow SQLite query), cancel the context after 100 ms, and confirm the query actually stops.
- [ ] **N+1 vs. batch**: fetch 1,000 links with one query per row, then with one `IN (...)`/join. Measure it with a benchmark from [`08_optimizations`](../08_optimizations/index.md).
- [ ] **Prepared statements**: `db.PrepareContext` for a hot query and note when it helps and when it pins a connection.
- [ ] **Migrations**: ordered `.sql` files applied idempotently (embedding them with `//go:embed` is covered in [`13_tooling`](../13_tooling/index.md)).

---

## Module Ponder Questions

1. **Failure Mode**: If a handler's HTTP client disconnects mid-query, how does `r.Context()` propagate through `db.QueryContext` into PostgreSQL, and what happens to pool saturation if you ignore it? *(See [Q4.3](../ponder-questions.md#q43-rcontext-cancellation-into-postgresql-12_databases-11_networking_http))*
2. **Mechanism**: Why does an un-closed `*sql.Rows` leak a *connection* rather than just memory, and what does `rows.Err()` catch that the `for rows.Next()` loop doesn't?
3. **Predict**: `SetMaxOpenConns(10)` with 200 concurrent requests, each holding a connection for 50 ms. What is the throughput ceiling and where does queueing show up in your latency percentiles?
4. **Boundary & Restraint**: When is `database/sql` + hand-written SQL the right call, and when does `sqlc` or an ORM pay off? What is lost when you hide SQL?
5. **Cross-Language Contrast**: How does Go's explicit pool and `Tx` compare to Python's SQLAlchemy session or Django's implicit autocommit/`atomic()`, and which failure modes become visible?

---

## Bridge to System Design

- **Connection pooling & backpressure** → the DB pool is a *bulkhead*. Size it from DB capacity, not from request concurrency, then let excess requests queue or fail fast.
- **Transactions & isolation** → the ACID/anomaly discussion in [`CONCEPTS.md`](https://codeberg.org/Cindor/cindor-docs/src/branch/main/CONCEPTS.md) becomes concrete when you provoke a serialization failure.
- **Idempotency & outbox** → unique constraints plus `ON CONFLICT` make idempotent writes, the base of the Phase 5 *idempotent outbox worker*. See the [System Design](../../../system-design/index.md) hub.
- **Replication & scale** → once one DB isn't enough, read replicas and sharding change your `LinkStore` interface assumptions (staleness, routing).

---

[← 11 · Networking & HTTP](../11_networking_http/index.md) · [Go Hub](../index.md) · Next Module (Phase 4): [**08 · Optimizations & Profiling →**](../08_optimizations/index.md)
