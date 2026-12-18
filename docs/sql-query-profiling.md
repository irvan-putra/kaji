# The slow query: a 2020 profiling guide, checked against the docs

Markdown copy of <https://vanipy.com/kaji/sql-query-profiling/> . Built with AI assistance (Instinct and others). Not everything has been reviewed by Irvan.

Kaji / Research · 18 Dec 2026

A guide to profiling SQL queries that has been passed around since February 2020: find the slow query, run `EXPLAIN ANALYZE`, read the plan, add the index you were missing. The method still works. Several of the explanations in it do not, and one piece of advice is riskier than it reads. This note walks the article's steps against the PostgreSQL and MySQL documentation as it stands today, keeps what holds, and names what has changed since 2020. **Checked 18 Dec 2026.**

**Proven vs not.** Read for this note on 18 December 2026: the article itself, then the current PostgreSQL documentation (version 19, released 19 November 2026) for `EXPLAIN`, reading plans, multicolumn indexes, index-only scans and `CREATE INDEX`, the `pg_stat_statements` and `auto_explain` modules and the logging settings, plus the PostgreSQL 18 release notes, and the MySQL 8.4 manual for `EXPLAIN` and the slow query log. Every rule quoted below comes from one of those pages. Nothing was run: no database was started, no query was profiled, and the article's own timings were not reproduced. Its numbers are reported as its numbers. Where a claim rests on documentation alone, it says so.

## The article, in four steps

"Introduction to Profiling and Optimizing SQL Queries for Software Engineers" is by AdrianLC, published in Scope's Medium publication on 3 February 2020, and written from a PostgreSQL and Python shop. It is a walkthrough of one real slow query, and the shape of it is worth keeping:

1. Find a candidate. Slow query log, application middleware or ORM logging, APM or distributed tracing. The article's point that client-side timings include network and payload time, and server-side ones do not, is the useful distinction here.
2. Profile it. `EXPLAIN` to see the plan, `EXPLAIN ANALYZE` to see what actually happened.
3. Change one thing and re-profile. In its example, the table had a compound index on `(agent_id, fqn)` and no index on `agent_id` alone; adding the single-column index took the query from "over 10 seconds" to "just over a second", as the article reports it.
4. Keep the change in a migration, reviewed like code, and accept that indexes cost write speed.

None of that is wrong, and the article's framing of why it matters is still the right framing: most teams no longer have a database administrator, so the person who wrote the query owns its plan.

## Where it holds up

Four things in the article are confirmed by the documentation, and they are the parts worth carrying forward unchanged.

**Plain `EXPLAIN` does not run the query, and `EXPLAIN ANALYZE` does.** The manual is explicit: "The `ANALYZE` option causes the statement to be actually executed, not only planned." The article's warning that profiling an `UPDATE` or `DELETE` this way can modify or delete data is correct, and the manual gives the same warning with the same remedy:

```sql
BEGIN;
EXPLAIN ANALYZE ...;
ROLLBACK;
```

**The transaction trick for testing an index is real.** A plain `CREATE INDEX` can run inside a transaction block, so you can build it, re-measure, and roll back. That is a documented property of `CREATE INDEX`, and it is a genuinely good way to try a schema change against real data.

**Indexes trade write speed for read speed.** The article's "lowest number of indexes you can afford" is the right instinct, and the reason it gives is the right reason.

**Read the plan as a tree of steps.** The manual describes the output as "a tree of plan nodes", with scan nodes at the bottom and joins, sorts and aggregates above them. Reading from the innermost node upward is the habit the article recommends, and it matches how the tree is drawn.

## Where it slips: four explanations the docs don't support

The advice is fine; the reasoning under it is where the article goes wrong, and the reasoning is what people repeat.

### 1. A sequential scan is not "usually bad"

The article: "Seq Scan is a full search on the table with the given conditions. These are usually bad because they will become slower as the data in your tables grow." The manual treats a sequential scan as one of three ordinary ways to read a table, alongside index scans and bitmap index scans, and it lists cases where a sequential scan is the correct choice. From its caveats: "on a table that only occupies one disk page, you'll nearly always get a sequential scan plan whether indexes are available or not. The planner realizes that it's going to take one disk page read to process the table in any case, so there's no value in expending additional page reads to look at an index." The same applies to any query that needs a large share of the table: walking an index to fetch most of the rows is more work than reading the table once.

The practical version: a sequential scan in a plan is a question, not a verdict. The question is how many rows the node returned and how many it threw away, which the plan reports as `rows=` and `Rows Removed by Filter`.

### 2. "Index Scan is usually better" skips the third scan type

The article presents two options, sequential and index. The manual names three table access methods and gives the bitmap scan as the answer to the index scan's main weakness, which is that matching index entries usually point at rows scattered across the heap: "Fetching rows separately is much more expensive than reading them sequentially, but because not all the pages of the table have to be visited, this is still cheaper than a sequential scan. (The reason for using two plan levels is that the upper plan node sorts the row locations identified by the index into physical order before reading them, to minimize the cost of separate fetches.)" A `Bitmap Heap Scan` over a `Bitmap Index Scan` is the plan you see when the row count is too big for a plain index scan and too small for a full table read.

### 3. Index-only scans and heap fetches, which the article explains wrong

This is the load-bearing mistake, because the article's whole diagnosis rests on it. It says: "On the Index Only Scan operation, PostgreSQL scans through the index but it stills needs access to the table storage. This area in storage where the table is stored is called the heap, so the number of heap fetches is the number of read operations from the table." That is not what an index-only scan is. The manual: an index-only scan "can answer queries from an index alone without any heap access", subject to two conditions (the index type supports it, and the query references only columns stored in the index), and then a third condition that explains the heap fetches:

> An index-only scan, after finding a candidate index entry, checks the visibility map bit for the corresponding heap page. If it's set, the row is known visible and so the data can be returned with no further work. If it's not set, the heap entry must be visited to find out whether it's visible, so no performance advantage is gained over a standard index scan.

So `Heap Fetches: 83967` in a plan does not mean index-only scans are secretly touching the table anyway, and it is not caused by a column being a wide `varchar`. It means most of the pages the scan looked at were not marked all-visible, which is a fact about recent writes and about whether `VACUUM` has caught up. The manual states the consequence plainly: an index-only scan "will be a win only if a significant fraction of the table's heap pages have their all-visible map bits set". A plan with `Heap Fetches: 0` is what a working index-only scan looks like.

### 4. The index wasn't missing; it was the wrong shape

The article's diagnosis is that the table had "a compound index on 2 columns, agent_id and fqn" and "we do not have a single column index on agent_id!", and it treats that as the bug. The manual's rule for multicolumn B-tree indexes is the opposite: "A multicolumn B-tree index can be used with query conditions that involve any subset of the index's columns, but the index is most efficient when there are constraints on the leading (leftmost) columns." With `agent_id` as the leading column, a query filtered on `agent_id` alone could already use that index. The article's own plan shows it doing exactly that: it names the compound index in the node it is complaining about.

What a narrower index buys is not permission to use the index. It is less index to read: shorter entries, more of them per page, and a better chance the scan can be satisfied from the index without touching the heap at all. That is a real and often large win, and it is consistent with the article's reported result. It is just not the mechanism the article describes, and the mechanism matters when you apply it somewhere else. If your table already has an index on `(a, b)`, a query on `a` is not unindexed; the question is whether the index is wider than the query needs.

There is also a newer answer in the other direction. PostgreSQL 18 added the skip scan: "This allows multi-column btree indexes to be used in more cases such as when there are no restrictions on the first or early indexed columns (or there are non-equality ones), and there are useful restrictions on later indexed columns." On version 18 and later, a compound index can be reached through its later columns when the leading column has few distinct values, which the multicolumn section of the manual now describes in detail. None of this existed when the article was written.

## The advice that is riskier than it reads

The article suggests testing the new index inside a transaction on the production database, because "we cannot test this kind of change on a development machine, since we need data resembling the actual size of the production database", and rolling back afterwards. The reasoning is sound, the mechanism works, and the manual's own text on `CREATE INDEX` contains the sentence that makes it a hazard:

> Normally PostgreSQL locks the table to be indexed against writes and performs the entire index build with a single scan of the table. Other transactions can still read the table, but if they try to insert, update, or delete rows in the table they will block until the index build is finished. This could have a severe effect if the system is a live production database.

So the rollback undoes the index. It does not undo the minutes during which every write to that table queued behind the build. On the article's own example table, the build is exactly the thing that took long enough to matter. The safe version of the same experiment is `CREATE INDEX CONCURRENTLY`, which "will build the index without taking any locks that prevent concurrent inserts, updates, or deletes on the table". And that one cannot be used for this trick: "a regular `CREATE INDEX` command can be performed within a transaction block, but `CREATE INDEX CONCURRENTLY` cannot."

The two properties are mutually exclusive on purpose. Testing inside a transaction is cheap and locks out writers; building concurrently is safe for writers and leaves the index behind. The manual's own recommendation for production is the second, with the caveat that a failed concurrent build leaves an invalid index that still costs update overhead until it is dropped. A restored copy of the database, or a replica you can afford to slow down, gets you both: real data, no write lock on the table people are using.

## What a 2020 article could not know

The article's method of finding slow queries is "grep the slow query log, or read your APM traces". Both still work. The standard first move today is a module that aggregates every statement the server runs.

**`pg_stat_statements`** "provides a means for tracking planning and execution statistics of all SQL statements executed by a server", normalized so that the same query with different parameters is one row, with `calls`, `total_exec_time`, `mean_exec_time` and rows. It needs to be added to `shared_preload_libraries` and a restart, which is why it is usually already on in managed PostgreSQL. The manual's own example orders by `total_exec_time DESC`, and that is the ranking that finds the query worth fixing: a 30 ms query called a million times an hour costs more than the 10-second one somebody complained about.

**`auto_explain`** logs plans for slow statements automatically, "without having to run EXPLAIN by hand", which is how you catch the plan for a query you cannot reproduce. Its own manual page carries a warning worth repeating: with `auto_explain.log_analyze` on, "per-plan-node timing occurs for all statements executed, whether or not they run long enough to actually get logged. This can have an extremely negative impact on performance."

**`log_min_duration_statement`** is the server-side slow query log the article describes, and its default is off: "`-1` (the default) disables logging statement durations". The article's note that this needs elevated privileges still holds: "Only superusers and users with the appropriate `SET` privilege can change this setting."

**`EXPLAIN` itself has grown.** In the current manual, `BUFFERS` "is included by default when `ANALYZE` is used", so a modern `EXPLAIN ANALYZE` reports blocks hit and read without being asked; `WAL`, `MEMORY`, `IO` and `SERIALIZE` are available as options, and `GENERIC_PLAN` shows the plan a parameterized query gets without the parameter values. Plans carry `Planning Time` and `Execution Time` lines, and an `Index Searches` line on index nodes. The article's screenshots, from 2020, have none of this.

**The engine has moved twice since.** PostgreSQL 18 added the skip scan above and an asynchronous I/O subsystem that "can improve performance of sequential scans, bitmap heap scans, vacuums, and other operations", configurable through `io_method`. PostgreSQL 19, released 19 November 2026, added a `REPACK` command that "reclaims disk space and reorganizes table contents, which can improve query performance", with `REPACK (CONCURRENTLY)` doing it without blocking reads and writes, plus the `pg_plan_advice` extension for steering the planner. A plan you tuned against version 12 in 2020 is worth re-reading against the version you actually run, because the planner's choices are not stable across releases; the manual says so in as many words.

## A method for today

1. **Rank by total time.** Query `pg_stat_statements` ordered by `total_exec_time`. That finds the query that costs the server the most, which is usually not the slowest single call.
2. **Reproduce it with real parameters.** A normalized query hides which values it ran with; take one from the log or from the application, because a plan for an unrepresentative parameter is how people end up "fixing" a query that was never slow.
3. **Read the plan for rows, not for time.** Compare `rows=` with `actual rows=`; where the estimate is far off, the statistics are the problem, and `ANALYZE` on that table is the fix before any index. Read `Rows Removed by Filter`, and multiply per-node times by `loops`, which is where the manual warns that the numbers shown are averages per execution.
4. **Check the index, then its shape.** Look at `Heap Fetches` on an index-only scan and at the index definition in `\d+`. If a compound index already has your column at the front, the question is whether a narrower one is cheaper, not whether one exists.
5. **Change one thing.** Re-measure the same statement the same way, and keep both plans. The article's own lesson, that the interesting finding was why the wrong index existed and whether it was still needed, is the part most people skip.
6. **Ship it safely.** A migration, reviewed like code, with `CREATE INDEX CONCURRENTLY` in production and the invalid index cleaned up if it fails.

## MySQL, briefly

The article says its concepts should carry to MySQL while all its examples are PostgreSQL, and that holds, with two differences worth knowing. `EXPLAIN ANALYZE` exists and does run the statement: it "runs a statement and produces EXPLAIN output along with timing and additional, iterator-based, information about how the optimizer's expectations matched the actual execution", and in MySQL 8.4 the tree format "is always used for EXPLAIN ANALYZE". The slow query log is off until someone turns it on ("By default, the slow query log is disabled"), its threshold is `long_query_time` with "minimum and default values of 0 and 10, respectively", and the manual ships `mysqldumpslow` to summarize the file. Nothing about PostgreSQL's visibility map, index-only scans or `CREATE INDEX CONCURRENTLY` transfers to it; MySQL has its own online-DDL story, which is a separate note.

## What this note did not establish

- The article's timings. "Over 10 seconds" to "just over a second" and the 83967 heap fetches come from its own gists and screenshots. They were not reproduced, and the underlying tables were never available to check them against.
- Why the single-column index was faster in that case. The article's explanation does not survive the documentation, and without the table there is no way to say which of the documented mechanisms, if any, was responsible. That the change was fast is the article's report; the reason it was fast is unverified.
- Whether the article's advice was wrong for its engine at the time. Some of the precision above comes from documentation written for versions released after 2020. The skip scan is explicitly newer; `BUFFERS` being on by default with `ANALYZE` is current behaviour and its introduction date was not checked here.
- Anything measured. No database was started for this note, so every statement about performance is the manual's, not a measurement of mine.

## Sources

- AdrianLC, Scope, [Introduction to Profiling and Optimizing SQL Queries for Software Engineers](https://medium.com/scopedev/introduction-to-profiling-and-optimizing-sql-queries-for-software-engineers-3cf376ecc712), 3 February 2020, read 18 December 2026 as the article this note checks, not as an authority.

- PostgreSQL 19, [Using EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html) and [EXPLAIN](https://www.postgresql.org/docs/current/sql-explain.html).

- PostgreSQL 19, [Multicolumn Indexes](https://www.postgresql.org/docs/current/indexes-multicolumn.html) and [Index-Only Scans and Covering Indexes](https://www.postgresql.org/docs/current/indexes-index-only-scans.html).

- PostgreSQL 19, [CREATE INDEX](https://www.postgresql.org/docs/current/sql-createindex.html), including Building Indexes Concurrently.

- PostgreSQL 19, [pg_stat_statements](https://www.postgresql.org/docs/current/pgstatstatements.html), [auto_explain](https://www.postgresql.org/docs/current/auto-explain.html), and [Error Reporting and Logging](https://www.postgresql.org/docs/current/runtime-config-logging.html) for `log_min_duration_statement`.

- PostgreSQL, [18.0 release notes](https://www.postgresql.org/docs/release/18.0/) for the skip scan and asynchronous I/O, and [19.0 release notes](https://www.postgresql.org/docs/release/19.0/), release date 19 November 2026, for `REPACK` and `pg_plan_advice`.

- MySQL 8.4 Reference Manual, [EXPLAIN Statement](https://dev.mysql.com/doc/refman/8.4/en/explain.html) and [The Slow Query Log](https://dev.mysql.com/doc/refman/8.4/en/slow-query-log.html).
