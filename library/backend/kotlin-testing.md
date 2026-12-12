---
name: kotlin-testing
description: Test Kotlin code with JUnit 5 or Kotest, MockK, coroutine test utilities and Testcontainers; use when adding or fixing tests in Kotlin projects.
category: backend
triggers: [kotlin test, kotest, mockk, junit kotlin, runtest, kotlin tdd, coroutine test]
agents: [tdd-loop, test-swarm]
---
# Kotlin testing

Readable Kotlin tests that cover suspend code deterministically, mock only at boundaries and run against real infrastructure where it matters.

## When to use
- Adding tests to Kotlin services (Ktor, Spring, plain JVM).
- Testing coroutines and Flows.
- Replacing Java-style Mockito tests with Kotlin-native tools.

## Steps
1. Pick one runner per project: JUnit 5 with `kotlin-test`, or Kotest specs (`FunSpec`, `BehaviorSpec`). Use `useJUnitPlatform()` in Gradle.
2. Name tests by behavior with backticks: ``fun `declines payment when card expired`()``.
3. Assertions: `kotlin.test` (`assertEquals`, `assertFailsWith<IllegalArgumentException> { }`) or Kotest matchers (`result shouldBe expected`).
4. Mock with MockK at boundaries only: `val repo = mockk<OrderRepo>()`, `every { repo.find(1) } returns order`, `coEvery` and `coVerify` for suspend functions. Prefer simple fakes for repositories.
5. Test coroutines with `runTest { }` from `kotlinx-coroutines-test`; it skips `delay` with virtual time. Inject a `TestDispatcher` (`StandardTestDispatcher(testScheduler)`) into classes that take a dispatcher, and call `advanceUntilIdle()`.
6. Test Flows by collecting into a list (`flow.take(3).toList()`) or with the Turbine library (`flow.test { awaitItem() shouldBe 1 }`).
7. Data-driven cases: JUnit `@ParameterizedTest` with `@MethodSource`, or Kotest `withData(...)`.
8. Property tests with Kotest property testing (`checkAll<String> { s -> decode(encode(s)) shouldBe s }`).
9. Integration: Testcontainers for databases and brokers; for Ktor use `testApplication`, for Spring use slice tests.
10. Run `./gradlew test` with `--continue` in CI and publish JUnit XML reports; enable Kover for coverage if the team tracks it.

## Checks (done when)
- Every new behavior has a failing-then-passing test.
- Suspend functions are tested with `runTest` and never with `runBlocking` plus real delays.
- Mocks are limited to external boundaries; no mocking of data classes.
- Integration tests use the production database engine.
- Suite is stable across three consecutive runs.

## Pitfalls
- Using `every` instead of `coEvery` for suspend functions, causing confusing failures.
- Hard-coding `Dispatchers.IO` in classes, making virtual time impossible; inject dispatchers.
- Relaxed mocks (`mockk(relaxed = true)`) hiding missing stubs and wrong calls.
- Sharing mutable state between Kotest tests through spec-level properties; reset per test or use isolation modes.
- Asserting on `toString()` of data classes instead of fields.
