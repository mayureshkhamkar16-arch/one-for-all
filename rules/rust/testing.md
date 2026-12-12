# Rust: testing
Load with rules/rust.md when the task touches testing.

## Do
- Put unit tests in `#[cfg(test)] mod tests` next to the code; integration tests in `tests/`.
- Write runnable examples in doc comments; `cargo test` runs them.
- Return `Result<(), Box<dyn std::error::Error>>` from tests to use `?`.
- Assert enum shapes with `assert!(matches!(res, Err(Error::NotFound { .. })))`.
- Property-test pure logic with `proptest!`.
- Snapshot complex output with `insta::assert_snapshot!` and review with `cargo insta review`.
- Use `#[tokio::test]` for async and `tokio::time::pause()` to control time.
- Fake dependencies with traits; reach for `mockall` only at IO boundaries.
- Use the `tempfile` crate for filesystem tests.
- Test feature combinations: `--all-features` and `--no-default-features`.
- Run with `cargo nextest` for speed and per-test isolation.

## Avoid
- Permanent `#[ignore]`. Fix or delete the test.
- `std::thread::sleep` in tests. Use channels, barriers or paused time.
- Global state shared between tests; they run in parallel threads.
- Making items `pub` just for tests. Use `pub(crate)` or test inside the module.
- `#[should_panic]` without `expected = "..."`.

## Check
- `cargo nextest run --all-features`
- `cargo test --doc`
- `cargo llvm-cov --fail-under-lines 80`
