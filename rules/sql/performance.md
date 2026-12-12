# SQL: performance
Load with rules/sql.md when the task touches performance.

## Do
- Read plans with `EXPLAIN (ANALYZE, BUFFERS)` on production-sized data.
- Find the costliest statements in `pg_stat_statements` ordered by `total_exec_time`.
- Order composite index columns as equality filters first, then range, then sort.
- Add covering indexes with `INCLUDE (...)` for hot read paths.
- Use partial indexes for selective predicates (`WHERE status = 'pending'`).
- Build indexes on live tables with `CREATE INDEX CONCURRENTLY`.
- Index expressions you filter on (`CREATE INDEX ON users (lower(email))`).
- Load bulk data with `COPY` and run `ANALYZE` afterwards.
- Pool connections with PgBouncer in transaction mode for many short requests.
- Partition large time-series tables by range.
- Log slow plans with `auto_explain.log_min_duration`.
- Drop indexes with `idx_scan = 0` after a full business cycle.

## Avoid
- `LIKE '%term'` on large tables. Use a `pg_trgm` GIN index or full-text search.
- Implicit casts or functions on indexed columns that disable the index.
- Exact `count(*)` on huge tables for UI badges. Use `reltuples` estimates.
- Long open transactions that block vacuum.
- `ORDER BY random()` and deep `OFFSET` pagination.

## Check
- `EXPLAIN (ANALYZE, BUFFERS) <query>;`
- `SELECT query, calls, mean_exec_time FROM pg_stat_statements ORDER BY total_exec_time DESC LIMIT 10;`
- `SELECT relname, indexrelname, idx_scan FROM pg_stat_user_indexes WHERE idx_scan = 0;`
