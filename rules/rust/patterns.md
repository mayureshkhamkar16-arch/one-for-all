# Rust: patterns
Load with rules/rust.md when the task touches patterns.

## Do
- Wrap primitives in newtypes (`struct UserId(u64);`) to stop mixups.
- Use a builder for structs with many optional fields.
- Encode states in types (typestate) when misuse must be a compile error.
- Implement `From`, `TryFrom`, `AsRef` and `Display` instead of ad hoc conversion functions.
- Define library errors as a `thiserror` enum; add context in binaries with `anyhow::Context`.
- Match enums exhaustively; mark public enums `#[non_exhaustive]` when variants may grow.
- Accept `impl AsRef<str>` or `&str`, return owned values; use `Cow<'_, str>` when either may occur.
- Release resources in `Drop` (RAII guards).
- Prefer message passing (`tokio::sync::mpsc`) over shared `Arc<Mutex<T>>`.
- Keep visibility tight: `pub(crate)` by default.
- Derive `Default`, `Clone`, `Debug`, `PartialEq` where meaningful.

## Avoid
- `.clone()` to silence the borrow checker. Restructure ownership.
- `Rc<RefCell<T>>` graphs everywhere. Use indices or an arena.
- `Result<T, String>`. Use a typed error.
- `Box<dyn Error>` in a library's public API.
- Trait-object hierarchies imitating class inheritance. Use enums or generics.

## Check
- `cargo clippy --all-targets --all-features -- -D warnings`
- `cargo doc --no-deps` with `#![warn(missing_docs)]` on libraries.
- `cargo semver-checks` before publishing a library.
