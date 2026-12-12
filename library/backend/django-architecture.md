---
name: django-architecture
description: Structure a Django project into focused apps, thin views, service functions and safe ORM queries; use when designing or refactoring Django code.
category: backend
triggers: [django, django apps, django orm, django structure, django rest framework, drf, django models]
agents: [backend-data-master, archify, deep-modules]
---
# Django project architecture

A Django codebase with clear app boundaries, business logic outside views, efficient queries and settings driven by environment.

## When to use
- Starting a Django or Django REST Framework project.
- A project with fat views or fat models that is hard to change.
- Slow pages caused by N+1 queries.
- Splitting one giant app into feature apps.

## Steps
1. Layout: `config/` (settings, urls, asgi, wsgi), `apps/<feature>/` each with `models.py`, `services.py`, `selectors.py`, `api/` or `views.py`, `admin.py`, `tests/`. One app per bounded feature, not per table.
2. Split settings: `config/settings/base.py`, `dev.py`, `prod.py`; read secrets and URLs from env (`os.environ["DJANGO_SECRET_KEY"]`, `DATABASE_URL` via a parser). Select with `DJANGO_SETTINGS_MODULE`.
3. Define a custom user model before the first migration: `AUTH_USER_MODEL = "accounts.User"`. Changing it later is painful.
4. Keep views thin: parse input (form or serializer), call a service, render or serialize the result. Put writes in `services.py` functions with explicit args; put read queries in `selectors.py`.
5. Wrap multi-step writes in `transaction.atomic()`. Use `select_for_update()` inside it when you read then update a row under contention.
6. Kill N+1 queries: `select_related` for foreign keys and one-to-one, `prefetch_related` for reverse and many-to-many. Use `only()` or `values()` for wide tables.
7. Add DB constraints, not just Python checks: `Meta.constraints = [models.UniqueConstraint(...), models.CheckConstraint(...)]` and `db_index=True` or `Meta.indexes` on filter columns.
8. With DRF, use separate input and output serializers, set `permission_classes` on every view, and paginate list endpoints (`DEFAULT_PAGINATION_CLASS`).
9. Use signals sparingly; prefer explicit service calls so control flow is visible.
10. Review migrations: `python manage.py makemigrations --check --dry-run` in CI catches missing migrations; `sqlmigrate app 0005` shows the SQL.

## Checks (done when)
- Each app has a single purpose and no circular imports between apps.
- Views contain no ORM writes beyond calling services.
- Django Debug Toolbar or `assertNumQueries` shows constant query counts on list pages.
- `makemigrations --check` passes in CI.
- Settings load secrets only from the environment.

## Pitfalls
- Putting all logic in `save()` overrides or signals, making behavior hidden and hard to test.
- Iterating a queryset and touching relations in templates, producing hundreds of queries.
- Using `null=True` on `CharField`; use `blank=True` with empty string default instead.
- Running data migrations that import models directly; use `apps.get_model` inside `RunPython`.
- Forgetting `on_delete` semantics; pick `PROTECT` for financial or audit data, not `CASCADE`.
