---
name: event-driven-design
description: Designs event flows with clear contracts, reliable publishing, idempotent consumers and replay; use when services must react to changes asynchronously.
category: architecture
triggers: [event driven, domain events, message broker, pub sub, kafka, event schema, async messaging, saga, eventual consistency]
agents: [archify, backend-data-master, observability-watchdog]
---
# Design event-driven systems

Producers publish well-defined facts reliably, consumers process them idempotently in any order they can tolerate, and failures land in a visible dead-letter path instead of disappearing.

## When to use
- Several services or modules must react to the same change (order placed triggers billing, stock, email).
- Synchronous call chains are slow or fail when one downstream is down.
- You need an audit trail or the ability to rebuild read models.
- A multi-step business process spans services (saga).

## Steps
1. Name events as past-tense facts in domain language: `OrderPlaced`, `PaymentCaptured`. Commands (`CapturePayment`) are different and have one handler.
2. Define an envelope used by every event:
   ```json
   {"id":"<uuid>","type":"OrderPlaced","version":1,"occurredAt":"2026-03-01T10:00:00Z","source":"orders","subject":"order/123","data":{...}}
   ```
   The CloudEvents spec is a good neutral reference for these attributes.
3. Store event schemas (JSON Schema, Avro or Protobuf) in a registry or the repository. Allow only backward-compatible changes in a version: add optional fields; never rename or remove. Breaking change means a new type or version and a dual-publish period.
4. Decide payload style: thin events (ids, consumer fetches details) for loose coupling, fat events (full state) when consumers must not call back. Document the choice per event.
5. Publish reliably with a transactional outbox: write the event row in the same database transaction as the state change; a relay sends it to the broker.
6. Ordering: choose a partition key (for example `orderId`) so events for one entity stay ordered. Do not assume global ordering.
7. Consumers are idempotent: record processed event ids in a table with a unique constraint, or make handlers naturally idempotent (upserts with version checks). Expect at-least-once delivery.
8. Failures: retry with backoff a bounded number of times, then route to a dead-letter queue with the error attached. Alert on DLQ depth and provide a replay tool.
9. Sagas for multi-step processes: either orchestration (one coordinator issues commands and tracks state) or choreography (services react to events). Every step needs a compensating action (`ReleaseStock`, `RefundPayment`).
10. Observability: propagate a correlation id and trace context in message headers; measure consumer lag, processing latency and DLQ size.

## Checks (done when)
- Every event type has a versioned schema and an owner.
- A forced crash between state change and publish loses no events (outbox tested).
- Delivering the same event twice changes state once (test exists).
- DLQ exists, is alerted, and a replay procedure is documented and tried once.
- Consumer lag dashboards exist for each consumer group.

## Pitfalls
- Dual writes (save to DB, then publish) without an outbox: crashes create silent inconsistency.
- Using events as remote procedure calls that expect a reply: use a command or a direct API.
- Assuming exactly-once delivery: design for duplicates and reordering.
- Infinite retry loops on poison messages that block a partition: cap retries and dead-letter.
- Sharing internal database rows as event payloads: publish a stable contract, not your table layout.
