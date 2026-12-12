# Django: patterns
Load with rules/django.md when the task touches patterns.

## Do
- Split settings into `base.py`, `local.py` and `production.py`, or use one file driven by environment variables.
- Set `AUTH_USER_MODEL` to a custom user model at the start of every project, and refer to it with `settings.AUTH_USER_MODEL` or `get_user_model()`.
- Keep apps small and focused; each app owns its models, URLs, admin and tests.
- Put business rules in model methods, custom managers or a `services.py` module, not in views or templates.
- Add custom `QuerySet` methods (`Order.objects.paid().for_user(u)`) via `QuerySet.as_manager()` for reusable filters.
- Use class-based generic views or DRF `ModelViewSet` when they fit, and plain function views when they do not.
- Wrap multi-step writes in `transaction.atomic()` and trigger side effects with `transaction.on_commit(...)`.
- Add database constraints in `Meta.constraints` (`UniqueConstraint`, `CheckConstraint`) instead of only form validation.
- Name URLs and reverse them with `reverse("orders:detail", args=[pk])` or `{% url %}`.
- Use `timezone.now()` and keep `USE_TZ = True`.
- Run slow work (email, image processing) in a task queue such as Celery or Django-Q, triggered from `on_commit`.
- Use signals only for cross-app decoupling; prefer explicit calls inside the same app.

## Avoid
- Fat views that mix querying, rules and formatting. Move rules to services or models.
- `null=True` on `CharField` and `TextField`. Use `blank=True, default=""` so there is one empty value.
- `Model.objects.get()` without handling `DoesNotExist`. Use `get_object_or_404` in views.
- Editing applied migrations. Add a new migration instead.
- Importing models from other apps at module level in a way that creates circular imports. Use string references like `"orders.Order"`.

## Check
- `python manage.py check` reports no issues.
- `ruff check .` and `ruff format --check .` pass.
- `python manage.py showmigrations` shows every migration applied in staging before deploy.
