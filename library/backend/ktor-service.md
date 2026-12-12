---
name: ktor-service
description: Build a production Ktor server with plugins for routing, serialization, auth, validation, errors and graceful shutdown; use for Kotlin HTTP APIs.
category: backend
triggers: [ktor, ktor server, kotlin api, kotlin http, ktor routing, ktor auth, kotlinx serialization]
agents: [backend-data-master, api-contract, security-master]
---
# Ktor service

A Ktor HTTP API composed from plugins, with typed JSON, authenticated routes, consistent errors and health endpoints.

## When to use
- Building a lightweight Kotlin HTTP API or microservice.
- Adding auth, validation or error handling to an existing Ktor app.
- Preparing a Ktor app for containers and production.

## Steps
1. Start with the Ktor project generator or Gradle plugin `io.ktor.plugin`; choose the Netty or CIO engine and configure via `application.conf` or `application.yaml` with env substitution.
2. Structure with module functions: `fun Application.module() { configureSerialization(); configureAuth(); configureRouting() }`. Group routes by feature in `Route` extension functions.
3. Serialization: install `ContentNegotiation` with `json(Json { ignoreUnknownKeys = false; explicitNulls = false })` and annotate DTOs with `@Serializable`.
4. Validation: install `RequestValidation` and register `validate<CreateOrder> { if (it.qty <= 0) ValidationResult.Invalid("qty must be positive") else ValidationResult.Valid }`.
5. Errors: install `StatusPages` and map exceptions to statuses with one JSON shape:
```kotlin
install(StatusPages) {
    exception<RequestValidationException> { call, e -> call.respond(HttpStatusCode.BadRequest, Problem("invalid", e.reasons)) }
    exception<NotFound> { call, _ -> call.respond(HttpStatusCode.NotFound, Problem("not_found")) }
    exception<Throwable> { call, e -> log.error("unhandled", e); call.respond(HttpStatusCode.InternalServerError, Problem("internal")) }
}
```
6. Auth: install `Authentication` with `jwt("api") { verifier(...); validate { cred -> if (cred.payload.audience.contains(aud)) JWTPrincipal(cred.payload) else null } }` and wrap routes in `authenticate("api") { }`. Check object ownership in handlers.
7. Add `CallLogging` with an MDC call id (`CallId` plugin), `DefaultHeaders`, `CORS` with explicit hosts, and request body size limits at the proxy or engine.
8. Database calls are blocking with JDBC: wrap them in `withContext(Dispatchers.IO)` or use Exposed's suspended transactions; use a HikariCP pool.
9. Health: `/healthz` returns 200; `/readyz` checks DB connectivity. Export metrics with the `MicrometerMetrics` plugin.
10. Graceful shutdown: the engine handles SIGTERM via its shutdown hook; set grace and timeout periods (`shutdownGracePeriod`, `shutdownTimeout` for embedded servers) so in-flight calls finish.
11. Test with `testApplication { client.post("/orders") { ... } }` from `ktor-server-test-host`.
12. Package with `./gradlew buildFatJar` or the Ktor Docker task; run as non-root.

## Checks (done when)
- All protected routes sit inside `authenticate` blocks and have 401 tests.
- Validation errors return 400 with a stable JSON body.
- No blocking calls on the engine threads without a dispatcher switch.
- Unhandled exceptions return a generic 500 and are logged with call id.
- `testApplication` tests cover happy path, invalid input and auth failure.

## Pitfalls
- Forgetting to verify JWT audience and issuer, accepting tokens for other services.
- Returning exception messages to clients from `StatusPages`.
- `CORS` with `anyHost()` in production.
- Mixing kotlinx.serialization and Jackson in one app, causing confusing mismatches.
- Running JDBC directly in route handlers and starving the event loop.
