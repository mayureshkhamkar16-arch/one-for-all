# Django: testing
Load with rules/django.md when the task touches testing.

## Do
- Use `pytest` with `pytest-django`; set `DJANGO_SETTINGS_MODULE` in `pytest.ini` or `pyproject.toml`.
- Mark database tests with `@pytest.mark.django_db`; each test runs in a transaction that rolls back.
- Build test data with `factory_boy` factories (`UserFactory`, `OrderFactory`) instead of fixtures in JSON files.
- Use the `client` and `admin_client` fixtures for views, and DRF's `APIClient` with `force_authenticate(user=...)` for APIs.
- Assert query counts on hot views with `django_assert_num_queries` (pytest-django) or `self.assertNumQueries(n)`.
- Test permissions explicitly: anonymous, owner, other user and staff for each protected view.
- Test forms and serializers directly with valid and invalid payloads and assert the exact error fields.
- Use `@pytest.mark.django_db(transaction=True)` or `TransactionTestCase` only when testing `on_commit` hooks or real transactions; otherwise use `django_capture_on_commit_callbacks`.
- Freeze time with `freezegun` or `time-machine` for anything that depends on `timezone.now()`.
- Run tests against the production database engine (PostgreSQL), not SQLite, so constraints and JSON lookups behave the same.
- Use `override_settings` or the `settings` fixture to change settings per test.
- Check migrations in CI: no missing migrations and migrations apply from zero.

## Avoid
- Fixtures loaded from large JSON dumps. They rot as models change; use factories.
- Calling external APIs in tests. Patch the client with `unittest.mock.patch` or use `responses`.
- Testing Django itself (that `CharField` saves a string). Test your rules and views.
- Sharing state through module-level objects across tests. Create data per test.
- Slow suites from password hashing. Set `PASSWORD_HASHERS = ["django.contrib.auth.hashers.MD5PasswordHasher"]` in test settings only.

## Check
- `pytest -q --reuse-db` passes.
- `python manage.py makemigrations --check --dry-run` exits 0.
- `pytest --cov=. --cov-report=term-missing` shows changed modules at or above 80 percent.
