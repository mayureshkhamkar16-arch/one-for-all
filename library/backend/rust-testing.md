---
name: rust-testing
description: Test Rust crates with unit, integration, doc and property tests plus async tests and coverage; use when adding or improving Rust test suites.
category: backend
triggers: [rust tests, cargo test, proptest, rust integration tests, tokio test, cargo nextest, rust coverage]
agents: [tdd-loop, test-swarm]
---
# Rust testing

A Rust test suite that checks behavior at unit, integration and doc level, with property tests for tricky logic.

## When to use
- Adding tests to a Rust library, service or CLI.
- Testing async code built on Tokio.
- Adding property-based tests for parsers or algorithms.

## Steps
1. Unit tests live in the same file inside `#[cfg(test)] mod tests { use super::*; ... }` and can reach private items.
2. Integration tests go in `tests/*.rs`; each file is a separate crate that uses only the public API. Share helpers via `tests/common/mod.rs`.
3. Doc examples in `///` comments run with `cargo test --doc`; keep them small and correct.
4. Return `Result` from tests to use `?`:
```rust
#[test]
fn parses_valid_header() -> Result<(), Box<dyn std::error::Error>> {
    let h = parse_header("v=1")?;
    assert_eq!(h.version, 1);
    Ok(())
}
```
5. Use `assert_eq!`, `assert_ne!`, `assert!(matches!(err, StoreError::NotFound(_)))`, and `#[should_panic(expected = "...")]` only for intended panics.
6. Async tests: `#[tokio::test]` (add `flavor = "multi_thread"` when testing concurrency). Use `tokio::time::pause()` (needs tokio feature `test-util`) to control timers without real sleeps.
7. Property tests with `proptest`: `proptest! { #[test] fn roundtrip(s in ".*") { prop_assert_eq!(decode(&encode(&s))?, s); } }`.
8. Abstract I/O behind traits and pass fakes in tests; use `tempfile` for filesystem tests.
9. Snapshot complex output with `insta` (`insta::assert_snapshot!`) and review changes with `cargo insta review`.
10. Run faster in CI with `cargo nextest run`; note it does not run doctests, so also run `cargo test --doc`.
11. Measure coverage with `cargo llvm-cov` and review uncovered branches in core modules.
12. Benchmarks use `criterion` in `benches/`, not ad hoc timing in tests.

## Checks (done when)
- `cargo test --all-features` passes, including doctests.
- Public API behavior is covered by integration tests in `tests/`.
- Parsers and encoders have property tests for roundtrip or invariants.
- Async tests avoid real sleeps and pass under `multi_thread` flavor.
- Snapshots are committed and reviewed, not blindly accepted.

## Pitfalls
- Tests that share a global state (env vars, current dir) running in parallel; isolate or serialize them.
- Using `unwrap()` everywhere in tests, giving poor failure messages; prefer `?` or `expect("why")`.
- Forgetting that integration tests cannot see private items, then making everything `pub`; test through the API.
- Accepting all snapshot changes without reading diffs.
- Blocking calls inside `#[tokio::test]` that stall the single-threaded runtime.
