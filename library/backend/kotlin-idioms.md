---
name: kotlin-idioms
description: Write idiomatic Kotlin with null safety, data and sealed classes, extension functions and clean error handling; use when writing or reviewing Kotlin.
category: backend
triggers: [kotlin, kotlin idioms, null safety, sealed class, data class, ktlint, detekt, kotlin review]
agents: [language-reviewer, code-review-jury]
---
# Idiomatic Kotlin

Kotlin code that uses the type system for null safety and state modeling, stays concise without being clever, and passes static analysis.

## When to use
- Writing Kotlin services, libraries or Android shared code.
- Reviewing Kotlin pull requests.
- Converting Java code to Kotlin and cleaning up the result.

## Steps
1. Run `ktlint` (or the ktlint Gradle plugin) for format and `detekt` for code smells in CI; fail the build on new issues.
2. Prefer `val` over `var` and read-only collection types (`List`, `Map`) in APIs; use mutable ones only locally.
3. Use `data class` for values, `@JvmInline value class UserId(val raw: Long)` for typed ids, and `sealed interface` for closed result or state types; `when` over them is exhaustive.
```kotlin
sealed interface PayResult {
    data class Ok(val txId: String) : PayResult
    data class Declined(val reason: String) : PayResult
}
```
4. Handle nulls explicitly: `?.`, `?:` and `let`; avoid `!!` except in tests. Use `requireNotNull(x) { "why" }` and `require(cond)` for argument checks, `check` for state.
5. Use extension functions to add focused helpers, kept close to their use; do not hide heavy logic in extensions on common types like `String`.
6. Use scope functions with intent: `apply` to configure, `also` for side effects, `let` for null-safe transforms, `run` for scoped computation. Avoid nesting them.
7. Errors: throw exceptions for bugs and unexpected failures; return sealed types or `Result` for expected business outcomes. Never catch `CancellationException` without rethrowing in coroutine code.
8. Use named and default arguments instead of overload explosions and builders.
9. For Java interop add `@JvmStatic`, `@JvmOverloads` and `@Throws` where Java callers need them, and annotate Java APIs with nullability so Kotlin sees non-platform types.
10. Prefer `Sequence` for long lazy chains and collection operations for small lists; do not convert by habit.
11. Keep top-level functions in files named after what they hold; use `internal` to hide module internals.

## Checks (done when)
- `ktlint` and `detekt` pass with no new baseline entries.
- No `!!` in production code without a justifying comment.
- `when` over sealed types has no `else` branch, so new cases fail to compile.
- Public API uses read-only collections.
- Java callers compile against the Kotlin API where interop is required.

## Pitfalls
- Platform types from Java treated as non-null, causing NPEs far from the source.
- `data class` with mutable `var` properties used as map keys.
- `lateinit` used to dodge constructor design; inject through the constructor.
- Overusing scope functions until `it` and `this` become unreadable.
- `runCatching` around suspend code swallowing `CancellationException`.
