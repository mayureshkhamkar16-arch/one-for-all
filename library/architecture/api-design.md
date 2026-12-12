---
name: api-design
description: Designs HTTP APIs contract-first with consistent resources, errors, pagination and versioning; use before building or changing a public or internal API.
category: architecture
triggers: [api design, rest api, openapi, endpoint design, api contract, pagination, api versioning, error format, http api]
agents: [api-contract, backend-data-master, spec-writer]
---
# Design an HTTP API contract first

You end with a reviewed OpenAPI document that clients and servers both build against, with predictable naming, errors, pagination and an evolution policy.

## When to use
- A new service or endpoint group is about to be built.
- Several clients (web, mobile, partners) will call the same API.
- An existing API has inconsistent errors, naming or paging and needs a standard.
- You need to change an API without breaking current consumers.

## Steps
1. List the consumers and their top tasks. Model resources as nouns (`/orders`, `/orders/{orderId}/items`), not actions. Use verbs only for true commands (`POST /orders/{id}/cancel`).
2. Write the contract in OpenAPI 3.1 before code. Keep one file per API, with shared `components/schemas` for reused shapes.
3. Fix conventions once and apply them everywhere:
   - JSON field case: pick one (`camelCase` or `snake_case`).
   - IDs: opaque strings, never sequential integers exposed to partners.
   - Timestamps: RFC 3339 in UTC (`2026-03-01T10:00:00Z`).
   - Money: integer minor units plus an ISO 4217 currency code.
4. Map methods to semantics: `GET` safe, `PUT` and `DELETE` idempotent, `POST` creates or commands, `PATCH` partial update. Accept an `Idempotency-Key` header on non-idempotent `POST`.
5. Use one error shape for every failure, RFC 9457 problem details (`application/problem+json`):
   ```json
   {"type":"https://example.com/errors/insufficient-stock","title":"Insufficient stock","status":409,"detail":"SKU A12 has 0 left","instance":"/orders/abc"}
   ```
   Use 400 for malformed input, 422 for valid JSON that fails rules, 401 vs 403 correctly, 404 for unknown or not-visible, 409 for state conflicts, 429 with `Retry-After`.
6. Paginate every list from day one. Prefer cursor pagination (`?limit=50&cursor=<opaque>`) returning `nextCursor`; cap `limit` (for example 100). Offset paging only for small, stable admin lists.
7. Define filtering and sorting explicitly (`?status=paid&sort=-createdAt`) and document allowed fields; reject unknown ones with 400.
8. Choose an evolution policy: additive changes only within a version, a new major (`/v2` or a media type version) for breaking changes, and a deprecation window announced with the `Deprecation` and `Sunset` headers.
9. Lint and diff in CI: `npx @stoplight/spectral-cli lint openapi.yaml` for style rules and `oasdiff breaking base.yaml head.yaml` to block accidental breaking changes.
10. Generate server stubs or validators and client SDKs from the contract, and add contract tests that run against the real server.

## Checks (done when)
- The OpenAPI file validates and passes the lint ruleset with zero errors.
- Every list endpoint has a capped page size and a documented cursor.
- Every non-2xx response uses the problem details shape.
- Non-idempotent creates accept an idempotency key and replay the first result.
- CI fails on a breaking diff against the last released contract.
- At least one consumer has reviewed the contract before implementation started.

## Pitfalls
- Leaking database columns straight into responses: design the resource shape for clients, map in code.
- Returning 200 with an error body: clients and caches then treat failures as success.
- Adding a required request field in a minor change: it breaks old clients, make it optional with a default.
- Unbounded list endpoints that work in testing and time out in production: cap and paginate from the start.
- Using 404 and 403 inconsistently and leaking existence of other tenants' resources: return 404 for anything the caller may not see.
