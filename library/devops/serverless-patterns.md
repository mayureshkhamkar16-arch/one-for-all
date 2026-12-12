---
name: serverless-patterns
description: Designs serverless functions with idempotent handlers, sane timeouts, cold-start control and dead-letter queues; use when building on Lambda-style platforms.
category: devops
triggers: [serverless, aws lambda, cloud functions, azure functions, cold start, function timeout, dead letter queue, event driven, idempotency]
agents: [devops-master, backend-data-master, cloud-finops-master]
---
# Serverless Function Patterns

Functions that scale to zero and to peaks safely, survive retries without duplicate side effects, and stay observable and affordable.

## When to use
- Building event handlers, webhooks, scheduled jobs or spiky APIs.
- A function times out, double-processes events, or exhausts a database.
- Deciding between serverless and containers for a workload.

## Steps
1. Fit check: good for short, spiky, event-driven work. Prefer containers for long-running jobs past the platform max duration, steady high throughput (often cheaper), or heavy in-memory state.
2. Keep handlers thin: parse and validate the event, call domain code, return. Initialize SDK clients and connection pools outside the handler so warm invocations reuse them.
3. Make every handler idempotent: async invocations and queue triggers deliver at least once. Store an idempotency key (event ID or business key) with a conditional write and skip duplicates.
4. Timeouts: set the function timeout just above the realistic p99, and downstream call timeouts below it. For queue triggers, set the queue visibility timeout to at least 6 times the function timeout (a common AWS guidance) so messages are not redelivered mid-run.
5. Failures: configure a dead-letter queue or on-failure destination; for batch queue triggers, report partial batch failures so only failed messages retry.
6. Concurrency: cap reserved or maximum concurrency to protect databases and third-party rate limits. Use a connection proxy (RDS Proxy or similar) or an HTTP-based data API for relational databases.
7. Cold starts: small deployment packages, fewer dependencies, lazy imports, and runtimes with fast startup. Use provisioned concurrency or minimum instances only for latency-critical paths, since you pay for it idle.
8. Memory size also scales CPU on many platforms; benchmark a few sizes and pick the cheapest per invocation, not the smallest memory.
9. Least privilege: one role per function with only the actions and resources it uses. Secrets from the secret manager, cached in memory with a TTL.
10. Observability: structured logs with request ID, tracing enabled, alarms on errors, throttles, duration near timeout, DLQ depth and iterator or queue age.
11. Deploy with IaC (SAM, Serverless Framework, CDK, Terraform) and use aliases or traffic shifting for gradual rollout.

## Checks (done when)
- Replaying the same event twice produces one side effect.
- A forced failure lands the event in the DLQ and triggers an alarm.
- Load test at expected peak shows no database connection exhaustion or throttling of critical paths.
- p99 duration stays well below the timeout.
- Each function role grants only the resources it touches.

## Pitfalls
- Recursive triggers (function writes to the bucket that triggers it) cause runaway cost; use separate prefixes or buckets and guard conditions.
- Opening a new database connection per invocation exhausts the database at scale.
- Long synchronous chains of functions multiply latency, cost and failure points; use queues or a workflow service.
- Ignoring the payload size limits of the trigger; pass large data by object storage reference.
- Unbounded retries on poison messages block the queue; set max receive count.
