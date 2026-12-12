# Kotlin: patterns
Load with rules/kotlin.md when the task touches patterns.

## Do
- Use `val` by default and read-only collection types (`List`, `Map`) in public APIs.
- Model data with `data class` and closed state with `sealed interface` plus exhaustive `when` without `else`.
- Use `@JvmInline value class` for typed ids and units (`value class UserId(val value: Long)`).
- Handle nullability with `?.`, `?:` and `requireNotNull(x) { "message" }` instead of `!!`.
- Check arguments with `require(...)` and state with `check(...)` at the top of functions.
- Use structured concurrency: launch coroutines in a scope owned by a lifecycle (`viewModelScope`, `coroutineScope { }`), never `GlobalScope`.
- Make suspend functions main-safe: switch with `withContext(Dispatchers.IO)` inside the function that does blocking IO.
- Expose UI state as `StateFlow` and one-off events through a `Channel` or a state field, not a mutable public property.
- Rethrow `CancellationException` when catching broad exceptions in coroutines.
- Use scope functions sparingly and for their purpose: `apply` for configuring, `let` for null checks, `also` for side effects.
- Use extension functions for helpers on types you do not own, kept in a file named after the type.
- Inject dependencies through constructors (Hilt, Koin or Spring) and depend on interfaces at module boundaries.
- Return `Result<T>` or a sealed result type for expected failures; reserve exceptions for unexpected ones.

## Avoid
- `!!` to silence the compiler. Handle the null case or fail with `requireNotNull` and a message.
- `lateinit var` for values that can be passed in the constructor.
- Catching `Exception` in a coroutine without rethrowing `CancellationException`. It breaks cancellation.
- Deeply nested scope functions (`let` inside `apply` inside `run`). Use named local variables.
- `object` singletons holding mutable state. Inject a scoped instance instead.

## Check
- `./gradlew detekt` passes with the project config.
- `./gradlew ktlintCheck` (or `ktlint`) reports no style violations.
- Compile with `allWarningsAsErrors = true` in `kotlinOptions` or `compilerOptions`.
