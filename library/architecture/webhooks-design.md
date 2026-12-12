---
name: webhooks-design
description: Designs secure, reliable webhooks for sending and receiving events with signatures, retries, replay protection and idempotent handling; use for event callbacks.
category: architecture
triggers: [webhooks, webhook signature, webhook retries, receive webhook, send webhook, callback url, hmac signature, event delivery]
agents: [integrations, security-master, api-contract]
---
# Design webhooks, both directions

Outgoing webhooks are signed, retried and observable; incoming webhooks are verified, deduplicated and processed asynchronously, so no event is forged, lost or applied twice.

## When to use
- Your product must notify customer systems about events.
- You receive callbacks from a payment, shipping, messaging or source control provider.
- Webhook handlers time out, double-process or accept forged requests.
- Customers ask for webhook logs and replay.

## Steps
1. Sending: define an event envelope with `id`, `type`, `created_at`, `api_version` and `data`. Version payloads like any API and keep changes additive.
2. Sending: sign each delivery with HMAC-SHA256 over `timestamp + "." + raw_body` using a per-endpoint secret; send the timestamp and signature in headers (for example `Webhook-Timestamp`, `Webhook-Signature`). Support two active secrets during rotation.
3. Sending: deliver from a queue, not inline with the user request. Timeout around 10 s, success only on 2xx. Retry with exponential backoff over a long window (for example up to 24 to 72 hours), then mark failed and disable endpoints that fail persistently, notifying the owner.
4. Sending: allow only HTTPS endpoints; resolve and block private, loopback and link-local addresses to prevent server-side request forgery; do not follow redirects.
5. Sending: give customers a delivery log (status, latency, response code) and a replay button; publish your source IP ranges if you have stable egress.
6. Receiving: read the raw body bytes before any JSON parsing; recompute the signature with the shared secret from env (`<WEBHOOK_SECRET>`), compare with a constant-time function, and reject on mismatch.
7. Receiving: reject timestamps older than a tolerance (for example 5 minutes) to block replays.
8. Receiving: store the event id with a unique constraint and enqueue processing; return 2xx quickly (within a few seconds). Duplicate ids return 2xx without reprocessing.
9. Receiving: do not trust payload state blindly for critical actions; for payments or ownership changes, fetch the current object from the provider API before acting.
10. Receiving: handle out-of-order delivery by comparing object version or timestamps and ignoring older updates.
11. Monitor: delivery success rate, retry backlog, signature failures, processing lag.

## Checks (done when)
- A request with a wrong signature or old timestamp is rejected (tested).
- Delivering the same event twice applies it once.
- Receiver responds 2xx within a few seconds and processes asynchronously.
- Sender retries failed deliveries with backoff and exposes a delivery log.
- Sender blocks endpoints that resolve to private addresses.

## Pitfalls
- Verifying the signature against re-serialised JSON: whitespace and key order change. Use raw bytes.
- Doing heavy work before responding: the sender times out and retries, causing duplicates.
- Plain string comparison of signatures: use constant-time comparison.
- Assuming delivery order: check versions or fetch fresh state.
- Logging full payloads with personal or payment data: redact sensitive fields.
