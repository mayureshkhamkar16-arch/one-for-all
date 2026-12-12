# Python: performance
Load with rules/python.md when the task touches performance.

## Do
- Profile before changing code: `python -m cProfile -o out.prof app.py`, `py-spy record -o profile.svg --pid <pid>`, or `scalene`.
- Micro-benchmark with `python -m timeit` or `pytest-benchmark`, never with one manual run.
- Use `set` or `dict` for membership tests; `collections.deque` for queues; `heapq` for top-k; `bisect` for sorted inserts.
- Build strings with `"".join(parts)`.
- Iterate large files line by line and stream with generators and `itertools.islice`.
- Use `__slots__` or `dataclass(slots=True)` when creating millions of objects.
- Vectorise numeric work with NumPy or Polars instead of Python loops.
- Use `asyncio` for IO-bound fan-out and `ProcessPoolExecutor` for CPU-bound work (the GIL blocks threads on CPU unless you run a free-threaded build, supported from 3.14).
- Batch database writes (`executemany`, bulk inserts) and kill N plus 1 with `selectinload` or `joinedload` in SQLAlchemy.
- Compile regexes once at module level.
- Track memory with `tracemalloc.start()` and `tracemalloc.take_snapshot()`.
- Use `orjson` when JSON encoding shows up in the profile.

## Avoid
- `list.pop(0)` or `insert(0, x)` in loops: O(n). Use `deque`.
- Threads for CPU-bound work. Use processes or a native extension.
- `f.read()` on multi-gigabyte files. Iterate or use `mmap`.
- `+=` string concatenation in a loop. Collect and join.
- Optimising code the profiler does not flag.

## Check
- `python -m cProfile -s cumtime app.py | head -30`
- `py-spy top --pid <pid>` on the live process.
- `pytest --benchmark-only --benchmark-compare` against the saved baseline.
