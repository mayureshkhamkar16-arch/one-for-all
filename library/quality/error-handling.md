---
name: error-handling
description: Designs consistent error handling with typed errors, boundaries, retries, timeouts and useful messages so failures are visible, safe and recoverable.
category: quality
triggers: [error handling, exceptions, try catch, retry logic, timeouts, error messages, swallowed errors, problem details, fail gracefully]
agents: [backend-data-master, language-reviewer, observability-watchdog]
---
# Error handling

Errors are raised with enough context, handled at the right layer, logged once, shown to users in plain language, and never silently swallowed, with timeouts and retries on every external call.

## When to use
- Designing a new service, API or library.
- Code review finds empty catch blocks, generic errors or inconsistent responses.
- Incidents were hard to debug because logs lacked context.
- Adding calls to databases, queues or third-party APIs.

## Steps
1. Classify errors:
   - Expected domain errors (validation failed, not found, insufficient funds): typed, returned or raised, mapped to 4xx.
   - Transient infrastructure errors (timeout, connection reset, 503, rate limit): retryable.
   - Bugs and invariants broken: not caught locally, let them reach the top-level handler, alert.
2. Define typed errors with a stable machine-readable code, a safe message, and a cause:
   ```ts
   class DomainError extends Error {
     constructor(public code: string, message: string, options?: { cause?: unknown }) { super(message, options); }
   }
   throw new DomainError('ORDER_EMPTY', 'Cart has no items', { cause: err });
   ```
3. Handle at boundaries: one top-level handler per entry point (HTTP middleware, job runner, CLI main) converts errors to responses and logs them. Inner code adds context and rethrows, it does not log and continue.
4. HTTP APIs: use one error body format everywhere, for example RFC 9457 problem details (`type`, `title`, `status`, `detail`, `instance`) plus your `code`. Never return stack traces or SQL to clients.
5. Every network call gets a timeout. Set connect and total timeouts explicitly; library defaults are often infinite.
6. Retry only transient errors and only idempotent operations (or with an idempotency key). Use exponential backoff with jitter, a max attempt count (3 to 5), and respect `Retry-After`.
7. Log once at the handling boundary with structured fields: error code, message, cause chain, request or trace ID, relevant entity IDs. No passwords, tokens or full card numbers.
8. User-facing messages: say what happened and what to do next, in plain language, with a reference ID for support.
9. Clean up resources in `finally`, `defer`, `with` or `using` blocks so failures do not leak connections or locks.
10. Test error paths: unit tests for each domain error, integration tests that simulate timeouts and 5xx from dependencies.

## Checks (done when)
- No empty catch blocks or catch-and-ignore without a comment explaining why it is safe.
- All external calls have explicit timeouts; retries only on transient, idempotent paths.
- API errors share one schema and never leak internals.
- Each error is logged once with a correlation ID.
- Tests cover the main error paths and dependency failures.

## Pitfalls
- Catching broad exceptions deep in the stack and returning `null`, which moves the failure somewhere confusing.
- Logging at every layer, producing five copies of one error. Log at the boundary.
- Retrying non-idempotent writes, causing duplicate charges or orders.
- Wrapping errors and losing the original cause. Always chain the cause.
- Exposing raw error messages from databases or providers to users.
