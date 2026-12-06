# Engineer Growth Plan: One Day at a Time

Nov 26, 2026 · @Hikue

## Start here

Begin on Monday, November 30, with one language, SQL and one project, and add the rest in order. Studying four languages, system design and databases at once is the main way this plan would fail.

This plan assumes about 3 hours a day, every day (about 21 hours a week), for 52 weeks. Each day is three 1-hour blocks zminute breaks between them, 3 hours 40 minutes in all.

1. **One thread project.** Build a URL shortener on one machine, then make it distributed over the year. Each new concept gets applied to it.
2. **Language order.** Rebuild Python from a blank file, add Go, then Java, then Lua. Start Go after rung 4 of the Python rebuild ladder. If the jobs you want mostly ask for Java, swap Go and Java.
3. **Learn top down, prove bottom up.** Read the system-level idea, then build or measure the smallest version of it.
4. **Definition of "learned".** You can explain it without notes, show it running, and say when not to use it.

### First week

- [ ] Create a public GitHub repo named `engineering-journal`
- [ ] Take a no-AI baseline: 10 SQL exercises, one small API, one 30-minute design of a URL shortener
- [ ] Install PostgreSQL, Redis and Go (Docker works well for the databases)
- [ ] Read the primer's [index of topics and interview approach](https://github.com/donnemartin/system-design-primer)
- [ ] Collect 15 job postings you would apply to and count the skills they ask for
- [ ] Write your first weekly review

## Daily and weekly routine

Every session ends with something written or committed.

| Time         | Block            | What you do                                                               | AI allowed                                            |
| ------------ | ---------------- | ------------------------------------------------------------------------- | ----------------------------------------------------- |
| 0:00 to 1:00 | Recall and drill | 10 minutes of recall and flashcards, then 50 of SQL or language exercises | No, until you have an answer                          |
| 1:00 to 1:20 | Break            | Step away from the screen                                                 |                                                       |
| 1:20 to 2:20 | Concept          | One or two checklist topics: read, then explain them in your own words    | To quiz you and find gaps                             |
| 2:20 to 2:40 | Break            | Step away from the screen                                                 |                                                       |
| 2:40 to 3:40 | Build and log    | 50 minutes on the thread project, then 10 on the journal and commit       | As reviewer and pair while building; none for the log |

Days one to six follow this table. On day seven, keep the same hours and breaks, but use the blocks for a design exercise, then a weekly review and article writing, then light project time.

### Rules for using AI

- Attempt first. Spend at least 15 minutes before asking.
- Ask for hints, counterexamples and review before asking for a solution.
- Predict the output of a query or function before you run it.
- Never merge code you cannot explain line by line.
- Once a week, build a small feature with an agent from a written spec. Review its diff for correctness, security, tests and needless complexity.

## Document the journey

One public Git repo is enough: it records what you learned and shows employers how you think.

```text
engineering-journal/
  README.md            current phase, progress, best work
  AGENTS.md            rules for AI agents in this repo
  .agents/index.md     purpose, state, conventions, roadmap
  log/2026-11-30.md    one short entry per day
  concepts/cap.md      one note per concept
  adr/0001-database.md one record per real decision
  designs/             system design write-ups
  drills/sql/          your queries
  projects/shortlink/  the thread project
```

### Daily log template

```markdown
# 2026-11-30

Learned:
Built (commit link):
Got wrong, and why:
Questions for tomorrow:
```

### Concept note template

```markdown
# Concept name

Problem it solves:
How it works (own words, one diagram):
Trade-offs:
When NOT to use it:
Proof (code, benchmark or failure test):
```

### Architecture decision record template

```markdown
# ADR 0001: Title

Status and date:
Context and constraints:
Options considered:
Decision:
Consequences, including what gets worse:
Revisit when:
```

Each week, score yourself on what you can explain cold, and carry weak topics into the next week. Publish one short article a month from your best notes.

## Twelve-month roadmap

Move on when you pass the gate, even if the calendar says otherwise. Start applying for jobs at the end of phase 1 rather than waiting for week 52. Your AI engineering practice runs through all four phases.

&#91;embedded content: year roadmap · 4 phases with gates\]

The checklist has more than 300 topics, and the year has 312 concept hours (six a week). Test yourself first and tick what you already know, especially in AI. Spend the time saved on harder topics and deeper builds.

## System design and architecture

Design from requirements and numbers first, then add only the infrastructure those numbers justify.

Every topic to cover, including AI engineering: Concept checklist

Resources: [System Design Primer](https://github.com/donnemartin/system-design-primer) (topics, practice questions, flashcards), [Designing Data-Intensive Applications, 2nd edition](https://martin.kleppmann.com/2026/03/24/designing-data-intensive-applications-2e.html) (the depth), and the [System Design](https://roadmap.sh/system-design) and [Software Architect](https://roadmap.sh/software-architect) roadmaps.

### Method for every design

1. Clarify use cases, constraints and assumptions.
2. Estimate traffic, storage, bandwidth and cost.
3. Define the API and data model.
4. Draw the high-level design and justify each box.
5. Detail the core components.
6. Find bottlenecks and failure modes, then state the trade-offs.

### CAP and PACELC

CAP says that during a network partition, a replicated system must give up either consistency (linearizability) or availability. It is not a free choice of two out of three, because partitions happen whether you choose them or not. PACELC adds the everyday case: without a partition, you still trade latency against consistency. Ask this per operation: a payment and a like counter can need different answers.

### What not to do

| Mistake                                    | Do instead                                                              |
| ------------------------------------------ | ----------------------------------------------------------------------- |
| Start with microservices                   | Start with a modular monolith; split when teams or scaling needs differ |
| Shard early                                | Fix queries and indexes, then cache, replicate and partition            |
| Add a cache without an invalidation plan   | Define staleness limits, TTLs and the fallback when it is down          |
| Write to a database and a queue separately | Use a transactional outbox                                              |
| Assume exactly-once delivery               | Make consumers idempotent                                               |
| Retry without limits                       | Use timeouts, backoff, jitter and a retry budget                        |
| Trust a distributed lock alone             | Add fencing tokens or a database constraint                             |
| Report average latency                     | Track p95 and p99                                                       |
| Keep untested backups                      | Restore on a schedule                                                   |

## SQL and NoSQL

Fluency comes from writing queries daily and predicting their results before running them.

### SQL ladder

| Level | Topics                                     | Pass when you can                                      |
| ----- | ------------------------------------------ | ------------------------------------------------------ |
| 1     | SELECT, WHERE, ORDER BY, LIMIT, NULL logic | Predict how NULL changes a filter                      |
| 2     | COUNT, SUM, GROUP BY, HAVING               | Explain COUNT(\*) vs COUNT(col) vs COUNT(DISTINCT col) |
| 3     | Inner and outer joins, subqueries, EXISTS  | Spot duplicated rows from a one-to-many join           |
| 4     | CTEs, window functions, recursion          | Get the top 3 per group                                |
| 5     | Schema design, constraints, normalization  | Model an order system and defend it                    |
| 6     | Indexes, EXPLAIN ANALYZE                   | Turn a slow query fast and explain why                 |
| 7     | Transactions, isolation, locks, MVCC       | Reproduce a lost update and fix it                     |

A query is evaluated logically in this order: FROM and JOIN, WHERE, GROUP BY, HAVING, SELECT (including window functions), DISTINCT, ORDER BY, LIMIT. The database may execute it differently.

```sql
SELECT customer_id,
       COUNT(*)          AS orders,         -- every row
       COUNT(shipped_at) AS shipped_orders  -- non-NULL values only
FROM orders
WHERE created_at >= DATE '2026-01-01'       -- filters rows
GROUP BY customer_id
HAVING COUNT(*) >= 3;                       -- filters groups
```

Practice: [SQLBolt](https://sqlbolt.com) for basics, then [PostgreSQL Exercises](https://pgexercises.com/). Then read [Use The Index, Luke](https://use-the-index-luke.com) and take [CMU Intro to Database Systems](https://15445.courses.cs.cmu.edu/) for internals. Roadmaps: [SQL](https://roadmap.sh/sql), [PostgreSQL](https://roadmap.sh/postgresql-dba).

### NoSQL order

Start from access patterns: list the reads and writes before choosing a store.

| Order | Type                  | Learn with                            | Build                                |
| ----- | --------------------- | ------------------------------------- | ------------------------------------ |
| 1     | Key-value             | [Redis](https://roadmap.sh/redis)     | Cache and rate limiter               |
| 2     | Document              | [MongoDB](https://roadmap.sh/mongodb) | Same feature, embedded vs referenced |
| 3     | Wide-column           | Cassandra or DynamoDB                 | Partition keys for a chat history    |
| 4     | Search, graph, vector | Pick as the project needs             | Compare against PostgreSQL first     |

## Programming languages

Aim for real depth in two languages, working ability in a third, and practical Lua.

| Language | Start with                                                                                     | Master                                            | Build                                   |
| -------- | ---------------------------------------------------------------------------------------------- | ------------------------------------------------- | --------------------------------------- |
| Python   | [Official tutorial](https://docs.python.org/3/tutorial/), [roadmap](https://roadmap.sh/python) | Data model, typing, asyncio, testing, profiling   | AI service with evals                   |
| Go       | [A Tour of Go](https://go.dev/tour/), [roadmap](https://roadmap.sh/golang)                     | Interfaces, errors, goroutines, channels, context | URL shortener and workers               |
| Java     | [dev.java](https://dev.java/learn/), [roadmap](https://roadmap.sh/java)                        | Collections, concurrency, JVM, then Spring Boot   | One service rewritten, then compared    |
| Lua      | [Programming in Lua](https://www.lua.org/pil/), [manual](https://www.lua.org/manual/)          | Tables, metatables, coroutines, embedding         | Atomic Redis rate limiter, Nginx script |

Hosts such as Redis embed older Lua versions than the latest manual, so check the host's version.

In every language, practice the same set: data structures, error handling, concurrency, HTTP, database access, tests and debugging. [Exercism](https://exercism.org) gives small exercises for drills. Add data structures and algorithms twice a week, since many interviews still test them.

### Rebuild Python from a blank file

You can already read code, so train recall and design: write it yourself before you see any version of it. Use the drill and build hours, with AI autocomplete turned off.

1. Write the inputs, outputs, edge cases and steps in plain language.
2. Code from an empty file, using only the official docs.
3. Run it, then debug from the traceback and a debugger.
4. After 15 minutes stuck, ask AI for one hint, not code.
5. When it works, ask for a review. The next day, rewrite it from memory.

| Rung | Build by hand                                            | Move up when you can                     |
| ---- | -------------------------------------------------------- | ---------------------------------------- |
| 1    | Loops, functions, lists, dicts, sets: 20 small exercises | Solve a new one without searching syntax |
| 2    | Word counter and log parser with files and errors        | Handle bad input and test it             |
| 3    | Stack, queue, hash map, LRU cache                        | Explain each operation's cost            |
| 4    | Command-line task tracker with SQLite and tests          | Split it into clear modules              |
| 5    | URL shortener on the standard library's HTTP server      | Trace a request from socket to database  |
| 6    | The same service in a framework, on PostgreSQL           | Say what the framework does for you      |

Take rungs in order and skip ahead only by passing the test cold. Rung 6 is your thread project for phase 1.

## AI engineering and getting hired

Since AI is your strongest area, turn it into proof: ship one AI feature with measured quality, cost and latency.

- Write evals before tuning prompts. Start from [Demystifying evals for AI agents](https://anthropic.com/engineering/demystifying-evals-for-ai-agents) and the [evals FAQ](https://hamel.dev/blog/posts/evals-faq/).
- Prefer the simplest design, as [Building effective agents](https://anthropic.com/engineering/building-effective-agents) advises. Its tooling details date from 2024.
- Track gaps with the [AI Engineer roadmap](https://roadmap.sh/ai-engineer).

### What to show employers

Google was reported in May 2026 to be [piloting an AI-assisted code comprehension round](https://customcareer.miami.edu/blog/2026/05/14/googles-ai-assisted-coding-interview-2026-guide/) for junior and mid-level roles on some US teams. Candidates read, debug and improve existing code, and owning the result matters. Formats differ by company, so ask each recruiter what is allowed.

- [ ] A deployed thread project with tests, monitoring and a clear README
- [ ] Three decision records you can defend aloud
- [ ] One merged open-source contribution
- [ ] Weekly practice reading unfamiliar code and finding a bug
- [ ] Two mock interviews a month from phase 2, one with AI and one without
