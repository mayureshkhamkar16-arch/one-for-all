# Python: patterns
Load with rules/python.md when the task touches patterns.

## Do
- Model values with `@dataclass(frozen=True, slots=True)`; validate external input with `pydantic.BaseModel` at the edge only.
- Define interfaces with `typing.Protocol` instead of deep ABC hierarchies.
- Inject dependencies through constructor or function parameters, not module globals.
- Use `enum.Enum` or `enum.StrEnum` (3.11) for closed sets and `match` (3.10) for structural dispatch.
- Describe dict shapes with `TypedDict`, constants with `Final`, fixed strings with `Literal`.
- Wrap resources in context managers; use `contextlib.contextmanager` and `ExitStack` for several.
- Root each package's errors in one base exception; chain with `raise AppError(...) from e`.
- Get loggers with `logging.getLogger(__name__)`; configure handlers only in the entry point.
- Stream large data with generators and `itertools`; return lists only when the caller needs random access.
- Cache pure functions with `functools.cache` or `lru_cache(maxsize=1024)`.
- Expose the public API with `__all__`; prefix private names with `_`.
- Entry points: `def main() -> int` plus `raise SystemExit(main())` under `if __name__ == "__main__":`.

## Avoid
- Mutable default arguments. Default to `None` and create inside.
- A catch-all `utils.py`. Name modules after what they do.
- `from module import *`. Import names explicitly.
- Long `isinstance` chains. Use `match`, a dispatch dict or `functools.singledispatch`.
- `except Exception: pass`. Catch the specific error and log or re-raise.
- Singletons held in module state. Pass the object in.

## Check
- `ruff check --select B,SIM,UP,PL .`
- `mypy --strict src`
- `python -X dev -m pytest` surfaces resource and deprecation warnings.
