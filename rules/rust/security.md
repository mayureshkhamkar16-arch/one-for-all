# Rust: security
Load with rules/rust.md when the task touches security.

## Do
- Add `#![forbid(unsafe_code)]` to crates that do not need `unsafe`.
- Document every `unsafe` block with a `// SAFETY:` comment and enable `clippy::undocumented_unsafe_blocks`.
- Parse input into newtypes with `TryFrom` so invalid values cannot exist past the boundary.
- Use `checked_*` or `saturating_*` arithmetic on untrusted numbers; set `overflow-checks = true` in the release profile for sensitive crates.
- Convert integers with `u32::try_from(x)?` instead of `as`.
- Wrap secrets in `secrecy::SecretString` and wipe buffers with `zeroize`.
- Compare MACs and tokens with `subtle::ConstantTimeEq`.
- Get randomness from `rand::rngs::OsRng` (`SysRng` in rand 0.10) or `getrandom`.
- Use `sqlx::query!` or bound parameters; never `format!` SQL.
- Use `rustls` for TLS.
- Add `#[serde(deny_unknown_fields)]` on input types and cap body sizes before deserialising.
- Spawn processes with `Command::new(bin).arg(x)`; no shell.
- Fuzz parsers with `cargo fuzz run <target>`.

## Avoid
- `unwrap()` or `expect()` on input-derived values. Return an error with `?`.
- `mem::transmute`. Use safe conversions or `bytemuck`.
- Deriving `Debug` on types holding secrets. Write a redacting `Debug`.
- Trusting `Path::join` with user input. Canonicalise and check `starts_with(base)`.

## Check
- `cargo audit`
- `cargo deny check advisories bans licenses sources`
- `cargo +nightly miri test` on crates with `unsafe`.
