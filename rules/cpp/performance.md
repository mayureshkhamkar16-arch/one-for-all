# C++: performance
Load with rules/cpp.md when the task touches performance.

## Do
- Benchmark Release builds only (`-O2` or `-O3`, `-DNDEBUG`); turn on LTO with `CMAKE_INTERPROCEDURAL_OPTIMIZATION ON`.
- Profile with `perf record -g ./app` and `perf report`, or `valgrind --tool=callgrind`.
- Benchmark with Google Benchmark and `benchmark::DoNotOptimize` to keep the work alive.
- Call `reserve()` on vectors and hash maps when the size is known.
- Prefer contiguous containers (`std::vector`, `std::flat_map` in C++23) over node-based ones.
- Construct in place with `emplace_back` and move instead of copy.
- Lay out hot data for cache: struct of arrays, 64-byte lines, `alignas(std::hardware_destructive_interference_size)` against false sharing.
- Use `std::pmr::monotonic_buffer_resource` for many short-lived allocations.
- Replace virtual dispatch in tight loops with templates or `std::variant`.
- Try profile-guided optimisation: `-fprofile-generate`, run a workload, then `-fprofile-use`.
- Speed builds with `ccache` and `target_precompile_headers`.

## Avoid
- `std::endl` in loops. Write `'\n'`.
- Exceptions as control flow on hot paths.
- Copying `std::shared_ptr` in hot loops. Pass by reference.
- `-ffast-math` across the whole program.
- Micro-optimising code the profiler does not flag.

## Check
- `perf stat -e cycles,instructions,cache-misses ./build/app`
- `./build/bench --benchmark_repetitions=10 --benchmark_report_aggregates_only=true`
- `heaptrack ./build/app` or `valgrind --tool=massif ./build/app` for allocations.
