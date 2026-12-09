# Rules: Kotlin (Android / JVM)

Load when the task touches Kotlin. Apply on top of the field skill, never instead of it.

- Null safety: no `!!` outside tests; use `?.`, `?:`, `requireNotNull` with a message.
- Immutability: `val` over `var`, `data class` for models, immutable collections by default.
- Coroutines with structured concurrency; scope to lifecycle; `Dispatchers.IO` for blocking I/O; never block the main thread.
- Sealed classes for state; `when` exhaustive. Extension functions over utility classes.
- Android: respect lifecycle, avoid Context/Activity leaks, use ViewModel + Flow/StateFlow.
