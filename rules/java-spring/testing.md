# Java Spring: testing
Load with rules/java-spring.md when the task touches testing.

## Do
- Use JUnit (5 or 6, per your Boot version) with AssertJ (`assertThat(actual).isEqualTo(expected)`) and Mockito, all included in `spring-boot-starter-test`.
- Unit test services with plain constructors and Mockito mocks; no Spring context needed (`@ExtendWith(MockitoExtension.class)`).
- Use slice tests: `@WebMvcTest(OrderController.class)` with `MockMvc`, `@DataJpaTest` for repositories, `@JsonTest` for serialization.
- Replace beans in slices with `@MockitoBean` (Spring Boot 3.4 or later) or `@MockBean` on older versions.
- Run repository and integration tests against real databases with Testcontainers and `@ServiceConnection` (Spring Boot 3.1 or later).
- Use `@SpringBootTest(webEnvironment = RANDOM_PORT)` with `TestRestTemplate`, `WebTestClient` or `RestClient` for full API tests, and keep them few.
- Test security rules with `spring-security-test`: `@WithMockUser(roles = "ADMIN")` and `.with(jwt())` in MockMvc.
- Use `@ParameterizedTest` with `@CsvSource` or `@MethodSource` for input tables.
- Inject a `Clock` bean and use `Clock.fixed(...)` in tests instead of `LocalDateTime.now()`.
- Stub external HTTP services with WireMock or `MockRestServiceServer`.
- Keep the Spring context cache warm: reuse the same configuration across integration tests and avoid `@DirtiesContext`.
- Measure coverage with JaCoCo and fail the build under a threshold on changed modules.

## Avoid
- `@SpringBootTest` for every test. It loads the whole context; use slices or plain unit tests.
- H2 as a stand-in for PostgreSQL or MySQL. Dialect differences hide bugs; use Testcontainers.
- `Thread.sleep` for async code. Use Awaitility: `await().atMost(5, SECONDS).until(...)`.
- Field injection in production code that forces reflection in tests. Use constructor injection.
- `@DirtiesContext` on many classes. It rebuilds the context and slows the suite.

## Check
- `./mvnw verify` or `./gradlew check` passes.
- `./mvnw jacoco:report` (or `./gradlew jacocoTestReport`) shows changed classes covered.
- Integration tests run in CI with Docker available so Testcontainers starts real services.
