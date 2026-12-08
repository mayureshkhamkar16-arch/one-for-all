# Python rules

Extends `rules/common.md`. All common rules apply; the ones below tighten or add.

## Version and dependencies

- Python 3.10 minimum for new work. 3.8 for legacy that we are not rewriting this quarter.
- `uv` for environments and lockfiles, `pip-tools` acceptable, `poetry` acceptable, bare `pip freeze` not acceptable.
- Pin every dependency including transitive. Commit `uv.lock` or `requirements.txt` with hashes.

## Style

- `ruff` and `ruff format` run in CI. `black` not needed when `ruff format` is on.
- `mypy --strict` for new modules, `mypy` without strict for brownfield.
- Type-annotate every public function. `from __future__ import annotations` on every new file until Python 3.12 is the floor.
- No `*` imports outside `__init__.py` re-exports.
- Prefer `pathlib.Path` over `os.path`.

## Idioms

- `dict`, `list`, `set`, `tuple`. Use `dataclass` with `slots=True` for value objects, `pydantic.BaseModel` for IO at boundaries.
- `collections.defaultdict` to avoid key checks; `collections.Counter` for frequency; `collections.deque` for queues; `heapq` for min-heap.
- `bisect` for sorted inserts; `sortedcontainers.SortedList` when ordered membership is needed.
- `functools.lru_cache(maxsize=...)` for memoising pure functions.
- `enumerate`, `zip`, `itertools.pairwise`, `itertools.chain`. Loop-index counters by hand are a smell.
- Context managers for every file, socket, and session: `with open(...)`.

## Async

- `asyncio` for IO-bound. Threads only for blocking library calls that cannot be wrapped.
- `anyio` when portability matters; `trio` for new async design.
- Never call `time.sleep` in async code. `await asyncio.sleep`.
- `asyncio.TaskGroup` for structured concurrency on 3.11+.

## Errors

- Catch specific exceptions. `except Exception:` only at the top boundary with a re-raise.
- Raise domain exceptions, not strings.
- Chain exceptions with `raise NewError(...) from e`.

## Perf pitfalls (also reference 23)

- `in list` in a hot loop is O(n); use a set.
- String concat in a loop; use `"".join(parts)`.
- `copy.deepcopy` on a hot path; pickle or write a bespoke copy.
- `logging` with string format inside the call; use lazy format: `log.info("x=%s", x)`.
- Regex compiled in a loop; compile once at module load.

## Tests

- `pytest` with fixtures. `pytest-mock` for mocks. `hypothesis` for property tests on pure logic.
- `pytest -xvs` locally; CI runs in parallel with `-n auto`.
- Coverage ≥ 80% on changed files; new modules ≥ 90%.
