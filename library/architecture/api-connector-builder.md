---
name: api-connector-builder
description: Builds a reliable client connector for a third-party API with auth, pagination, rate limits, retries and typed models; use when integrating an external service.
category: architecture
triggers: [api client, api connector, third party api, integration, sdk wrapper, rate limit, oauth client, sync external data]
agents: [integrations, api-contract, backend-data-master]
---
# Build a third-party API connector

You get one small module that owns every call to an external API, handles auth, paging, throttling and failures, and exposes typed domain objects to the rest of the code.

## When to use
- The app must read from or write to an external service (CRM, shipping, payments, messaging).
- Calls to the same vendor are scattered across the codebase.
- Integrations fail intermittently with 429, 5xx or token expiry.
- A sync job must pull large datasets incrementally.

## Steps
1. Read the vendor docs for: auth model, base URLs per environment, rate limits, pagination style, error format, idempotency support, webhooks, and API versioning or pinning. Write these into a short README next to the connector.
2. Prefer the vendor's official SDK if it is maintained; otherwise use your standard HTTP client. Either way, wrap it behind your own interface (for example `ShippingProvider.createLabel(order)`) so callers never import the vendor types.
3. Configuration from environment only: `BASE_URL`, `<VENDOR>_API_KEY` or OAuth client id and secret. Never log headers or tokens; redact them in error messages.
4. Auth: for OAuth client credentials, cache the access token until shortly before `expires_in`, refresh once under a lock, and retry the original call one time on 401.
5. Timeouts on every request: a connect timeout (about 3 s) and a total timeout sized to the endpoint (often 10 to 30 s). No call without a timeout.
6. Retries only for safe cases: network errors, 429, 502, 503, 504. Use exponential backoff with full jitter, honour `Retry-After`, cap attempts (3 to 5). Retry non-idempotent writes only when the vendor supports an idempotency key and you send one.
7. Client-side throttling: a token bucket sized below the published limit so bursts do not trigger 429 storms.
8. Pagination: implement one iterator that follows the vendor's cursor or next link until exhausted; expose it as a stream or async generator. For incremental sync, store a high-water mark (`updated_since` or cursor) only after a page is committed.
9. Map responses into your own types and validate them at the boundary (schema validation); fail loudly on unexpected shapes instead of passing nulls inward.
10. Normalize errors into a small set: `NotFound`, `Conflict`, `RateLimited`, `Unauthorized`, `Unavailable`, `InvalidRequest`, each carrying the vendor request id.
11. Test with recorded fixtures or a local fake server, including 429, timeout and malformed payload cases. Add one opt-in smoke test against the vendor sandbox.
12. Emit metrics per operation: latency, status class, retry count, and log the vendor request id.

## Checks (done when)
- No code outside the connector imports the vendor SDK or builds vendor URLs.
- Every request has a timeout and every retry path has a cap.
- Tests cover token refresh, 429 with `Retry-After`, 5xx retry, and pagination to the last page.
- Secrets come only from environment or a secret manager and never appear in logs.
- Incremental sync resumes from the stored cursor after a crash without duplicates.

## Pitfalls
- Retrying a `POST` without an idempotency key creates duplicates: retry writes only when safe.
- Saving the sync cursor before processing the page loses data on crash: commit data first, then the cursor.
- Leaking vendor field names across the codebase makes switching vendors expensive: map at the edge.
- Trusting the sandbox to match production limits and payloads: verify against production with low volume first.
- Ignoring API version pinning: an unpinned vendor default can change response shapes under you.
