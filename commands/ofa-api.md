---
description: Design or review an API contract before code: one error format, validation at the boundary, additive changes, pagination, typed input and output, atomic idempotency keys.
---

Run the `api-contract` agent on `$ARGUMENTS` (an endpoint or feature to design, or an existing API path to review).

1. Contract first: resources, methods, request and response types, status codes, error body (RFC 9457 problem details).
2. Write it as an OpenAPI document (or the stack's typed equivalent) next to the code.
3. Check: pagination, filtering, idempotency keys claimed atomically, versioning, rate-limit headers, auth on every route.
4. For changes to a live API: additive only, or a deprecation plan (`/ofa-deprecate`).
5. Contract tests that fail on breaking changes; report the contract and every breaking-change risk.
