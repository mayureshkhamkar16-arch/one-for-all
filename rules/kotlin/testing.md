# Kotlin: testing
Load with rules/kotlin.md when the task touches testing.

## Do
- Use JUnit 5 or `kotlin.test`, or Kotest when you want spec styles and property tests.
- Use readable names with backticks: ``fun `returns 404 when order is missing`()``.
- Mock with MockK (`mockk<Repo>()`, `every { ... } returns ...`, `coEvery` for suspend functions) and prefer fakes for simple interfaces.
- Test coroutines with `runTest` from `kotlinx-coroutines-test`; it skips `delay` with virtual time.
- Inject `CoroutineDispatcher` into classes and pass a `StandardTestDispatcher` in tests; set `Dispatchers.setMain` for Android ViewModels.
- Test Flows with Turbine: `flow.test { assertEquals(x, awaitItem()); awaitComplete() }`.
- Test Ktor routes with `testApplication { client.get("/health") }`.
- In Spring Boot use `@WebMvcTest` or `@DataJpaTest` slices and `springmockk` with `@MockkBean`.
- Run database tests against real engines with Testcontainers.
- Use property-based tests (Kotest `checkAll`) for parsers and pure functions.
- On Android, run JVM unit tests for logic, Robolectric for framework classes, and Compose UI tests with `createComposeRule()` for screens.
- Measure coverage with Kover (`./gradlew koverHtmlReport`) or JaCoCo.

## Avoid
- `Thread.sleep` or real `delay` in tests. Use `runTest` and `advanceUntilIdle()`.
- `GlobalScope` in production code, which tests cannot control. Inject a `CoroutineScope`.
- Mocking data classes or value objects. Construct real instances.
- Relaxed mocks (`mockk(relaxed = true)`) everywhere. They hide missing stubs; use them only for unimportant collaborators.
- Android instrumented tests for logic that can run on the JVM. They are slow; keep them for device behavior.

## Check
- `./gradlew test` passes (and `./gradlew connectedAndroidTest` for instrumented tests on Android).
- `./gradlew koverVerify` passes with the configured minimum coverage.
- `./gradlew test --rerun-tasks` passes twice in a row, showing no flaky tests.
