---
name: kotlin-coroutines-flow
description: Use Kotlin coroutines and Flow with structured concurrency, proper dispatchers, cancellation and backpressure; use when writing async Kotlin code.
category: backend
triggers: [kotlin coroutines, flow, suspend, structured concurrency, coroutine scope, stateflow, dispatchers]
agents: [backend-data-master, language-reviewer]
---
# Kotlin coroutines and Flow

Async Kotlin code where every coroutine has a scope, cancellation propagates, blocking work runs on the right dispatcher and streams apply backpressure.

## When to use
- Writing suspend functions or concurrent work in Kotlin services or Android.
- Streaming data with `Flow`, `StateFlow` or `SharedFlow`.
- Debugging leaked coroutines, hangs or swallowed cancellations.

## Steps
1. Launch coroutines only in a scope with a clear lifetime (request, component, application). Never use `GlobalScope` in production code.
2. Run parallel work with `coroutineScope { }` so one failure cancels siblings and the caller waits for all:
```kotlin
suspend fun load(id: Long): Page = coroutineScope {
    val user = async { users.get(id) }
    val orders = async { orders.forUser(id) }
    Page(user.await(), orders.await())
}
```
3. Use `supervisorScope` or `SupervisorJob` only when children must fail independently, and handle each child's error.
4. Pick dispatchers: `Dispatchers.IO` for blocking I/O (JDBC, files), `Dispatchers.Default` for CPU work. Switch with `withContext(Dispatchers.IO) { ... }` inside the function that blocks, so callers stay main-safe.
5. Add timeouts with `withTimeout(5.seconds)` or `withTimeoutOrNull`; cap concurrency with `Semaphore(n).withPermit { }`.
6. Respect cancellation: long loops call `ensureActive()` or `yield()`. Never swallow `CancellationException`; rethrow it if you catch `Exception` or `Throwable`.
7. Flow basics: cold `flow { emit(x) }`, transform with `map`, `filter`, `flatMapMerge(concurrency = 4)`, handle errors with `catch` upstream of `collect`, and use `flowOn(Dispatchers.IO)` to move upstream work.
8. Backpressure: `buffer(capacity)`, `conflate()` for latest-only, or `collectLatest` to cancel stale work.
9. Hot state: `MutableStateFlow` for current value, `MutableSharedFlow(replay = 0, extraBufferCapacity = n)` for events; expose read-only `StateFlow` and `SharedFlow`.
10. Install a `CoroutineExceptionHandler` on root scopes to log uncaught failures from `launch`.
11. Test with `kotlinx-coroutines-test`: `runTest { }` uses virtual time, so `delay` is skipped; inject dispatchers to make code testable.

## Checks (done when)
- No `GlobalScope`, no `runBlocking` inside request handlers or suspend functions.
- Every blocking call runs under `Dispatchers.IO` or a dedicated pool.
- Every outbound call has a timeout.
- Cancelling the parent scope stops all child work in tests.
- Flows that hit the network or DB have explicit error handling and dispatcher choice.

## Pitfalls
- `runCatching { suspendCall() }` catching `CancellationException`, breaking cancellation.
- Using `async` without `await`, losing exceptions until scope completion.
- `MutableStateFlow` with mutable objects; emitting the same instance does not notify collectors.
- Calling blocking JDBC inside `Dispatchers.Default`, starving CPU threads.
- Creating a new `CoroutineScope(Job())` per call and never cancelling it, leaking coroutines.
