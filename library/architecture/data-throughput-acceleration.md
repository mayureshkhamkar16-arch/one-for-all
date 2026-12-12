---
name: data-throughput-acceleration
description: Raises throughput of data imports, ETL and batch jobs with profiling, batching, bulk loads, parallelism and backpressure; use when data jobs are too slow.
category: architecture
triggers: [slow import, etl performance, batch job slow, bulk insert, throughput, data pipeline speed, parallel processing, backpressure]
agents: [speed-engineer, backend-data-master, benchmark-suite]
---
# Accelerate data throughput

A data job that moves the same records in a fraction of the time, with measured before and after numbers and no loss of correctness.

## When to use
- Imports, exports, ETL or nightly batch jobs miss their window.
- A job processes records one at a time with a query per row.
- Database or API limits are hit unevenly while workers sit idle.
- Backfills for a migration would take days.

## Steps
1. Measure first: records per second, total time, and time split by stage (read, transform, write). Use a profiler or simple timers per stage on a representative sample (for example 100k rows).
2. Kill per-row round trips: replace N single queries with set-based SQL or batched calls (`WHERE id IN (...)`, multi-row `INSERT`, bulk API endpoints). Typical batch sizes are 500 to 5000 rows; tune by measuring.
3. Use the database bulk path for loads: `COPY` in PostgreSQL, `LOAD DATA` in MySQL, bulk insert APIs in other engines. Load into a staging table, then merge with one `INSERT ... ON CONFLICT` or `MERGE` statement.
4. For big loads into an empty or staging table, create secondary indexes and constraints after the load, then `ANALYZE`.
5. Stream instead of loading everything in memory: read in chunks or with server-side cursors; keep memory flat as input grows.
6. Parallelise by partition key (date range, id range, tenant) with a fixed worker pool. Size it from the bottleneck: database connections, API rate limit, CPU cores.
7. Add backpressure: bounded queues between stages so a fast reader cannot flood a slow writer; workers block when the queue is full.
8. Respect downstream limits: a token bucket for API calls and a connection pool cap for the database.
9. Make the job restartable: process in idempotent chunks, record a checkpoint (last id or partition) after each committed chunk.
10. Choose efficient formats for intermediate data: columnar files (Parquet) for analytics, compressed newline-delimited JSON or CSV for simple interchange.
11. Re-measure after each change and keep a table of change, throughput, and resource use.

## Checks (done when)
- Before and after throughput numbers exist for the same input sample.
- No per-row database or API round trip remains in the hot path.
- Memory use stays flat when input size doubles.
- Killing the job mid-run and restarting completes with no duplicates or gaps (row counts and checksums match).
- Downstream error rates (429, lock timeouts) did not increase.

## Pitfalls
- Adding parallelism before batching: you multiply round trips and lock contention.
- One giant transaction for millions of rows: long locks and huge rollback. Commit per chunk.
- Unbounded worker counts that exhaust database connections: size pools from the bottleneck.
- Disabling constraints for speed and never re-enabling or validating them: re-enable and check.
- Optimising the wrong stage: profile, then fix the slowest stage first.
