# Rust: performance
Load with rules/rust.md when the task touches performance.

## Do
- Measure release builds only; benchmark with `criterion` under `cargo bench`.
- Find hot spots with `cargo flamegraph` or `perf record -g`.
- Tune the release profile when measured: `lto = "fat"`, `codegen-units = 1`.
- Preallocate: `Vec::with_capacity(n)`, `String::with_capacity(n)`.
- Chain iterators and `collect` once at the end.
- Borrow slices and `&str` instead of cloning owned values.
- Wrap files and sockets in `BufReader` and `BufWriter`.
- Use `FxHashMap` or `ahash` for keys that are not attacker-controlled.
- Parallelise data work with `rayon` `par_iter()`.
- Move blocking work out of async tasks with `tokio::task::spawn_blocking`.
- Profile heap use with `dhat` or `heaptrack`.

## Avoid
- `clone()` and `to_string()` in hot loops.
- `format!` in hot paths. Use `write!` into a reused buffer.
- A single contended `Mutex`. Shard it, use `RwLock`, or atomics.
- Benchmarking debug builds.
- `#[inline(always)]` without a benchmark proving it helps.

## Check
- `cargo bench` and compare against the saved criterion baseline.
- `cargo flamegraph --bin app -- <args>`
- `hyperfine './target/release/app input.txt'`
