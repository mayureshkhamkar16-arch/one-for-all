---
name: api-testing
description: Tests HTTP APIs at the integration level for status codes, schemas, auth, validation, errors, pagination and idempotency, using real dependencies.
category: quality
triggers: [api testing, test endpoints, integration test api, rest api test, http tests, supertest, api auth test, endpoint tests]
agents: [api-contract, test-swarm, backend-data-master]
---
# API testing

Every endpoint has automated tests that call it over HTTP with real routing, middleware and a real test database, covering success, validation, auth and error responses.

## When to use
- Building or changing REST or GraphQL endpoints.
- Unit tests pass but requests fail due to routing, middleware, serialization or auth.
- Hardening an API before exposing it to partners or mobile apps.
- Adding regression tests for an API bug.

## Steps
1. Run tests against the app in-process or a local instance, with real database and cache in containers (Testcontainers or `docker compose`). Mock only third-party services.
2. Use an HTTP-level client: supertest (Node), `httpx` or the framework test client (Python), `net/http/httptest` (Go), REST Assured (Java).
3. Per endpoint, cover this matrix:
   - Success: correct status (200, 201, 204), body shape, headers such as `Location` and `Content-Type`.
   - Validation: missing fields, wrong types, out-of-range values, oversized payloads give 400 or 422 with a useful error body.
   - Authentication: no token and expired token give 401.
   - Authorization: valid user accessing another user's or tenant's resource gives 403 or 404. This catches broken object level authorization.
   - Not found and conflict: 404 for missing IDs, 409 for duplicates or version conflicts.
   - Side effects: database row created or changed, event published, email queued.
4. Validate response bodies against the API schema (OpenAPI) in tests so code and contract cannot drift.
5. Test pagination: first page, last page, empty result, page size limits, stable ordering, cursor tampering.
6. Test idempotency for writes that clients retry: same idempotency key twice creates one resource.
7. Test rate limits and request size limits if configured.
8. Isolate data: each test creates its own records (factories) and uses a transaction rollback or truncation between tests.
9. Example (Node with supertest):
   ```ts
   const res = await request(app).post('/orders').set('Authorization', `Bearer ${tokenFor(userB)}`).send({ cartId: cartOfUserA });
   expect(res.status).toBe(404);
   ```
10. Optionally add schema-based fuzzing (for example Schemathesis) against a running instance to find crashes on unexpected input.

## Checks (done when)
- Every endpoint has success, validation, 401 and cross-user authorization tests.
- Responses are validated against the API schema.
- Write endpoints assert their side effects in storage.
- Tests run in parallel without shared-data collisions.
- No 500 response is produced by any invalid input in the test set.

## Pitfalls
- Testing only the happy path. Most API incidents are auth, validation and error handling.
- Mocking the database, which hides query, constraint and migration bugs.
- Asserting full response bodies including timestamps and IDs, which makes tests brittle.
- Sharing one test user across tests, which masks authorization bugs.
- Using real third-party APIs in tests. Use sandboxes or recorded fakes.
