---
name: rust-async-tokio
description: Build async Rust services on Tokio with tasks, channels, cancellation, timeouts and backpressure; use when writing concurrent network code in Rust.
category: backend
triggers: [tokio, async rust, rust futures, axum, tokio spawn, rust channels, async await rust]
agents: [backend-data-master, speed-engineer]
---
# Async Rust with Tokio

Concurrent Rust services that never block the runtime, cancel cleanly, bound their queues and shut down gracefully.

## When to use
- Writing network servers or clients in Rust (Axum, Hyper, Tonic).
- Fan-out work across many I/O calls.
- Debugging hangs, stalls or memory growth in async Rust.

## Steps
1. Start the runtime with `#[tokio::main]` and enable only needed features in `Cargo.toml` (for example `tokio = { version = "1", features = ["rt-multi-thread", "macros", "net", "time", "sync", "signal"] }`).
2. Never block inside async code. Move CPU-heavy or blocking calls to `tokio::task::spawn_blocking`; use async clients for I/O.
3. Every spawned task needs an owner. Track them with `tokio::task::JoinSet` and await results; log or propagate panics from `JoinError`.
4. Bound concurrency and queues: use `mpsc::channel(capacity)` (bounded) and `tokio::sync::Semaphore` to cap in-flight work.
5. Add timeouts to every external call:
```rust
let resp = tokio::time::timeout(Duration::from_secs(5), client.get(url).send()).await??;
```
6. Cancellation: futures are cancelled when dropped. Make code cancel-safe and use `tokio_util::sync::CancellationToken` to signal tasks; inside `tokio::select!`, use only cancel-safe branches or pin state outside the loop.
7. Graceful shutdown: listen for `tokio::signal::ctrl_c()` and SIGTERM, cancel the token, stop accepting, then await the `JoinSet` with a deadline. Axum supports `.with_graceful_shutdown(signal)`.
8. Shared state: `Arc<AppState>` with async-aware locks (`tokio::sync::Mutex`) only when the guard must live across `.await`; otherwise use `std::sync::Mutex` and drop it before awaiting.
9. Use `tracing` with `#[tracing::instrument]` for spans across awaits; add `tokio-console` in development to find stuck tasks.
10. Pools: use `sqlx` or `deadpool` with a max size matched to the database; reuse one `reqwest::Client`.

## Checks (done when)
- No blocking calls (std file I/O, `std::thread::sleep`, heavy CPU) on runtime worker threads.
- All channels are bounded or have a documented reason not to be.
- Every outbound call has a timeout and a retry policy with backoff where idempotent.
- SIGTERM leads to a clean exit within the deadline with no lost in-flight requests.
- `tokio-console` or traces show no tasks stuck in a pending state under load.

## Pitfalls
- Holding a `std::sync::MutexGuard` across `.await`, which can deadlock or fail `Send` bounds.
- `tokio::spawn` without keeping the handle, so panics and errors vanish.
- Unbounded channels hiding backpressure until memory runs out.
- Using `select!` with a non-cancel-safe future in a loop, losing partially read data.
- Creating a new runtime inside async code (`Runtime::new` then `block_on`), which panics.
