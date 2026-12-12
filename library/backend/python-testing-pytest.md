---
name: python-testing-pytest
description: Build fast, reliable pytest suites with fixtures, parametrize, mocking and coverage; use when adding or fixing tests for Python code.
category: backend
triggers: [pytest, python tests, fixtures, parametrize, coverage, conftest, mock, unit test python]
agents: [tdd-loop, test-swarm, qa-jury]
---
# Python testing with pytest

A pytest suite that runs in seconds, isolates side effects and fails with clear messages.

## When to use
- Adding tests to a Python service, library or script.
- Fixing flaky or slow pytest runs.
- Introducing coverage gates in CI.
- Writing tests first for a bug fix.

## Steps
1. Install dev deps: `pytest`, `pytest-cov`, and `pytest-xdist` if the suite is large. Configure in `pyproject.toml`:
```toml
[tool.pytest.ini_options]
testpaths = ["tests"]
addopts = "-ra --strict-markers --strict-config"
markers = ["slow: long running", "integration: needs external services"]
```
2. Mirror the source layout: `src/pkg/orders.py` maps to `tests/test_orders.py`. Name tests by behavior: `test_refund_rejected_when_order_unpaid`.
3. Use plain `assert`; pytest rewrites it to show values. For exceptions use `with pytest.raises(ValueError, match="unpaid"):`.
4. Put shared fixtures in `tests/conftest.py`. Keep scope `function` by default; use `session` only for expensive, read-only resources.
5. Use built-in fixtures: `tmp_path` for files, `monkeypatch` for env vars and attributes, `caplog` for logs, `capsys` for stdout.
6. Cover input tables with `@pytest.mark.parametrize("raw,expected", [...], ids=[...])`.
7. Mock only at boundaries (HTTP, clock, queue). Use `unittest.mock.patch` on the name where it is looked up, for example `patch("pkg.orders.send_email")`, and set `autospec=True`.
8. For databases, wrap each test in a transaction that rolls back, or use a throwaway container in an `integration` marked suite.
9. Run `pytest -x -q` locally, `pytest -n auto --cov=src --cov-report=term-missing --cov-fail-under=85` in CI.
10. Make time deterministic by injecting a clock function or freezing time with a dedicated library; never `sleep` in tests.

## Checks (done when)
- `pytest` passes three times in a row and with `-p no:randomly` removed or random order enabled.
- Coverage meets the agreed floor and new code paths are covered.
- No test depends on network, real time or the order of other tests.
- Each new bug fix has a test that failed before the fix.
- Unit suite runs in under 30 seconds on a laptop.

## Pitfalls
- Patching where a function is defined instead of where it is imported, so the mock never applies.
- Session-scoped fixtures that mutate state, leaking between tests; return fresh objects or copy.
- Over-mocking internal code, which tests the mock rather than behavior; mock edges only.
- Asserting on full log or error strings that change often; assert on key fragments with `match`.
- Leaving `print` debugging and `breakpoint()` in tests; Ruff rule `T20` catches prints.
