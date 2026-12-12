---
name: python-idioms
description: Write idiomatic, typed, maintainable Python 3.11+ code; use when authoring or reviewing Python modules, scripts or libraries.
category: backend
triggers: [python, pythonic, type hints, dataclass, python style, ruff, mypy, python review]
agents: [language-reviewer, code-review-jury]
---
# Idiomatic modern Python

Python code that reads clearly, passes strict type checking and lint, and avoids the classic runtime traps.

## When to use
- Writing a new Python module, CLI or library.
- Reviewing a Python pull request for style and correctness.
- Upgrading old Python 2 style or untyped code to 3.11+.
- Setting up lint and type tooling for a repo.

## Steps
1. Pin the interpreter in `pyproject.toml` with `requires-python = ">=3.11"` and keep all tool config there.
2. Add Ruff for lint and format: `ruff check --fix .` and `ruff format .`. Enable rule sets `E`, `F`, `I`, `B`, `UP`, `SIM`, `RUF` under `[tool.ruff.lint] select`.
3. Type every public function. Run `mypy --strict src/` (or pyright) in CI. Use built-in generics (`list[int]`, `dict[str, Any]`) and `X | None` instead of `Optional[X]`.
4. Model data with `@dataclass(frozen=True, slots=True)` for internal values and Pydantic only at trust boundaries (HTTP, files, env).
5. Prefer comprehensions and generators over manual loops that build lists; use `itertools` and `collections` (`Counter`, `defaultdict`, `deque`).
6. Use context managers for every resource: `with open(path, encoding="utf-8") as f:`. Write your own with `contextlib.contextmanager`.
7. Use `pathlib.Path` for paths, `logging` (not `print`) for diagnostics, and f-strings for formatting except inside log calls, where you pass args: `log.info("saved %s", key)`.
8. Raise specific exceptions; define a small hierarchy per package (`class AppError(Exception)`). Never use bare `except:`; catch the narrowest type and re-raise with `raise NewError(...) from exc`.
9. Use `enum.Enum` or `typing.Literal` for fixed choices instead of magic strings.
10. Keep modules import-safe: no work at import time; put entry code under `if __name__ == "__main__":`.

```python
from dataclasses import dataclass

@dataclass(frozen=True, slots=True)
class Money:
    amount_minor: int  # store integer minor units, never float
    currency: str
```

## Checks (done when)
- `ruff check .` and `ruff format --check .` pass with no ignores added for new code.
- `mypy --strict` (or pyright strict) passes on changed modules.
- No bare `except:`, no mutable default arguments, no `print` in library code.
- Every file handle, lock and connection is opened in a `with` block.
- Public functions have type hints and a one-line docstring where intent is not obvious.

## Pitfalls
- Mutable default arguments (`def f(x=[])`) share state across calls; default to `None` and create inside.
- Late binding in closures inside loops captures the last value; bind with a default arg or `functools.partial`.
- Using `float` for money or exact quantities; use `int` minor units or `decimal.Decimal`.
- Comparing to singletons with `==`; use `is None`.
- `datetime.now()` without a timezone; use `datetime.now(tz=UTC)` and store UTC.
- Catching `Exception` and swallowing it hides bugs; log with `log.exception` and re-raise or return an explicit error.
