---
name: quarkus-security
description: Secure Quarkus apps with OIDC or JWT, role checks, permission policies, CORS, CSRF and secret handling; use when adding or reviewing Quarkus security.
category: backend
triggers: [quarkus security, quarkus oidc, smallrye jwt, rolesallowed, quarkus auth, keycloak quarkus]
agents: [security-master, red-team-self]
---
# Quarkus security

A Quarkus service where every endpoint is authenticated by default, tokens are verified by a trusted issuer and authorization is checked per role and per object.

## When to use
- Protecting Quarkus REST APIs with bearer tokens.
- Adding login to a Quarkus web app via OpenID Connect.
- Auditing Quarkus security configuration.

## Steps
1. Bearer token APIs: add `quarkus-oidc` and set `quarkus.oidc.auth-server-url=https://<issuer>/realms/<realm>`, `quarkus.oidc.client-id=<client>`, `quarkus.oidc.application-type=service`. The extension validates signature, expiry and issuer.
2. Check audience with `quarkus.oidc.token.audience=<expected-aud>`.
3. For self-issued JWTs use `quarkus-smallrye-jwt` with `mp.jwt.verify.publickey.location` and `mp.jwt.verify.issuer`; never verify with a shared secret committed to the repo.
4. Deny by default: `quarkus.security.jaxrs.deny-unannotated-endpoints=true`, then annotate resources with `@RolesAllowed("orders-write")`, `@Authenticated` or `@PermitAll`.
5. Path policies for broad rules:
```properties
quarkus.http.auth.permission.public.paths=/q/health/*
quarkus.http.auth.permission.public.policy=permit
quarkus.http.auth.permission.api.paths=/api/*
quarkus.http.auth.permission.api.policy=authenticated
```
6. Map roles from token claims with `quarkus.oidc.roles.role-claim-path` when roles are not in the default claim.
7. Object-level checks: inject `SecurityIdentity` and filter by its principal name or tenant in queries; for reusable rules use `@PermissionsAllowed` with custom permission checkers.
8. Web apps with OIDC code flow (`application-type=web-app`): keep session cookies `Secure`, and add the `quarkus-rest-csrf` extension for form posts.
9. CORS: `quarkus.http.cors.enabled=true` with exact `quarkus.http.cors.origins`; never wildcard with credentials.
10. Secrets via env vars or a config source extension (Vault, Kubernetes secrets); keep only placeholders such as `${DB_PASSWORD}` in `application.properties`.
11. Test with `quarkus-test-security`: `@TestSecurity(user = "alice", roles = "orders-write")`, and with the OIDC Dev Services or `quarkus-test-oidc-server` for token flows.

## Checks (done when)
- Unannotated endpoints are denied, verified by a test calling one anonymously.
- Tokens with wrong audience, issuer or expiry are rejected in tests.
- Each protected endpoint has tests for anonymous, wrong role and right role.
- No secrets appear in `application.properties` or the image.
- CORS origins are an explicit list.

## Pitfalls
- Forgetting `deny-unannotated-endpoints`, leaving new resources open by default.
- Accepting tokens from any realm because audience is not checked.
- `@RolesAllowed` on a CDI bean method called from the same bean, which skips interception.
- Logging tokens or `Authorization` headers at debug level.
- Exposing Dev UI or `/q/*` management paths publicly; they are dev only by default, keep it that way.
