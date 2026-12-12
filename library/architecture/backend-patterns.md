---
name: backend-patterns
description: Applies service layer, repository, unit of work, outbox and read model patterns; use when structuring server code for correctness and change.
category: architecture
triggers: [backend patterns, service layer, repository pattern, unit of work, transactional outbox, cqrs, read model, backend structure]
agents: [backend-data-master, deep-modules, archify]
---
# Apply core backend patterns

Server code with a clear request path: validate at the edge, run business logic in a service inside one transaction, persist through repositories, and publish side effects reliably.

## When to use
- Starting a new backend service or module.
- Controllers contain SQL and business rules mixed together.
- Side effects (emails, events) are lost or duplicated when a transaction fails.
- Read queries are slow because they reuse write models with many joins.

## Steps
1. Edge validation: parse and validate every request into a typed input with a schema library (for example zod, pydantic, Bean Validation). Reject before any business logic runs.
2. Service layer: one function or class per use case (`placeOrder(input)`), holding business rules. Controllers only translate HTTP to service calls and results to responses.
3. Repository: a narrow interface per aggregate (`orders.get(id)`, `orders.save(order)`, `orders.findOpenByCustomer(id)`). Queries named by intent, not generic filters.
4. Unit of work: the service opens one transaction per use case; all repository calls in that use case share it; commit at the end, roll back on any error.
5. Optimistic concurrency: add a `version` column; update with `WHERE id = ? AND version = ?`; if zero rows changed, return 409 Conflict or retry the use case.
6. Transactional outbox for side effects:
   ```sql
   INSERT INTO outbox (id, topic, payload, created_at) VALUES (...); -- same transaction as the business write
   ```
   A relay process reads unsent rows (`SELECT ... FOR UPDATE SKIP LOCKED`), publishes to the broker or sends the email, then marks them sent. Consumers must be idempotent.
7. Read models (light CQRS): for heavy list or dashboard queries, maintain a denormalised table or view updated from events or a materialised view refresh, instead of joining write tables per request.
8. Errors: domain errors are typed (`OutOfStock`, `NotAllowed`) and mapped to HTTP status codes in one place; unexpected errors become 500 with a correlation id and are logged once.
9. Cross-cutting concerns (auth, logging, tracing, rate limiting) in middleware, not repeated in every handler.
10. Configuration and dependencies built once at startup and injected; no global mutable state.

## Checks (done when)
- No controller contains SQL or business rules.
- Each use case runs in exactly one transaction and has a unit or integration test.
- Concurrent updates to the same record produce a conflict, not a lost update (tested).
- Side effects come only from the outbox relay; killing the process mid-request causes no lost or phantom events.
- Error mapping lives in one module and every 500 log line carries a correlation id.

## Pitfalls
- Sending email or publishing events inside the transaction: if commit fails, the side effect already happened. Use the outbox.
- One giant repository with dozens of filter flags: split by aggregate and intent.
- Long transactions that call external APIs: do remote calls before or after the transaction, never while holding locks.
- Logging and rethrowing at every layer: log once at the boundary.
- Introducing full event sourcing for a CRUD problem: start with outbox and read models.
