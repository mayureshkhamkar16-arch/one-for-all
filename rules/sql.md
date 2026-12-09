# Rules: SQL (Postgres + MySQL/MariaDB)

Load when the task touches SQL. Apply on top of the field skill, never instead of it.

- Parameterised queries only; never concatenate user input. Least-privilege DB users per app.
- Every foreign key indexed; index the columns you filter/join/sort on; verify with `EXPLAIN (ANALYZE)`.
- Avoid `SELECT *` in app code; name columns. Beware N+1 from the ORM; batch or join.
- Money as integer minor units or `NUMERIC`, never float. Timestamps as `timestamptz` (PG) / UTC `DATETIME`.
- Wrap multi-statement writes in a transaction; pick the right isolation; handle deadlock retry.
- Migrations forward-only, reversible, tested on a copy; add columns nullable or with default, backfill, then enforce.
- Soft-delete vs hard-delete decided deliberately; unique constraints and `NOT NULL` where the domain demands.
