# Java Spring: patterns
Load with rules/java-spring.md when the task touches patterns.

## Do
- Use constructor injection with `final` fields; a single constructor needs no `@Autowired`.
- Layer the code: `@RestController` for HTTP, `@Service` for business rules, repositories for persistence.
- Use Java records for DTOs, requests and responses, and map entities to DTOs explicitly (MapStruct or hand-written mappers).
- Bind configuration with `@ConfigurationProperties` records and `@Validated`, instead of scattered `@Value`.
- Put `@Transactional` on service methods, use `@Transactional(readOnly = true)` for reads, and keep transactions short.
- Handle errors in one `@RestControllerAdvice` that maps exceptions to `ProblemDetail`.
- Use `Optional` as a return type for maybe-missing results, never as a field or parameter.
- Use `RestClient` (Spring 6.1) or `WebClient` for HTTP calls, built once as a bean with timeouts.
- Manage schema with Flyway or Liquibase migrations and set `spring.jpa.hibernate.ddl-auto=validate`.
- Use profiles (`application-prod.yml`) for environment differences and environment variables for secrets.
- Publish domain events with `ApplicationEventPublisher` and `@TransactionalEventListener` for after-commit side effects.
- Organize packages by feature (`order`, `billing`) rather than by layer only.

## Avoid
- Field injection with `@Autowired` on fields. It hides dependencies and hurts testing.
- Returning JPA entities from controllers. Lazy loading and internal fields leak; return DTOs.
- Calling a `@Transactional` method from the same class. The proxy is bypassed; move it to another bean.
- `ddl-auto=update` in production. Use versioned migrations.
- Catching `Exception` in controllers. Let the advice map it.

## Check
- `./mvnw verify` passes with Checkstyle, SpotBugs or Error Prone enabled.
- The application starts with `spring.jpa.hibernate.ddl-auto=validate` against a migrated database.
- ArchUnit tests assert that controllers do not access repositories directly.
