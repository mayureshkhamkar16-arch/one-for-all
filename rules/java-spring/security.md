# Java Spring: security
Load with rules/java-spring.md when the task touches security.

## Do
- Configure Spring Security with a `SecurityFilterChain` bean and the lambda DSL; deny by default with `.anyRequest().authenticated()` last.
- Use method security with `@EnableMethodSecurity` and `@PreAuthorize("hasRole('ADMIN')")` or ownership checks such as `@PreAuthorize("#id == authentication.name")`.
- Hash passwords with `PasswordEncoderFactories.createDelegatingPasswordEncoder()` (bcrypt default) or `Argon2PasswordEncoder`.
- For stateless JWT APIs use `oauth2ResourceServer(o -> o.jwt(Customizer.withDefaults()))` and set `spring.security.oauth2.resourceserver.jwt.issuer-uri`.
- Keep CSRF on for cookie sessions; disable it only for stateless token APIs with `SessionCreationPolicy.STATELESS`.
- Validate input with Jakarta Bean Validation: `@Valid @RequestBody CreateUserRequest req` and constraints like `@NotBlank`, `@Size(max = 100)`, `@Email`.
- Use Spring Data repositories, JPQL with named parameters (`:email`) or `JdbcTemplate` with `?` placeholders.
- Bind request bodies to dedicated DTOs or records, never directly to JPA entities.
- Configure CORS with exact origins in a `CorsConfigurationSource` bean.
- Expose only `health` and `info` Actuator endpoints publicly: `management.endpoints.web.exposure.include=health,info`, and secure the rest.
- Keep secrets in environment variables, Spring Cloud Config with encryption, or Vault; never in committed `application.yml`.
- Return `ProblemDetail` responses (Spring 6) and set `server.error.include-stacktrace=never`.

## Avoid
- `permitAll()` on `/**` while "adding security later". Start locked and open specific routes.
- String-concatenated JPQL or native SQL (`"... WHERE name = '" + name + "'"`). Use parameters.
- Exposing `/actuator/env`, `/actuator/heapdump` or `/actuator/*` publicly. They leak secrets.
- Java native serialization (`ObjectInputStream`) of untrusted data. Use JSON with explicit types.
- Jackson default typing (`activateDefaultTyping`) on untrusted input. Use concrete DTO types.
- Logging full request bodies or `Authorization` headers. Mask sensitive fields.

## Check
- `./mvnw org.owasp:dependency-check-maven:check` or `./gradlew dependencyCheckAnalyze` reports no high CVEs.
- A `@WebMvcTest` with `@WithMockUser` and an unauthenticated case proves 401 and 403 for protected endpoints.
- `curl -s localhost:8080/actuator` lists only the intended endpoints.
