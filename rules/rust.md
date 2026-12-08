# Rust rules

Extends `rules/common.md`.

## Version and tools

- Latest stable toolchain. `rust-toolchain.toml` pins the version per repo.
- `cargo fmt` enforced. `cargo clippy --all-targets --all-features -- -D warnings` is the CI gate.
- `cargo deny` for license and security.
- `cargo-nextest` for faster test runs.

## Style

- Error types with `thiserror` for libraries, `anyhow` for applications.
- Avoid `unwrap()` and `expect()` outside tests, prototypes, and `main` boot.
- Prefer `?` and typed errors over panics.
- Use `Result` returning constructors; no `Default::default()` when the construction can fail.

## Memory and lifetimes

- Borrow first, own when the API needs it. `&str` beats `String` in parameters.
- `Arc<T>` only when shared ownership is real; `Rc<T>` for single-threaded shared.
- `Box<dyn Trait>` for dynamic dispatch; generics for static dispatch; `impl Trait` for internal returns.
- No `clone()` in a hot loop.

## Concurrency

- `tokio` for async runtimes with the `rt-multi-thread` feature in servers.
- `Send + Sync` bounds declared explicitly on shared data.
- `tokio::sync::Mutex` for async contexts; `parking_lot::Mutex` otherwise.
- Cancellation-safe futures or a cancellation token for anything long running.

## Dependencies

- `cargo tree` on every new dep. Reject anything with > 50 transitive deps unless necessary.
- `cargo audit` on every CI build.

## Tests

- Unit tests next to the code with `#[cfg(test)]`.
- Integration tests in `tests/`.
- Property tests with `proptest` for parsers and math.
- `#[should_panic]` is a last resort; prefer `Result` returning tests.

## Perf

- `#[inline]` only after measuring; the compiler usually knows better.
- `Vec::with_capacity` when size is known.
- `String::with_capacity` for hot concatenation.
- `smallvec::SmallVec` for stack-first vectors in hot paths.
- `criterion` for benchmarks; no `std::time::Instant` ad-hoc timing shipped to repo.
