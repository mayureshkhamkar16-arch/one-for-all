---
name: owasp-api-audit
description: Audits a REST or GraphQL API against the OWASP API Security Top 10 (2023) with two-account tests, and outputs ranked findings and fixes.
category: security
triggers: [api security audit, owasp api top 10, bola, idor, graphql security, rest api security, test api authorization, api pentest]
agents: [security-master, api-contract, backend-data-master]
---
# OWASP API Security Top 10 audit

A tested report of every API endpoint against the OWASP API Security Top 10 (2023), focused on object and function level authorization, run only on APIs you own or are authorized to test.

## When to use
- Before exposing an API to partners, mobile apps or the public.
- After adding new endpoints, roles or multi-tenant features.
- When an OpenAPI or GraphQL schema exists and you want systematic coverage.
- After a report of one user seeing another user's data.

## Steps
1. Build the inventory: export the OpenAPI spec or GraphQL schema, plus routes from the code (`grep` the router files). Diff the two; undocumented routes are API9 findings.
2. Prepare test identities: user A and user B in tenant 1, user C in tenant 2, and one admin. Store tokens as env vars, never in the report.
3. Test each category:
   - API1 Broken Object Level Authorization: request user A's object ids with user B's and C's tokens on GET, PUT, PATCH, DELETE. Expect 403 or 404.
   - API2 Broken Authentication: expired, tampered and `alg: none` JWTs rejected; token lifetime and refresh rotation; login rate limits.
   - API3 Broken Object Property Level Authorization: send extra fields (`role`, `isAdmin`, `ownerId`, `price`) in writes; check responses for fields the caller should not see.
   - API4 Unrestricted Resource Consumption: page size caps, upload limits, GraphQL depth and cost limits, timeouts.
   - API5 Broken Function Level Authorization: call admin and internal routes with a normal token, try other HTTP methods.
   - API6 Unrestricted Access to Sensitive Business Flows: automation on signup, checkout, voting or referral flows.
   - API7 Server Side Request Forgery: any parameter that takes a URL or host.
   - API8 Security Misconfiguration: CORS, verbose errors, debug endpoints, missing TLS.
   - API9 Improper Inventory Management: old versions (`/v1`) still live with weaker checks, staging hosts exposed.
   - API10 Unsafe Consumption of APIs: third-party responses validated, timeouts and TLS checked on outbound calls.
4. Automate the BOLA matrix as tests so it runs in CI:
   ```ts
   for (const route of objectRoutes) {
     const res = await call(route, ownerAObjectId, tokenB);
     expect([403, 404]).toContain(res.status);
   }
   ```
5. Write findings with endpoint, method, identity used, request, response, impact and fix.

## Checks (done when)
- Every route in code and spec appears in the inventory with an owner.
- The cross-user and cross-tenant matrix ran for every object route and method.
- Mass assignment was tested on every write endpoint.
- Rate and size limits are documented per endpoint and verified.
- Authorization tests run in CI on each pull request.

## Pitfalls
- Testing only GET: BOLA often hides in PATCH or DELETE handlers that skip the owner check.
- Accepting 200 with an empty body as "blocked"; check that no write happened.
- Checking authorization in a gateway only, while internal services trust any caller.
- Ignoring GraphQL nested resolvers: authorize at each resolver, not just the top query.
- Leaving deprecated API versions running without the newer checks.
