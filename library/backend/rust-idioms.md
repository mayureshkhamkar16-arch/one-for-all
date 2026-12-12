---
name: rust-idioms
description: Write idiomatic Rust with ownership-friendly APIs, typed errors, iterators and safe concurrency; use when writing or reviewing Rust crates.
category: backend
triggers: [rust, rust idioms, borrow checker, rust errors, clippy, cargo, rust review, traits]
agents: [language-reviewer, code-review-jury]
---
# Idiomatic Rust

Rust code with clear ownership, expressive types, precise errors and no needless clones or unsafe blocks.

## When to use
- Writing a new Rust crate, service or CLI.
- Reviewing Rust code for idioms and API design.
- Fighting the borrow checker or excessive cloning.

## Steps
1. Gate CI on `cargo fmt --check`, `cargo clippy --all-targets --all-features -- -D warnings` and `cargo test`.
2. Take borrowed parameters: `&str` over `&String`, `&[T]` over `&Vec<T>`, `impl AsRef<Path>` for paths. Return owned values.
3. Model states with enums and make invalid states unrepresentable; use newtypes (`struct UserId(u64);`) instead of bare primitives.
4. Errors: in libraries define an enum with `thiserror`; in binaries use `anyhow` with `.context("loading config")?`. Never `unwrap()` on input you do not control.
```rust
#[derive(Debug, thiserror::Error)]
pub enum StoreError {
    #[error("item {0} not found")]
    NotFound(u64),
    #[error(transparent)]
    Io(#[from] std::io::Error),
}
```
5. Use `?` for propagation, `Option` combinators (`map`, `and_then`, `ok_or`) and `if let` or `let else` for early returns.
6. Prefer iterator chains (`iter().filter().map().collect()`) over index loops; they are bounds-check friendly and clear.
7. Derive common traits (`Debug`, `Clone`, `PartialEq`, `Eq`, `Hash`, `Default`) where meaningful; implement `Display` for user-facing types and `From` for conversions.
8. Share data across threads with `Arc<T>`; mutate with `Mutex` or `RwLock`, or pass ownership through channels. Keep lock scopes short and never hold a std lock across `.await`.
9. Document public items with `///` and include runnable examples, which `cargo test` executes as doctests.
10. Keep `unsafe` out unless required; when used, isolate it in a small module with a `// SAFETY:` comment explaining the invariant, and run Miri on it.
11. Use `#[must_use]` on functions whose result should not be ignored, and `#[non_exhaustive]` on public enums that may grow.

## Checks (done when)
- `cargo clippy -D warnings` passes on all targets.
- No `unwrap` or `expect` in library code paths reachable by user input.
- Public API has doc comments and at least one doctest per key type.
- No `.clone()` added only to silence the borrow checker without a reason.
- `cargo test` passes, and `cargo miri test` passes for any unsafe code.

## Pitfalls
- Cloning large data to escape lifetime errors; restructure ownership or borrow narrower scopes.
- `Rc<RefCell<T>>` everywhere, recreating garbage-collected designs with runtime panics.
- Exposing `anyhow::Error` from a library API; callers cannot match on it.
- Using `String` for every identifier, losing type safety; use newtypes.
- Ignoring `Result` from `write!` or flush on files, silently losing data.
