# Python: testing
Load with rules/python.md when the task touches testing.

## Do
- Use `pytest`. Put tests in `tests/` mirroring the package layout, files named `test_*.py`.
- Use built-in fixtures: `tmp_path` for files, `monkeypatch` for env and attributes, `caplog` for logs, `capsys` for output.
- Table cases with `@pytest.mark.parametrize("raw,expected", [...], ids=[...])`.
- Assert errors with `with pytest.raises(ValueError, match="must be positive"):`.
- Compare floats with `pytest.approx`.
- Property-test pure logic with `hypothesis`: `@given(st.lists(st.integers()))`.
- Patch where the name is looked up, with `autospec=True`: `mock.patch("app.service.send_mail", autospec=True)`.
- Async tests with `pytest-asyncio` (`asyncio_mode = "auto"`) or the `anyio` plugin.
- Freeze time with `time-machine` or `freezegun`; never assert on the real clock.
- Stub HTTP with `respx` (httpx) or `responses` (requests). Block real sockets with `pytest-socket --disable-socket`.
- Run integration tests against the real database engine through `testcontainers`, not SQLite standing in for Postgres.
- Set `filterwarnings = ["error"]` in `pyproject.toml` so deprecations fail the build.
- Shuffle order with `pytest-randomly` and parallelise with `pytest-xdist -n auto`.

## Avoid
- `time.sleep` to wait for work. Poll with a deadline or inject a fake clock.
- Tests that only assert a mock was called. Assert the observable result.
- Shared module-level state between tests. Build state in fixtures with the narrowest scope.
- Large fixtures in `conftest.py` that every test pays for. Keep them next to the tests that use them.
- `except Exception` inside a test. Let failures surface.

## Check
- `pytest -q --cov=src --cov-branch --cov-fail-under=80`
- `pytest -n auto -p randomly` passes twice in a row.
- `pytest --durations=10` lists the slowest tests to fix.
