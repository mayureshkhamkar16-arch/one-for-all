# SQL rules

Extends `rules/common.md`.

## Style

- Keywords uppercase (`SELECT`, `FROM`, `JOIN`). Identifiers lowercase with underscores.
- One clause per line beyond the simplest statements.
- `AS` on every alias.
- Explicit column lists on every `SELECT`; no `SELECT *` in application code.

## Design

- Primary key on every table.
- Foreign keys enforced with `ON DELETE` behaviour named.
- Index every column used in `WHERE`, `JOIN`, `ORDER BY`, or `GROUP BY` that runs more than once per hour.
- Composite indexes ordered by selectivity.
- No `NULL` on a column without a reason; declare `NOT NULL` wherever possible.
- `created_at` and `updated_at` on every mutable table.
- UTC for every timestamp. `timestamptz` in Postgres, `DATETIME` with explicit UTC convention in MySQL.

## Migrations

- Forward-only. Reverses in a separate migration.
- Column drops in two releases: deprecate reads, remove in a later release.
- Online schema changes for large tables (pt-osc, gh-ost, or Postgres `ALTER TABLE ... CONCURRENTLY`).
- Backfills in batches; never a single huge `UPDATE`.

## Queries

- `EXPLAIN (ANALYZE, BUFFERS)` on anything that touches a user-sized table.
- `LIMIT` on every pagination query; compound key cursors over offsets at scale.
- `EXISTS` beats `IN (SELECT ...)` on large subqueries.
- `UNION ALL` when duplicates do not matter; plain `UNION` deduplicates and costs more.
- Window functions over self-joins where the shape allows.
- Avoid functions on indexed columns in `WHERE`.

## Transactions

- Isolation level declared; `READ COMMITTED` default, `REPEATABLE READ` when needed.
- Short transactions; move heavy work outside the lock.
- No DDL inside long transactions in Postgres (locks).

## Performance pitfalls

- N+1 patterns in the app layer; fix in SQL or the ORM.
- `OFFSET` pagination past the first 10k rows.
- `LIKE '%x%'` on an unindexed column; use full-text search or a trigram index.
- Implicit type casts hiding index usage (compare a `varchar` column to an `int`).

## Safety

- Never `DROP TABLE` or `TRUNCATE` without a snapshot and a comms window.
- Never `DELETE` without a `WHERE` in production (enforced by hook or gate).
- Soft-delete for user-facing records; hard-delete only after a retention window.
