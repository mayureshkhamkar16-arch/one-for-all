---
name: django-release-verification
description: Verify a Django release before and after deploy with checks, migration safety, static files, smoke tests and rollback steps; use for every Django ship.
category: backend
triggers: [django deploy, release check, django migrations, collectstatic, smoke test, rollback django, django release]
agents: [migration-safety, devops-master, runbook-generator]
---
# Django release verification

A repeatable gate that proves a Django build is safe to ship, deploys migrations without downtime and confirms health after release.

## When to use
- Before tagging or deploying any Django release.
- When a release includes migrations, settings changes or dependency upgrades.
- After an incident caused by a bad deploy.

## Steps
1. Pre-merge CI gates: `python manage.py check --deploy`, `python manage.py makemigrations --check --dry-run`, full test suite, `pip-audit`, lint.
2. Review every new migration with `python manage.py sqlmigrate <app> <number>`. Flag table rewrites, new `NOT NULL` columns without defaults, index builds on large tables and column drops.
3. Use expand then contract for schema changes: add nullable column, deploy code that writes both, backfill in batches, then add constraints and remove old code in a later release.
4. On PostgreSQL, build big indexes with `AddIndexConcurrently` from `django.contrib.postgres.operations` in a migration marked `atomic = False`.
5. Build the artifact once: `python manage.py collectstatic --noinput` during image build, with `STORAGES` configured for hashed static files.
6. Deploy order: run `python manage.py migrate --noinput` as a one-off job before rolling app pods, then roll web, then workers.
7. Smoke test after deploy: hit `/healthz`, log in as a test user, run one read and one write on a non-production tenant, and confirm a background task completes.
8. Watch error rate, p95 latency and queue depth for 15 to 30 minutes against the previous baseline.
9. Rollback plan: redeploy the previous image. Because migrations were additive, old code still works; only reverse migrations when you have tested `migrate <app> <previous>`.
10. Record the release: version, migrations applied, settings changes and who approved.

## Checks (done when)
- All CI gates are green on the exact commit being deployed.
- Every migration was reviewed and is backward compatible with the previous code version.
- Static assets load with hashed names and correct cache headers.
- Smoke tests pass and error rate is within baseline after the watch window.
- The rollback command and previous image tag are written in the release note.

## Pitfalls
- Dropping or renaming a column in the same release that stops using it; old pods still query it during rollout.
- Running `migrate` from every app container at startup, causing races; run it once as a job.
- Long locks from `ALTER TABLE` on hot tables; set `lock_timeout` and split the change.
- Forgetting workers run old code until restarted; keep task signatures backward compatible.
- Collecting static at runtime on read-only file systems, failing the boot.
