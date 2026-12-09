# Rules: Rust

Load when the task touches Rust. Apply on top of the field skill, never instead of it.

- Return `Result<T, E>`; propagate with `?`; reserve `panic!`/`unwrap` for invariants and tests. Model errors with an enum (thiserror).
- Borrow over clone; clone when it buys clarity, not reflexively. Prefer `&str`/`&[T]` params.
- `unsafe` only with a documented invariant and a safe wrapper. No data races by construction; `Send`/`Sync` honestly.
- Use iterators and `Option`/`Result` combinators; exhaustive `match`. `clippy` clean in CI.
