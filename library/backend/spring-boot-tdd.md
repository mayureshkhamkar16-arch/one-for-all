---
name: spring-boot-tdd
description: Drive Spring Boot features test-first with JUnit 5, slice tests, MockMvc, Testcontainers and AssertJ; use when adding or fixing Spring behavior.
category: backend
triggers: [spring boot test, junit 5, mockmvc, testcontainers, webmvctest, datajpatest, spring tdd]
agents: [tdd-loop, test-swarm]
---
# Test-driven Spring Boot

Spring features built test-first using the lightest test slice that proves the behavior, with real databases where SQL matters.

## When to use
- Adding endpoints, services or repositories in Spring Boot.
- Speeding up a slow suite that uses `@SpringBootTest` everywhere.
- Reproducing a bug before fixing it.

## Steps
1. Pick the smallest scope that proves the behavior:
   - Plain JUnit 5 unit test for services with fakes or Mockito mocks.
   - `@WebMvcTest(OrderController.class)` with `MockMvc` for HTTP mapping, validation and error shape.
   - `@DataJpaTest` for repository queries.
   - `@SpringBootTest` only for a few end-to-end flows.
2. Write the failing test first, naming it by behavior: `rejectsOrderWhenQuantityIsZero`.
3. Use AssertJ for readable assertions: `assertThat(order.total()).isEqualTo(Money.of(1500, "EUR"));`.
4. MockMvc example:
```java
mvc.perform(post("/orders").contentType(APPLICATION_JSON).content("{\"sku\":\"\",\"qty\":0}"))
   .andExpect(status().isBadRequest())
   .andExpect(jsonPath("$.title").exists());
```
5. Replace beans in slices with `@MockitoBean` (Spring Framework 6.2+, replacing deprecated `@MockBean`).
6. Use Testcontainers for real databases instead of H2 when SQL dialect matters. With Boot 3.1+, annotate the container field `@ServiceConnection` so datasource properties wire automatically, and keep `@AutoConfigureTestDatabase(replace = NONE)` on `@DataJpaTest`.
7. Keep the context cache effective: avoid many different `@MockitoBean` combinations and `@DirtiesContext`, which force context rebuilds.
8. Test security rules with `spring-security-test` (`@WithMockUser`, `jwt()`), covering 401, 403 and 200.
9. Run `./mvnw verify` or `./gradlew test` in CI; split unit (Surefire) and integration (Failsafe, `*IT.java`) if the suite grows.
10. Refactor with the suite green, then add an edge-case test for each bug found in review.

## Checks (done when)
- Every new behavior has a test that failed before the change.
- Controller tests assert status, validation errors and response shape.
- Repository tests run against the same database engine as production.
- Suite time stays stable; context reloads are minimized.
- Security tests cover anonymous, forbidden and allowed cases.

## Pitfalls
- `@SpringBootTest` for every test, making the suite slow and brittle.
- H2 in compatibility mode hiding PostgreSQL or MySQL specific bugs.
- Mocking the class under test or mocking value objects.
- Asserting on log output or private fields instead of observable behavior.
- `@Transactional` on tests hiding lazy-loading and commit-time constraint errors; flush explicitly or test outside a transaction when it matters.
