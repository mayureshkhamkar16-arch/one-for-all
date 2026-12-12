---
name: queue-and-workers
description: Builds reliable background job queues with idempotent workers, retries, dead-letter handling and autoscaling; use when moving slow or async work off requests.
category: devops
triggers: [job queue, background jobs, workers, message queue, sqs, rabbitmq, kafka consumer, retries backoff, dead letter, idempotent consumer]
agents: [backend-data-master, devops-master, observability-watchdog]
---
# Queues and Background Workers

Slow or unreliable work runs asynchronously, every job completes exactly once in effect, failures are visible, and throughput scales with backlog.

## When to use
- Requests do slow work (email, image processing, exports, third-party calls).
- Spiky load needs buffering so downstream systems are not overwhelmed.
- Jobs are lost on deploys or crash, or run twice.

## Steps
1. Choose by need: a managed queue (SQS, Cloud Tasks, Azure Service Bus) or RabbitMQ for task queues; Kafka or a similar log for ordered streams and replay; a database or Redis-backed job library for small systems already running those stores.
2. Enqueue reliably: if a job must follow a database change, use the transactional outbox pattern (write the event row in the same transaction, relay it to the queue) so neither is lost.
3. Make workers idempotent: assume at-least-once delivery. Use a job or event ID with a unique constraint or processed-IDs table, and make side effects conditional.
4. Acknowledge after success only. Set visibility timeout or ack deadline above the worst-case job time, or extend it while working.
5. Retries with exponential backoff and jitter, a max attempt count (for example 5 to 10), then move to a dead-letter queue. Classify errors: retry transient (timeouts, 429, 503), fail fast on permanent (validation).
6. Keep jobs small and payloads small: pass IDs and object storage references, not large blobs.
7. Graceful shutdown: on SIGTERM stop fetching, finish or release in-flight jobs within the grace period.
8. Concurrency and rate limits: cap worker concurrency per downstream dependency; use per-tenant fairness if one tenant can flood the queue.
9. Scale on backlog, not CPU: autoscale on queue depth or oldest message age (KEDA on Kubernetes, or cloud queue metrics).
10. Ordering only where required: use FIFO queues or partition keys per entity and accept lower throughput for those.
11. Observe: metrics for enqueue rate, processing rate, failures, retries, DLQ depth and oldest message age; alert on age and DLQ growth. Include the job ID in logs and traces.
12. Provide a safe DLQ redrive tool with filtering and a dry run.

## Checks (done when)
- Killing a worker mid-job causes the job to be retried and complete once.
- Delivering the same message twice produces one side effect.
- A permanently failing job lands in the DLQ after the max attempts and triggers an alert.
- Workers scale out when backlog grows and back in when it drains.
- Deploys cause no lost or stuck jobs.

## Pitfalls
- Acknowledging before processing loses jobs on crash.
- Visibility timeout shorter than job duration causes parallel duplicate processing.
- Retrying permanent errors forever blocks the queue; send them to the DLQ fast.
- Publishing to the queue after commit without an outbox loses events on crash; publishing before commit sends events for rolled-back data.
- Using a queue as a database (querying, editing jobs in place) leads to lost state.
