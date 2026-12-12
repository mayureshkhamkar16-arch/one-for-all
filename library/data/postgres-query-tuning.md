---
name: postgres-query-tuning
description: Diagnoses and fixes slow PostgreSQL queries using EXPLAIN ANALYZE, pg_stat_statements, indexes and planner statistics.
category: data
triggers: [slow query, explain analyze, pg_stat_statements, query plan, seq scan, postgres performance, missing index, vacuum]
agents: [backend-data-master, speed-engineer, benchmark-suite]
---
# Tune slow PostgreSQL queries

Find the queries that cost the most total time, understand their plans and fix them with the smallest safe change, measured before and after.

## When to use
- p95 latency of an endpoint is dominated by database time.
- CPU or IO on the database is high and you do not know which queries cause it.
- A query got slower after data growth or a deploy.
- Planner chooses a sequential scan or nested loop you did not expect.

## Steps
1. Enable statistics: add `pg_stat_statements` to `shared_preload_libraries`, restart, then `create extension pg_stat_statements;`. Managed services usually expose it as a parameter.
2. Rank by total cost, not by single slow calls:
   ```sql
   select queryid, calls, round(total_exec_time) as total_ms,
          round(mean_exec_time, 1) as mean_ms, rows, query
   from pg_stat_statements
   order by total_exec_time desc limit 20;
   ```
3. Reproduce one query with real parameters and run `explain (analyze, buffers, verbose) <query>;` on a copy of production-sized data, not an empty dev database.
4. Read the plan bottom up. Look for: estimated rows far from actual rows (bad statistics), `Seq Scan` with a selective filter (missing index), `Rows Removed by Filter` in the millions, `Sort Method: external merge` (work_mem too small), and high `shared read` buffers (cold or oversized reads).
5. Fix in this order:
   - Rewrite: remove `select *`, push filters before joins, replace `offset` paging with keyset (`where id > $last order by id limit 50`), turn correlated subqueries into joins or `exists`.
   - Index: composite on equality columns then range or sort column; covering with `include (...)` for index-only scans; partial for hot subsets. Build with `create index concurrently`.
   - Statistics: `analyze table`; raise `alter table t alter column c set statistics 1000` for skewed columns; use `create statistics` for correlated columns.
   - Memory: raise `work_mem` per role or per session for reporting queries, not globally.
6. Avoid functions on indexed columns in `where` (`lower(email) = $1` needs an expression index on `lower(email)`).
7. Check bloat and vacuum: `select relname, n_dead_tup, last_autovacuum from pg_stat_user_tables order by n_dead_tup desc;` and tune autovacuum per hot table.
8. Re-measure with the same parameters and compare `total_exec_time` after a day with `pg_stat_statements_reset()` taken at deploy time.

## Checks (done when)
- The top query by total time has a plan with estimates within 10x of actual rows.
- New indexes were created with `concurrently` and show non-zero `idx_scan`.
- Before and after timings are recorded with the same data and parameters.
- No new index duplicates an existing prefix index.
- Endpoint p95 improved in production metrics, not only in a single `explain`.

## Pitfalls
- Tuning against a tiny dev dataset gives plans that never happen in production.
- `explain analyze` actually runs the query; wrap writes in `begin; ... rollback;`.
- Adding an index per slow query bloats writes; prefer one composite index that serves several queries.
- Generic plans for prepared statements can differ from custom plans; test with `plan_cache_mode` if a query is fast in psql but slow from the app.
- Raising global `work_mem` multiplies by connections and sort nodes and can exhaust memory.
