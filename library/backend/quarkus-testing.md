---
name: quarkus-testing
description: Test Quarkus apps with QuarkusTest, REST Assured, Dev Services, mocks, test profiles and native integration tests; use when adding Quarkus tests.
category: backend
triggers: [quarkus test, quarkustest, rest assured, dev services, quarkus integration test, quarkus mock]
agents: [tdd-loop, test-swarm]
---
# Quarkus testing

A Quarkus test suite that boots the app once, uses real dependencies through Dev Services and also verifies the packaged or native build.

## When to use
- Adding endpoint, service or repository tests in Quarkus.
- Setting up CI for JVM and native builds.
- Speeding up slow Quarkus test runs.

## Steps
1. Add `quarkus-junit` (named `quarkus-junit5` before Quarkus 3.31) and `rest-assured` as test dependencies.
2. Endpoint tests with `@QuarkusTest`, which starts the app once and reuses it across test classes with the same profile:
```java
@QuarkusTest
class OrderResourceTest {
    @Test
    void rejectsZeroQuantity() {
        given().contentType("application/json").body("{\"sku\":\"A1\",\"qty\":0}")
          .when().post("/orders")
          .then().statusCode(400);
    }
}
```
3. Use Dev Services: leave the datasource URL unset in the test profile and Quarkus starts a container for the configured DB kind. Use `%test.` properties for test-only config.
4. Unit-test plain classes without Quarkus; boot the app only when CDI, HTTP or DB wiring matters.
5. Mock beans with `@InjectMock` (from `quarkus-junit-mockito`, formerly `quarkus-junit5-mockito`) for `@ApplicationScoped` beans, or define `@Mock` alternative beans in test sources.
6. Isolate DB state: annotate tests with `@TestTransaction` to roll back, or clean tables in `@BeforeEach`.
7. Different config per group with `@TestProfile(MyProfile.class)`; note each new profile restarts the app, so keep profiles few.
8. Security: `@TestSecurity(user = "u", roles = "r")` from `quarkus-test-security`.
9. Packaged or native verification: `@QuarkusIntegrationTest` classes (named `*IT`) run against the built artifact; run `./mvnw verify` or `./mvnw verify -Dnative` in CI.
10. Use continuous testing in dev mode (press `r` in `quarkus dev`) for fast feedback.

## Checks (done when)
- Endpoint tests cover success, validation failure, not found and auth failure.
- No test relies on a manually started database.
- Test profiles are few, so the app boots a small number of times.
- `@QuarkusIntegrationTest` passes on the packaged artifact (and native if shipped).
- Tests are independent of execution order.

## Pitfalls
- Many `@TestProfile` variants causing repeated restarts and slow suites.
- `@InjectMock` on `@Singleton` beans, which cannot be mocked this way; use `@ApplicationScoped`.
- Injecting beans into `@QuarkusIntegrationTest`; it runs out of process, so test only via HTTP.
- Leftover rows between tests when `@TestTransaction` is not used for DB writes.
- Native-only failures found late because native tests never run in CI.
