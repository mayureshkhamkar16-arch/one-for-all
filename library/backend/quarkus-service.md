---
name: quarkus-service
description: Build a Quarkus service with REST, CDI, Panache, config, health and native builds ready for containers; use for cloud-native Java APIs on Quarkus.
category: backend
triggers: [quarkus, quarkus rest, panache, quarkus native, microprofile, cdi, graalvm]
agents: [backend-data-master, devops-master]
---
# Quarkus service

A Quarkus API with fast startup, typed config, validated REST endpoints, Panache persistence and health and metrics wired for containers.

## When to use
- Building Java microservices that need low memory and fast startup.
- Targeting Kubernetes or serverless with JVM or native images.
- Migrating Jakarta EE or Spring code to Quarkus.

## Steps
1. Create with `quarkus create app com.acme:orders --extension='rest-jackson,hibernate-orm-panache,jdbc-postgresql,hibernate-validator,smallrye-health,micrometer-registry-prometheus,flyway'` (or via Maven `io.quarkus.platform:quarkus-maven-plugin:create`).
2. Develop with `quarkus dev` (or `./mvnw quarkus:dev`): live reload, Dev UI and Dev Services, which start a database container automatically when no URL is configured.
3. Endpoints with Quarkus REST (Jakarta REST annotations):
```java
@Path("/orders")
public class OrderResource {
    @Inject OrderService service;
    @POST
    public Response create(@Valid CreateOrder body) {
        return Response.status(201).entity(service.create(body)).build();
    }
}
```
4. Use CDI scopes deliberately: `@ApplicationScoped` for services; avoid `@Singleton` unless you need no client proxy. Constructor or field injection both work; keep beans package-private where possible to avoid reflection.
5. Persistence with Panache: repository pattern (`implements PanacheRepository<Order>`) or active record (`extends PanacheEntity`). Put `@Transactional` on service methods.
6. Schema via Flyway: `quarkus.flyway.migrate-at-start=true` for simple setups, and `quarkus.hibernate-orm.schema-management.strategy=none` (or `validate`; older releases use `database.generation`) outside dev.
7. Config with `@ConfigMapping(prefix = "app") interface AppConfig { ... }`; use profiles (`%dev.`, `%test.`, `%prod.`) in `application.properties` and env vars for secrets.
8. Errors: map domain exceptions with `@ServerExceptionMapper` methods returning a consistent JSON body.
9. Health at `/q/health/live` and `/q/health/ready` with custom `@Readiness` checks; metrics at `/q/metrics`.
10. Outbound calls with the REST Client (`@RegisterRestClient`) plus Fault Tolerance (`@Timeout`, `@Retry`, `@CircuitBreaker`).
11. Blocking vs reactive: Quarkus REST runs blocking signatures on worker threads; use `@Blocking` or `@NonBlocking` only when overriding the default, and never block in reactive (Uni or Multi) code.
12. Build: `./mvnw package` for JVM mode, or `./mvnw package -Dnative` for a native executable; build container images with the container-image extension.

## Checks (done when)
- `quarkus dev` and tests run with Dev Services, no manual DB setup.
- Prod profile disables schema generation and reads secrets from env.
- Health and metrics endpoints respond and are wired to probes.
- Native build (if targeted) passes its integration tests.
- No blocking calls on event loop threads (watch for "blocked thread" warnings).

## Pitfalls
- Reflection-heavy libraries failing in native mode; register classes with `@RegisterForReflection` or pick Quarkus extensions.
- Private injected fields forcing reflection; use package-private.
- Blocking JDBC inside a `Uni` pipeline on the event loop.
- Leaving `database.generation=drop-and-create` from dev in a shared profile.
- Assuming Dev Services run in production; they only run in dev and test.
