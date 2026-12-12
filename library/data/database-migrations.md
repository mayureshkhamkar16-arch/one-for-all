---
name: database-migrations
description: Plans, writes, reviews and ships versioned database migrations with rollback plans, CI checks and safe ordering against application deploys.
category: data
triggers: [migration, schema migration, alter table, rollback, flyway, alembic, migrate deploy, db change]
agents: [migration-safety, backend-data-master, ci-pipeline]
---
# Versioned database migrations

Every schema change ships as a reviewed, versioned, repeatable migration that runs the same way in CI, staging and production.

## When to use
- Any change to tables, columns, indexes, constraints, enums or seed reference data.
- Setting up a migration tool for a new project.
- Reviewing a pull request that touches the schema.
- A migration failed halfway in an environment.

## Steps
1. Pick one tool per database and use it everywhere: your ORM migrator (Prisma, Django, Rails, Alembic, EF Core) or a SQL-first tool (Flyway, Liquibase, golang-migrate, sqitch). Migrations live in the repo next to the code.
2. One logical change per migration, named by intent with a sortable prefix, for example `20261201_add_orders_status_index`.
3. Write forward migrations that are safe to run on a live system (see the zero downtime skill for expand and contract). Decide the rollback per change: a down migration, or a documented forward fix when down would lose data.
4. Separate schema from data backfills. Large backfills run as batched jobs (for example 1k to 10k rows per batch with a pause), not inside the migration transaction.
5. In Postgres, set guards at the top of risky migrations: `set lock_timeout = '3s'; set statement_timeout = '15min';` so a blocked `alter` fails fast instead of queueing every query behind it.
6. CI pipeline:
   - Create an empty database, apply all migrations from zero, run tests.
   - Apply migrations to a snapshot or schema copy of production when available.
   - Diff the resulting schema against the ORM model and fail on drift.
7. Review checklist for each migration: lock level, table size, index built concurrently or online, default values on large tables, foreign keys validated separately, irreversible drops called out.
8. Deploy ordering: migrations that add things run before the app deploy; migrations that remove things run after the code that used them is gone everywhere.
9. Run migrations from one place (a release job), never from every app instance at boot when you have many replicas, or use the tool's lock.
10. Back up or snapshot before destructive migrations and record the restore command in the release notes.

## Checks (done when)
- From-zero apply and test pass in CI on every pull request.
- Each migration has a rollback note or down script, and destructive ones are flagged in review.
- Production migration history table matches the repo (no manual changes).
- Long backfills run outside the migration and report progress.
- Lock and statement timeouts are set on migrations touching large tables.

## Pitfalls
- Editing a migration that already ran somewhere; always add a new one.
- Mixing a column drop with the code change that stops using it in one deploy breaks old instances during rollout.
- Hand-fixing production with ad hoc SQL creates drift that the next migration trips over.
- Long transactions holding `ACCESS EXCLUSIVE` locks queue all reads behind them; use timeouts and online variants.
- Seeding environment-specific data through migrations; keep seeds separate from schema.
