# Kotlin: performance
Load with rules/kotlin.md when the task touches performance.

## Do
- Measure with kotlinx-benchmark or JMH on the JVM and Jetpack Macrobenchmark or Microbenchmark on Android.
- Use `Sequence` (`asSequence()`) for long chains of `map` and `filter` over large collections to avoid intermediate lists.
- Pre-size collections when the count is known: `ArrayList<T>(n)`, `HashMap<K, V>(n)`, or `buildList(capacity = n) { }`.
- Use `inline` functions for small higher-order helpers called in hot loops, and `value class` to avoid boxing wrappers.
- Use primitive arrays (`IntArray`, `LongArray`) instead of `List<Int>` for large numeric data.
- Run blocking IO on `Dispatchers.IO` and CPU work on `Dispatchers.Default`; keep the main thread free.
- Limit parallelism with `Dispatchers.IO.limitedParallelism(n)` or a `Semaphore` for bounded fan-out.
- Use `flowOn` to move upstream Flow work off the main thread, and `conflate()` or `debounce` for fast producers.
- Build strings with `buildString { }` or `StringBuilder` in loops.
- In Compose, keep parameters stable, use `remember` and `derivedStateOf`, and give `LazyColumn` items a `key`.
- On Android, ship Baseline Profiles and enable R8 full mode to cut startup time.
- Avoid reflection-based serialization in hot paths; kotlinx.serialization generates code at compile time.

## Avoid
- `runBlocking` in production request or UI code. It blocks the thread; use suspend functions.
- Creating new `CoroutineScope`s or `HttpClient`s per request. Share one and close it on shutdown.
- Chains of collection operators on huge lists without sequences, or sequences on tiny lists where they add overhead.
- Boxing in hot code through `List<Int>` or nullable primitives. Use primitive arrays or non-null types.
- Reading large files with `readText()`. Use `useLines { }` or buffered streams.

## Check
- `./gradlew benchmark` (kotlinx-benchmark) shows the improvement with error bars that do not overlap.
- Android Studio Profiler or Perfetto shows no main-thread work over 16 ms on the changed screen.
- The Compose compiler metrics report (`reportsDestination`) lists changed composables as skippable.
