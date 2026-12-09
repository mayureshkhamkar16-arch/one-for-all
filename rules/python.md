# Rules: Python 3.11+

Load when the task touches Python 3.11+. Apply on top of the field skill, never instead of it.

- Type-hint public functions; run `mypy`/`pyright` on library code. f-strings, not `%`/`.format`.
- Use `pathlib`, context managers (`with`) for files/locks/connections, and `dataclasses`/`pydantic` for structured data.
- Never bare `except:`; catch the specific exception, add context, re-raise or handle. Log with `logging`, not `print`.
- Validate and sanitise all external input. SQL via parameterised queries or an ORM, never f-string SQL.
- Virtualenv + pinned `requirements`/`pyproject`; no system-wide installs. Run untrusted-dir scripts with `-I`.
- Money as `Decimal` or integer minor units; UTC datetimes (`datetime.now(timezone.utc)`).
- Prefer comprehensions and generators for data flow; avoid mutable default arguments.
