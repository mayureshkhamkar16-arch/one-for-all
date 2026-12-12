---
name: background-jobs
description: Designs background job processing with durable queues, idempotent handlers, retries and scheduling; use for work that should not block user requests.
category: architecture
triggers: [background jobs, job queue, worker, async tasks, cron jobs, scheduled tasks, task queue, dead letter]
agents: [backend-data-master, observability-watchdog, devops-master]
---
# Run background jobs reliably

Slow or deferred work runs outside the request path on durable queues, survives crashes and deploys, retries safely, and is visible when it fails.

## When to use
- Requests are slow because they send email, render files or call slow APIs inline.
- Periodic tasks run from a single server's crontab with no monitoring.
- Jobs get lost on deploy or run twice.
- Large batches need to be split and tracked.

## Steps
1. Pick a durable queue your stack already supports: a broker (RabbitMQ, SQS, Pub/Sub), Redis-backed job libraries, or a database-backed queue. A Postgres queue can use `SELECT ... FOR UPDATE SKIP LOCKED` to let workers claim rows without contention.
2. Enqueue jobs transactionally with the data they depend on (outbox or a database-backed queue in the same transaction), so a rolled-back request does not leave an orphan job.
3. Job payloads hold ids and small parameters, not large objects; the handler loads current data when it runs.
4. Handlers are idempotent: running twice gives the same result (check state, use unique constraints, pass idempotency keys to external APIs).
5. Retries: exponential backoff with jitter and a max attempt count per job type; classify errors as retryable or permanent; permanent errors go straight to a dead-letter queue.
6. Timeouts: each job type has a maximum runtime; the visibility timeout or lease must exceed it, or long jobs extend their lease with heartbeats.
7. Graceful shutdown: on SIGTERM, workers stop taking new jobs and finish or release current ones within the platform's grace period.
8. Concurrency and fairness: separate queues by priority (critical, default, bulk); cap concurrency per queue and per tenant so bulk work cannot starve user-facing jobs.
9. Scheduling: run recurring jobs through one scheduler with a lock (or the platform scheduler) so only one instance fires per interval; make them safe to run late or twice.
10. Large work: split into chunks, track progress in a job record, and allow resume from the last finished chunk.
11. Observability: queue depth, age of oldest job, success and failure rate, duration per job type, DLQ size; alert on oldest-job age and DLQ growth. Provide a tool to inspect and replay DLQ jobs.

## Checks (done when)
- Killing a worker mid-job leads to the job being retried, not lost.
- Running the same job twice produces one side effect (tested).
- Deploys drain workers without dropping jobs.
- Each recurring job fires once per interval across all instances.
- Dashboards and alerts exist for queue age and dead-letter size.

## Pitfalls
- Enqueuing before the transaction commits: the worker reads data that does not exist yet. Enqueue in or after the commit.
- Serialising whole ORM objects into payloads: data goes stale and payloads bloat.
- Visibility timeout shorter than job runtime: a second worker picks up the same job.
- Crontab on one server: it silently stops when the server is replaced.
- Infinite retries on permanent errors: classify and dead-letter.
