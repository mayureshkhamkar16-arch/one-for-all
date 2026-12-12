---
name: unified-notifications
description: Designs one notification service that routes events to email, push, SMS and in-app with preferences, dedup, quiet hours and delivery tracking.
category: operations
triggers: [notification service, push notifications, notification preferences, send sms, in app notifications, digest emails, quiet hours, notification routing]
agents: [backend-data-master, integrations, mobile-master]
---
# Unified Notifications

Product events go through one service that decides channel, timing and content per user preference, sends once, and records delivery.

## When to use
- Several services each send their own emails and pushes.
- Users complain about too many or duplicate notifications.
- Adding a new channel such as SMS or push.
- You need an audit of what was sent to whom.

## Steps
1. Define events as a catalogue: `event_type`, category (transactional, security, product, marketing), default channels, template id, whether users can opt out. Security and legally required transactional messages usually cannot be fully disabled.
2. Producers publish events to a queue with an idempotency key such as `event_type:entity_id:version`. They never call providers directly.
3. The router, for each event and recipient:
   - Loads preferences (per category, per channel).
   - Applies quiet hours in the user's time zone (hold non-urgent until morning).
   - Applies frequency caps and batches low-priority events into digests.
   - Picks channel order (for example in-app, then push, then email fallback).
4. Store a `notifications` row before sending: id, user, event, channel, status (`queued`, `sent`, `delivered`, `failed`, `suppressed`), provider message id, reason.
5. Send through provider adapters with retries and exponential backoff; record provider responses.
6. Process provider callbacks (bounces, complaints, invalid tokens) to suppress dead addresses and remove stale device tokens.
7. Marketing messages require recorded consent and an unsubscribe link; rules differ by region, so keep consent source and timestamp.
8. Localize templates and render with escaped variables; never put secrets or full personal data in push payloads, which can show on lock screens.
9. Expose a preferences page and an in-app inbox driven by the same table.

## Checks (done when)
- Publishing the same event twice produces one notification per channel.
- A user who opted out of a category receives nothing from it, verified in the table as `suppressed`.
- Quiet hours delay a non-urgent push and allow a security alert.
- Hard bounces and invalid device tokens are suppressed on the next send.
- Every sent message has a provider id and status.

## Pitfalls
- Each team calling email providers directly, bypassing preferences; enforce the single path.
- Using server time for quiet hours.
- Sending SMS for low-value events; it is costly and intrusive.
- Retrying on non-retryable provider errors, which wastes money and can get you rate limited.
- Sensitive content in push previews; keep payloads generic and open the app for detail.
