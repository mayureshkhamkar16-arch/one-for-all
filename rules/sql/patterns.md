# SQL: patterns
Load with rules/sql.md when the task touches patterns.

## Do
- Use `bigint GENERATED ALWAYS AS IDENTITY` primary keys and enforce natural keys with `UNIQUE`.
- Store times as `timestamptz`; default `created_at` to `now()`.
- Make columns `NOT NULL` unless null has a meaning; add `CHECK` constraints for ranges and states.
- Declare foreign keys with explicit `ON DELETE` behaviour.
- Store money as `numeric(12,2)` or integer minor units, never `float`.
- Upsert with `INSERT ... ON CONFLICT (key) DO UPDATE SET col = EXCLUDED.col`.
- Paginate with keysets: `WHERE (created_at, id) < ($1, $2) ORDER BY created_at DESC, id DESC LIMIT 50`.
- Use half-open ranges for time: `ts >= $1 AND ts < $2`.
- Use `NOT EXISTS` for anti-joins.
- Use CTEs for readability and window functions for running totals and ranking.
- Support soft delete uniqueness with a partial index `WHERE deleted_at IS NULL`.
- Return written rows with `RETURNING` instead of a second query.
- Change schemas expand then contract across separate releases.

## Avoid
- Entity-attribute-value tables. Use columns or `jsonb` with constraints.
- Comma joins. Write explicit `JOIN ... ON`.
- `NOT IN (subquery)`: one null returns no rows. Use `NOT EXISTS`.
- `BETWEEN` on timestamps. Use half-open ranges.
- `SELECT *` in application queries.

## Check
- `sqlfluff lint --dialect postgres`
- `squawk migrations/*.sql`
- `EXPLAIN` on every new query in review.
