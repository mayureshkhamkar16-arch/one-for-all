---
name: django-tdd
description: Drive Django features test-first with pytest-django, factories, API client tests and query count assertions; use when adding Django behavior safely.
category: backend
triggers: [django tests, pytest-django, django tdd, factory boy, django testcase, drf tests, test first django]
agents: [tdd-loop, test-swarm]
---
# Test-driven Django

Django features built red, green, refactor, with fast isolated tests that cover models, services, views and permissions.

## When to use
- Adding a new endpoint, model or service in Django.
- Fixing a Django bug and preventing regression.
- Replacing fixture JSON files with factories.

## Steps
1. Install `pytest-django` and `factory-boy`. In `pyproject.toml`: `[tool.pytest.ini_options] DJANGO_SETTINGS_MODULE = "config.settings.test"`. Use a fast password hasher in test settings: `PASSWORD_HASHERS = ["django.contrib.auth.hashers.MD5PasswordHasher"]`.
2. Write the failing test first, at the highest useful level (API or service), named after the behavior.
3. Build data with factories, not JSON fixtures:
```python
class OrderFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Order
    owner = factory.SubFactory(UserFactory)
    total_minor = 1500
```
4. Mark DB tests with `@pytest.mark.django_db`. Use `transaction=True` only when testing `on_commit` hooks or real transactions.
5. Test views with `client` or DRF `APIClient`; authenticate with `force_authenticate` or `client.force_login(user)`.
6. Assert permissions explicitly: other users get 403 or 404, anonymous gets 401 or a redirect.
7. Guard performance with `django_assert_num_queries(3)` around list endpoints.
8. Capture `transaction.on_commit` callbacks with `django_capture_on_commit_callbacks(execute=True)`.
9. Mock external services (payment, email, HTTP) at their adapter boundary; use `mailoutbox` fixture for emails.
10. Run `pytest --reuse-db -n auto` locally; in CI run `pytest --create-db` plus `manage.py makemigrations --check`.
11. Refactor only with the suite green; keep each cycle small enough to finish in minutes.

## Checks (done when)
- The new test failed before the change and passes after.
- Permission tests exist for owner, other user and anonymous.
- List endpoints have query count assertions.
- Suite runs in parallel without ordering failures.
- No test hits real external services.

## Pitfalls
- Using `TestCase` fixtures loaded from JSON that rot as models change; prefer factories.
- Forgetting `django_db` marks, giving confusing "Database access not allowed" errors.
- Asserting on full HTML; assert on status, context data or JSON fields instead.
- Factories that create deep object graphs by default, slowing every test; keep defaults minimal.
- Testing `on_commit` side effects without capturing callbacks, so they never run in tests.
