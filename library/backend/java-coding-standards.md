---
name: java-coding-standards
description: Apply modern Java 21+ coding standards with records, sealed types, null safety, immutability and static analysis; use when writing or reviewing Java.
category: backend
triggers: [java, java style, java 21, records, java review, checkstyle, spotbugs, clean java]
agents: [language-reviewer, code-review-jury]
---
# Java coding standards

Java code that uses modern language features, is immutable by default, handles nulls and errors deliberately and passes automated checks.

## When to use
- Writing new Java services or libraries on Java 17 or 21+.
- Reviewing Java pull requests.
- Modernizing older Java 8 era code.

## Steps
1. Target an LTS release (21 or 25) in the build: Maven `maven.compiler.release` or Gradle `java { toolchain { languageVersion = JavaLanguageVersion.of(21) } }`.
2. Enforce format and checks in CI: a formatter plugin (Spotless with google-java-format or Palantir), Checkstyle or PMD for style, SpotBugs or Error Prone for bug patterns.
3. Use `record` for immutable data carriers and validate in the compact constructor:
```java
public record Money(long amountMinor, String currency) {
    public Money {
        Objects.requireNonNull(currency);
        if (amountMinor < 0) throw new IllegalArgumentException("negative");
    }
}
```
4. Model closed hierarchies with `sealed interface ... permits ...` and handle them with pattern-matching `switch`, letting the compiler check exhaustiveness.
5. Make fields `private final`; return unmodifiable collections (`List.copyOf`, `Map.copyOf`). Avoid setters on domain objects.
6. Nulls: never return null collections; return `Optional<T>` from lookups, not from fields or parameters. Annotate with JSpecify `@Nullable` where null is allowed and run NullAway.
7. Exceptions: throw specific unchecked domain exceptions; catch only what you can handle; always keep the cause (`new OrderException("msg", e)`). Never swallow `InterruptedException`; restore the flag with `Thread.currentThread().interrupt()`.
8. Use `try-with-resources` for every `AutoCloseable`.
9. Use `java.time` (`Instant`, `LocalDate`, `ZoneId`) only; store `Instant` in UTC. Use `BigDecimal` or integer minor units for money.
10. Concurrency: prefer virtual threads (`Executors.newVirtualThreadPerTaskExecutor()`) for blocking I/O on Java 21+, and `java.util.concurrent` types over manual `synchronized` and `wait`.
11. Log with SLF4J placeholders: `log.info("order {} paid", id)`; never log secrets or full payloads.

## Checks (done when)
- Build fails on formatter, Checkstyle or SpotBugs violations.
- No raw types, no `catch (Exception e) {}` blocks, no `printStackTrace`.
- Domain value types are records or immutable classes.
- Public APIs never return null collections.
- Tests pass on the target LTS JDK in CI.

## Pitfalls
- Using `Optional` as a field or parameter type, adding allocations and confusion.
- `equals` without `hashCode`, breaking hash maps; records generate both.
- `double` for money, causing rounding errors.
- Pinning virtual threads with long `synchronized` blocks around I/O on older JDKs; prefer `ReentrantLock` there.
- `SimpleDateFormat` shared across threads; use `DateTimeFormatter`, which is thread-safe.
