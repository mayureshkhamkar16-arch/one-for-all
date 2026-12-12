---
name: idempotency-and-retries
description: Makes operations safe to retry with idempotency keys, dedup stores and bounded backoff; use when duplicates or lost requests appear in APIs, jobs or messaging.
category: architecture
triggers: [idempotency, idempotency key, retries, exponential backoff, duplicate requests, at least once, retry storm, dedup]
agents: [backend-data-master, api-contract, integrations]
---
# Make operations idempotent and retry safely

Any client, job or consumer can retry after a timeout without double charging, double sending or double creating, and retries never amplify an outage.

## When to use
- Users or clients see duplicate orders, payments, emails or records.
- Network timeouts leave clients unsure whether a write happened.
- Message consumers run with at-least-once delivery.
- Retries during an incident overloaded a recovering dependency.

## Steps
1. Classify operations: naturally idempotent (`PUT` full replace, `DELETE`, set state to X) versus not (`POST` create, increment, send). Only the second group needs keys.
2. API contract: non-idempotent endpoints accept an `Idempotency-Key` header (a client-generated UUID per logical operation). Document key lifetime (for example 24 hours).
3. Server store: a table keyed by `(tenant_id, idempotency_key)` with a request fingerprint (hash of method, path and body), status, response code and body.
   ```sql
   CREATE TABLE idempotency_keys (tenant_id uuid, key text, request_hash text, status text,
     response_code int, response_body jsonb, created_at timestamptz, PRIMARY KEY (tenant_id, key));
   ```
4. Handling flow: insert the key with status `in_progress` (unique constraint wins the race); run the operation; store the response in the same transaction as the business write when possible. On a repeat: same fingerprint and completed means return the stored response; same key with a different body means 422; still in progress means 409 so the client retries later.
5. Message consumers: record processed message ids in a table with a unique constraint inside the handler's transaction, or use upserts with version checks so reprocessing is harmless.
6. Retry policy on the caller side: retry only on timeouts, connection errors, 429 and 502 to 504; never on 400-class validation errors. Exponential backoff with full jitter, for example base 200 ms, cap 10 s, at most 5 attempts, and honour `Retry-After`.
7. Retry budgets: limit retries to a fraction of normal traffic (for example 10 percent) per client, and add circuit breakers so a failing dependency gets breathing room.
8. Retry at one layer only: if the HTTP client retries, the job runner should not also retry the same call immediately.
9. Expire old keys with a scheduled cleanup job after the documented lifetime.
10. Test: send the same request twice concurrently and sequentially; kill the server mid-request and retry.

## Checks (done when)
- Two concurrent requests with the same key produce one side effect and identical responses.
- Reusing a key with a different body returns an error, not the old response.
- A redelivered message changes state once (test exists).
- Retries use jittered backoff, a cap and only retryable status codes.
- Expired keys are cleaned up on a schedule.

## Pitfalls
- Generating the idempotency key on the server: it must come from the client per logical operation.
- Storing the key outside the business transaction: a crash between them breaks the guarantee. Commit together.
- Retrying at every layer: attempts multiply (3 x 3 x 3 = 27). Retry in one place.
- Backoff without jitter: all clients retry in sync and hammer the dependency.
- Treating idempotency as a cache with a short TTL: keys must outlive the client's retry window.
