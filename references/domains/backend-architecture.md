---
name: backend-architecture
description: "Industry-standard backend engineering reference architecture patterns (monolith/modular monolith/microservices), REST API design, error handling, caching, message queues, and observability. Use when designing backend systems, building APIs, structuring server-side code, or deciding how services should communicate."
---

Backend Architecture Master - API Design & System Structure Reference

Companion to `security.md` (secure coding), `database.md` (data layer), and
`devops-deployment.md` (shipping it). This file covers how backend code and
services are *structured* and how they *talk to each other and to clients*.

---

## PART 1: CHOOSING AN ARCHITECTURE (the decision that matters most)

### 1.1: The honest default: start with a modular monolith

The single most common architecture mistake is **premature microservices
migration** - adopting distributed-systems complexity before the team is
operationally ready for it (CI/CD maturity, service mesh, observability
stack). This produces a "distributed monolith": all the complexity of
microservices, none of the flexibility, because services still deploy and
fail together in practice.

| Stage | Team size | Recommended architecture |
|---|---|---|
| Early (0-18 months, <50k users) | 1-5 engineers | **Modular monolith** - clear internal module boundaries, one deployable unit, good relational DB design, proper caching |
| Growth stage | 5-15 engineers | Extract specific services only where a genuine independent-scaling or independent-deployment need proves itself - not "because microservices" |
| Enterprise scale | 15+ engineers | Microservices with clear domain ownership - but only once team autonomy and deployment frequency are real, proven requirements |

**Modular monolith gets you ~80% of microservices' benefits at ~20% of the
operational cost** - internal module boundaries (clear interfaces between
`orders/`, `inventory/`, `users/` modules within ONE codebase/deployment) give
most of the maintainability benefit without the network-call latency,
distributed-transaction complexity, and multi-service observability burden.

The crossover point where microservices become more cost-effective than a
well-built monolith typically happens around 30+ engineers or genuinely
complex independent-scaling requirements - Netflix's own migration from
monolith to microservices took 7 years and happened only after they'd
already proven the monolith couldn't keep up at their specific scale. A
well-designed monolith (Shopify and Basecamp are commonly-cited examples)
can handle massive production traffic - architecture choice is not
automatically correlated with company size or ambition.

### 1.2: Layered / Clean architecture (structure within the monolith)

Regardless of monolith vs. microservices, structure the *code itself* with
clear dependency direction - this is what actually prevents a monolith from
becoming unmaintainable spaghetti:

```
core/            # Pure business logic - zero framework/infra dependencies
  domain/        # Entities, value objects
  ports/         # Interfaces describing what the core needs (e.g. "a UserRepository")
  use-cases/     # Application logic - orchestrates domain + ports
adapters/        # Infrastructure implementations
  database/      # Implements the repository ports (Postgres, Mongo, etc.)
  http/          # REST/GraphQL controllers - translates HTTP into use-case calls
  messaging/     # Queue/event adapters
```

**The rule that makes this work:** `core/` never imports from `adapters/`.
Adapters implement the interfaces (`ports/`) the core defines. This means
the business logic can be tested with zero database/HTTP/queue setup, and
swapping infrastructure (e.g. Postgres → a different DB, REST → GraphQL)
doesn't touch business logic at all. This is the practical payoff of
"clean"/"hexagonal" architecture - not an academic exercise.

For simple CRUD-heavy features, a straightforward layered
(presentation → business logic → data access) structure is sufficient - 
don't force full hexagonal/DDD ceremony onto genuinely simple domains.
Reserve the stricter core/ports/adapters discipline for the parts of the
system with real business complexity (pricing rules, order state machines,
inventory reservation logic) where the separation actually earns its keep.

### 1.3: When to reach for other patterns

| Pattern | Use when |
|---|---|
| **Event-driven** | Real-time events, reactive workflows, decoupling producers from consumers (e.g. "order placed" → inventory service, email service, analytics all react independently) |
| **CQRS** (Command Query Responsibility Segregation) | High read-to-write ratio where read and write models genuinely benefit from being optimized differently (e.g. a read-heavy product catalog vs. a write-heavy order-processing path) - adds real complexity, don't adopt without a specific bottleneck driving it |
| **Serverless** | Spiky/unpredictable traffic, event-driven/batch workloads - pairs naturally with the Vercel deployment model already used for this stack |

---

## PART 2: REST API DESIGN

### 2.1: URL structure

```
GET    /v1/products              # list (plural noun, never a verb)
GET    /v1/products/:id          # single resource
POST   /v1/products              # create
PUT    /v1/products/:id          # full replace
PATCH  /v1/products/:id          # partial update
DELETE /v1/products/:id          # remove

GET    /v1/orders/:id/items      # nested resource - max 2 levels deep
```
- **Nouns, not verbs** - `/products`, never `/getProducts` - the HTTP method
  already expresses the action
- **Plural nouns** for collections (`/products` not `/product`) - exception:
  genuinely singleton resources (`/user` for "the current authenticated
  user's own profile", where there's conceptually only ever one)
- **Nest at most 2 levels deep** - beyond that, use query parameters for
  the relationship instead of ever-deeper nesting
- Query params for filtering/sorting: `?status=active&sort=created_at`

### 2.2: HTTP methods (the actual contract)

| Method | Purpose | Idempotent? |
|---|---|---|
| `GET` | Retrieve - must NEVER modify server state | Yes |
| `POST` | Create a new resource | No |
| `PUT` | Replace a resource entirely | Yes |
| `PATCH` | Partial update - reduces bandwidth vs. PUT for large resources | No (generally) |
| `DELETE` | Remove a resource | Yes |

Using `POST` for everything (a common legacy anti-pattern) destroys the
clarity and caching/idempotency guarantees the other verbs provide - avoid it
in new API design.

### 2.3: Status codes (use correctly, not just 200/404/500)

```
200 OK - successful GET/PUT/PATCH
201 Created - successful POST that created a resource
204 No Content - successful DELETE, or PUT/PATCH with no body to return
400 Bad Request - malformed request (validation failure)
401 Unauthorized - no/invalid authentication
403 Forbidden - authenticated, but not authorized for this action
404 Not Found - resource doesn't exist
409 Conflict - request conflicts with current state (e.g. duplicate)
422 Unprocessable Entity - well-formed request, semantically invalid
429 Too Many Requests - rate limit exceeded (include Retry-After header)
500 Internal Server Error - unhandled server-side failure
503 Service Unavailable - server temporarily can't handle the request
```
Only return an error status when there IS an error - a successful request
returns `200`/`201`/`204`, never a `2xx` wrapping an error payload (that
defeats the purpose of status codes for any client/proxy/monitoring tool
reading them).

### 2.4: Error response format (consistent, structured, machine-readable)

```json
{
  "error": {
    "code": "invalid_email_format",
    "message": "The email address provided is not valid.",
    "field": "email",
    "request_id": "req_8f3a2b1c"
  }
}
```
- **Machine-readable `code`** - a stable string (`invalid_api_key`,
  `insufficient_funds`) clients can programmatically branch on. This string
  must NEVER change between API versions - it's part of the contract,
  treat it with the same stability guarantee as the endpoint URL itself.
- **Human-readable `message`** - plain English, aimed at the *developer*
  consuming the API, not the end user (the frontend translates/localizes
  this for actual end users)
- **Contextual details** - for validation errors, which field failed; for
  rate limits, when the limit resets
- **`request_id`** - unique per request, included in server-side logs too,
  so a support conversation or bug report can be traced to exact log lines
- Stripe and GitHub's error object designs are commonly cited as the
  reference standard to model this format on - consistent `type`/`code`/
  `message` structure, GitHub additionally includes a `documentation_url`
  pointing to relevant docs for that specific error
- **Never leak stack traces, internal file paths, or library/framework
  version info** in any error response - this is both a security concern
  (`security.md` A10) and simply unprofessional API surface

### 2.5: Versioning

- **Version from day one** - even a `v1` prefix from the first deployment
  saves significant pain later; retrofitting versioning onto a live
  unversioned API is far more disruptive
- **URL versioning (`/v1/...`) is the safest default** - most visible,
  easiest for clients to reason about, works with all HTTP tooling/caching
  without special header handling
- Never remove or change a version without confirming all known consumers
  have migrated - a breaking change to a "removed" version that's still in
  use anywhere is a production incident, not a cleanup task

### 2.6: Pagination

- **Paginate every collection endpoint** - never return an unbounded list
- **Offset-based** (`?page=2&limit=20`) - simple, fine for small/stable
  datasets
- **Cursor-based** (`?cursor=abc123&limit=20`) - required for large or
  frequently-changing datasets; offset pagination on a fast-changing
  dataset can skip or duplicate rows as data shifts between page requests

### 2.7: Authentication & security in API design

- API keys/tokens go in **headers**, never in query parameters - query
  params get logged in server access logs, browser history, and proxy logs,
  leaking the credential
- Return `401` for missing/invalid auth, `403` for valid auth but
  insufficient permission - collapsing these into one response type loses
  real information for the client and for debugging
- Every rate-limited endpoint should include rate-limit headers on every
  response (`X-RateLimit-Limit`, `X-RateLimit-Remaining`,
  `X-RateLimit-Reset`) so well-behaved clients can self-throttle instead of
  hitting `429` blind
- Everything else - input validation, injection prevention, CORS,
  authentication implementation - is already covered in full in
  `security.md`; this file assumes that discipline is applied to every
  endpoint designed here

### 2.8: Documentation

**API-first (contract-driven) development is the current standard**: define
the **OpenAPI/Swagger** contract before writing implementation code, then
generate documentation, client SDKs, and mock servers from that single
source of truth. This prevents documentation drift - the classic failure
mode where docs describe a v1 behavior the API silently moved past months
ago. Keep the OpenAPI spec in the repo, versioned alongside the code it
describes.

---

## PART 3: CACHING

- **A backend that queries the database on every request eventually hits a
  performance ceiling**, regardless of how efficient the database itself
  is - caching is not an optional optimization for anything with real
  traffic, it's a structural requirement
- **Redis is the standard in-memory cache** for hot data - product details,
  user profiles/sessions, configuration values, computed aggregates that
  are expensive to recompute per-request
- **Cache at multiple levels**: API-gateway/CDN level for frequently-
  requested, rarely-changing resources; application level (Redis) for
  per-user or per-entity hot data; avoid caching data that changes on nearly
  every read (the cache invalidation cost exceeds the read-cost savings)
- **Define an explicit cache invalidation strategy** - don't let this be
  implicit/accidental. Event-driven invalidation (bust the cache entry when
  the underlying event that changes the data fires) works well when the
  system is already event-driven (Part 1.3); TTL-based expiry is the
  simpler fallback when eventual consistency for a bounded time window is
  acceptable
- Before denormalizing a database table for read performance (see
  `database.md`), consider whether a Redis caching layer solves the same
  problem without permanently complicating the schema - caching is often
  the better answer to "this read is slow" than schema denormalization

---

## PART 4: MESSAGE QUEUES & ASYNC PROCESSING

- Use a queue (SQS, RabbitMQ, BullMQ on Redis, etc.) for anything that
  doesn't need to complete before the client gets a response: sending
  confirmation emails, generating reports, processing uploaded images,
  syncing to a third-party system
- **Never make a client wait on a slow, non-critical side effect** - 
  accept the request, queue the work, respond immediately, process
  asynchronously. This directly improves the API response-time experience
  and decouples a slow downstream dependency (e.g. an email provider being
  briefly down) from the user-facing request succeeding or failing
- Design queue consumers to be **idempotent** - a message can be delivered
  more than once (network retries, consumer crash-and-restart) in most
  real-world queue systems; processing the same message twice must not
  double-charge, double-send, or double-create anything. Pair with an
  idempotency key on the operation itself (Part 2.4-adjacent discipline)
- Define alert thresholds for queue depth (e.g. alert if queue depth
  exceeds a sane threshold like 10,000 pending messages) - an unbounded
  growing queue is a leading indicator of a downstream failure before it
  becomes a visible outage

---

## PART 5: OBSERVABILITY (knowing what's actually happening in production)

This is the backend-architecture half of `security.md` Part 0's A09
(Security Logging & Alerting Failures) - but observability matters for
operational health generally, not just security events.

- **Structured logging** - JSON logs with consistent fields (timestamp,
  `request_id`, severity, service name), not free-text `console.log`
  statements - structured logs are what make centralized log search
  actually usable at any real scale
- **Alert on symptoms, not causes** - alert on "P99 latency above 2
  seconds" or "error rate above 1%" (user-visible problems), not on every
  internal warning - alert fatigue from over-alerting causes real incidents
  to get missed in the noise
- Track, at minimum: error rate, P50/P95/P99 latency per endpoint, request
  volume, and queue depth (Part 4) - these four numbers catch the large
  majority of real production problems before a user has to report them
- Correlate logs, traces, and the `request_id` from Part 2.4 - being able
  to take a `request_id` from a user bug report and pull every log line for
  that exact request across every service it touched is the actual payoff
  of doing this consistently from day one

---

## PART 6: CONNECTION TO THE OTHER SKILL FILES

- Every endpoint designed here follows `security.md` in full - auth,
  input validation, rate limiting, CORS, error responses that don't leak
  internals
- Data access patterns (queries, transactions, connection pooling) are
  covered in `database.md` - this file defines the API/service layer that
  sits on top of that data layer
- How this backend actually ships to production (CI/CD, environments,
  rollback) is covered in `devops-deployment.md`
- E-commerce-specific backend patterns (inventory reservation, order state
  machines, payment webhook handling) are covered in `ecommerce.md` - this
  file is the general-purpose backend reference those patterns build on

---

## Verification discipline

Architecture "best practices" are directional guidance, not universal law - 
the right pattern depends on actual team size, actual traffic shape, and
actual operational maturity, all of which this file can't know in advance
for a specific project. Treat the modular-monolith-first guidance (Part 1.1)
as a strong default to deviate from only with a concrete, measured reason
(a specific bottleneck, a specific team-scaling need) - not a rule to break
because microservices sound more sophisticated. Re-verify specific tooling
recommendations (queue systems, observability platforms) against current
options periodically, since this layer of the stack changes over a period
of years, not overnight.