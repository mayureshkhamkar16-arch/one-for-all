---
name: spring-security
description: Configure Spring Security 6 with a SecurityFilterChain, JWT or session auth, method security, CORS and CSRF correctly; use when securing Spring apps.
category: backend
triggers: [spring security, jwt spring, oauth2 resource server, securityfilterchain, method security, csrf spring, cors spring]
agents: [security-master, red-team-self]
---
# Spring Security configuration

A Spring Boot app where every endpoint has an explicit access rule, tokens are verified properly and authorization is enforced down to the object level.

## When to use
- Adding authentication to a Spring Boot 3 or 4 API or web app.
- Migrating from `WebSecurityConfigurerAdapter` (removed) to the component-based config.
- Reviewing access control after a security finding.

## Steps
1. Declare a `SecurityFilterChain` bean; deny by default and open only what is public:
```java
@Bean
SecurityFilterChain api(HttpSecurity http) throws Exception {
    http.authorizeHttpRequests(a -> a
            .requestMatchers("/actuator/health/**", "/public/**").permitAll()
            .requestMatchers(HttpMethod.DELETE, "/admin/**").hasRole("ADMIN")
            .anyRequest().authenticated())
        .oauth2ResourceServer(o -> o.jwt(Customizer.withDefaults()))
        .sessionManagement(s -> s.sessionCreationPolicy(SessionCreationPolicy.STATELESS))
        .csrf(c -> c.disable()); // only because this API is stateless bearer-token
    return http.build();
}
```
2. For JWT APIs use `spring-boot-starter-oauth2-resource-server` and set `spring.security.oauth2.resourceserver.jwt.issuer-uri`; Spring validates signature, `exp` and issuer. Add an audience validator for `aud`.
3. Map token claims to authorities with a `JwtAuthenticationConverter` (for example scopes to `SCOPE_x`, a roles claim to `ROLE_x`).
4. For browser apps with sessions keep CSRF enabled, use `SameSite=Lax` cookies and log in via form or OAuth2 login.
5. Enable `@EnableMethodSecurity` and guard services with `@PreAuthorize("hasAuthority('SCOPE_orders:write')")`. Enforce ownership in queries or with a custom bean in the expression.
6. Passwords: `PasswordEncoderFactories.createDelegatingPasswordEncoder()` (bcrypt default) or Argon2; never store plain or reversible passwords.
7. CORS: define a `CorsConfigurationSource` with exact origins, methods and headers; enable with `http.cors(Customizer.withDefaults())`.
8. Return 401 for unauthenticated and 403 for forbidden with no stack traces; customize `AuthenticationEntryPoint` and `AccessDeniedHandler` for problem JSON.
9. Test with `spring-security-test`: `@WithMockUser`, `jwt()` request post processor in MockMvc, and assert 401 and 403 paths for each protected route.
10. Lock down Actuator with its own chain or a separate management port.

## Checks (done when)
- Each route group has a test for anonymous, wrong role and correct role.
- Tokens with wrong issuer, audience, expired time or bad signature are rejected.
- No `permitAll()` on routes that read or write private data.
- CSRF is enabled for any cookie-authenticated endpoint.
- Object-level checks prevent user A from reading user B's records by ID.

## Pitfalls
- Disabling CSRF on a session-cookie app because "it is an API".
- Ordering matchers wrongly: rules match first wins, so place specific `requestMatchers` before broad ones and `anyRequest()` last.
- Trusting roles sent in request bodies or headers instead of verified token claims.
- `@PreAuthorize` on private methods or self-invoked calls, where proxies do not apply.
- Logging full JWTs in debug logs; they are bearer credentials.
