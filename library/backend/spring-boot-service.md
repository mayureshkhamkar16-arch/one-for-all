---
name: spring-boot-service
description: Build a production Spring Boot 3 or 4 service with layered design, validation, data access, error handling, config and observability; use for Java APIs.
category: backend
triggers: [spring boot, spring, java api, spring rest, spring data, actuator, spring boot 3]
agents: [backend-data-master, api-contract, observability-watchdog]
---
# Spring Boot service

A Spring Boot 3 or 4 API with constructor injection, validated DTOs, transactional services, consistent errors and production-ready Actuator endpoints.

## When to use
- Starting a Java or Kotlin REST service on Spring Boot 3.x or 4.x.
- Cleaning up a Spring app with field injection and leaky entities.
- Preparing a Spring service for production.

## Steps
1. Generate with Spring Initializr: Web, Validation, Data JPA (or JDBC), Actuator, Flyway, and the DB driver. Use Java 21.
2. Package by feature: `orders/OrderController`, `orders/OrderService`, `orders/OrderRepository`, `orders/dto/`. Controllers never touch repositories directly.
3. Use constructor injection only (single constructor, `final` fields); no `@Autowired` on fields.
4. Use records as request and response DTOs with Bean Validation, and never expose JPA entities in the API:
```java
public record CreateOrder(@NotBlank String sku, @Positive int qty) {}

@PostMapping("/orders")
ResponseEntity<OrderView> create(@Valid @RequestBody CreateOrder body) { ... }
```
5. Put `@Transactional` on service methods (not controllers); use `@Transactional(readOnly = true)` for reads.
6. Handle errors in one `@RestControllerAdvice` returning `ProblemDetail` (RFC 9457); set `spring.mvc.problemdetails.enabled=true` for framework errors.
7. Manage schema with Flyway (`src/main/resources/db/migration/V1__init.sql`) and set `spring.jpa.hibernate.ddl-auto=validate` in all non-local profiles.
8. Typed config with `@ConfigurationProperties(prefix = "app")` records plus `@Validated`; secrets from env or a secret manager, never in `application.yml`.
9. Actuator: expose only `health,info,prometheus` via `management.endpoints.web.exposure.include`; enable liveness and readiness probes with `management.endpoint.health.probes.enabled=true`.
10. Enable graceful shutdown: `server.shutdown=graceful` and `spring.lifecycle.timeout-per-shutdown-phase=30s`.
11. On Java 21 consider `spring.threads.virtual.enabled=true` for blocking I/O workloads, then load test.
12. Use `RestClient` (sync) or `WebClient` (reactive) with explicit connect and read timeouts for outbound calls.

## Checks (done when)
- No field injection and no entity classes in controller signatures.
- Invalid input returns 400 problem details with field errors.
- `ddl-auto` is `validate` or `none` outside local; Flyway migrations run on boot or as a job.
- Only intended Actuator endpoints are reachable, and the management port is not public.
- Graceful shutdown drains requests on SIGTERM.

## Pitfalls
- Calling a `@Transactional` method from the same class; the proxy is bypassed and no transaction starts.
- Open Session in View (`spring.jpa.open-in-view`, on by default) hiding lazy-loading queries in controllers; set it to `false`.
- Exposing `/actuator/env` or `/actuator/heapdump` publicly, leaking secrets.
- Catching exceptions in controllers and returning 200 with an error body.
- Huge `application.yml` per environment; use profiles plus env overrides.
