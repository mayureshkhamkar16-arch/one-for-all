# SQL: testing
Load with rules/sql.md when the task touches testing.

## Do
- Run every migration from an empty database in CI, then run the down or rollback path where one exists.
- Test against the same engine and major version as production, started with Testcontainers or Docker.
- Wrap each test in a transaction and roll it back at the end.
- Test schema and constraints with pgTAP: `SELECT plan(3); SELECT has_table('users'); SELECT col_not_null('users', 'email'); SELECT * FROM finish();`.
- Insert rows that must be rejected and assert the error with `throws_ok`.
- Run data migrations twice to prove they are idempotent.
- Load realistic volumes with `generate_series` before judging a query plan.
- Test time logic under different settings: `SET TIME ZONE 'UTC'` and a non-UTC zone.
- Keep fixtures minimal and created per test.
- Lint migrations for locking hazards before merge.

## Avoid
- SQLite in tests for a Postgres or MySQL production database.
- One shared, long-lived test database mutated by every suite.
- Asserting row order without `ORDER BY`.
- Tests that depend on sequence or identity values.
- Skipping migration tests because the ORM "handles it".

## Check
- `pg_prove -d testdb tests/*.sql`
- `squawk migrations/*.sql`
- `sqlfluff lint migrations --dialect postgres`
