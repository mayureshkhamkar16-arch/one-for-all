# Django rules

Extends `rules/common.md` and `rules/python.md`.

## Version

- Django 5.x. Use the LTS at the floor. Python 3.12 for new projects.
- `django-stubs` for mypy.

## Project layout

- Apps are feature-grouped, not model-grouped.
- Shared models in a `core` app only if they truly are shared. Otherwise colocate.
- `settings` split by environment: `settings/base.py`, `dev.py`, `staging.py`, `prod.py`.

## Models

- Explicit `related_name` on every foreign key.
- `on_delete` declared on every FK with intent: `PROTECT` for referenced data, `CASCADE` for owned children, `SET_NULL` for optional, `SET_DEFAULT` rarely.
- Indexes on every column that filters or joins.
- `Meta.default_related_name` to avoid noisy `_set`.
- `UUIDField` for public ids; keep `id` internal.

## Migrations

- One migration per concern. Review the SQL (`sqlmigrate`) before merging.
- Backfill migrations in two steps: add column nullable, backfill with a RunPython that is reversible, then make NOT NULL in a second migration.
- Never squash migrations across a release boundary without a plan.

## Querysets

- `select_related` for FK and OneToOne; `prefetch_related` for reverse and M2M.
- `annotate` and `aggregate` on the DB, not in Python.
- `.only()` and `.defer()` when a view does not need every field.
- Never iterate a queryset twice without `.iterator()` or caching to a list.
- Raw SQL only through parameterised `raw()` or a managed function.

## Views

- Class-based views for CRUD, function views for one-off endpoints.
- `django-ninja` or `djangorestframework` for JSON APIs; pick one per project.
- `TransactionMiddleware` on requests that mutate; `atomic` blocks around multi-table writes.

## Admin

- `ModelAdmin.list_display`, `list_filter`, `search_fields`, `autocomplete_fields` on every registered model.
- Read-only fields on fields the business must not change by hand.
- `history` via `django-simple-history` on anything audited.

## Security

- `DEBUG = False` in prod; `ALLOWED_HOSTS` set.
- `SECURE_*` settings on: SSL redirect, HSTS, referrer policy, content type.
- `django-csp` with a strict policy; `unsafe-inline` only as a documented fallback.
- CSRF on every form; same-site cookies.
- `django-axes` or similar for rate limiting admin logins.

## Testing

- `pytest-django` with `django-fixtures` or `factory_boy` for data.
- `--reuse-db` locally; `--create-db` in CI.
- `django-silk` or `django-debug-toolbar` for N+1 hunting in development.
