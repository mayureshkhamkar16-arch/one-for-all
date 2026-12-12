---
name: social-publisher
description: Plans, schedules and publishes social posts through a queue with approvals and tracking; use when posting regularly to several social accounts.
category: growth
triggers: [schedule posts, social media, publish posts, post queue, social calendar, social scheduler, auto post, social accounts]
agents: [growth-master, integrations, security-master]
---
# Publish social posts on a schedule

Runs social publishing from one queue with drafts, approvals, scheduled times, tracked links and a record of what went live where.

## When to use
- Several accounts or channels must post on a steady cadence.
- Posts need a review step before going live (brand, legal or client approval).
- An app or script should publish through official platform APIs.
- The team wants to know which posts drove clicks and signups.

## Steps
1. Inventory accounts: platform, handle, owner, who holds admin access, two-factor status, and whether you will publish through a scheduling tool or the platform API.
2. Use official APIs or approved scheduling tools only. Read each platform's developer terms for automation, rate limits and content rules before building anything.
3. Store tokens as secrets, never in code or the queue file:
   ```bash
   export SOCIAL_TOKEN_MAIN="<ACCESS_TOKEN>"   # loaded from a secret manager in production
   ```
   Request the narrowest scopes that allow posting, and record when each token expires.
4. Model each queued post with: id, channel, account, text, media paths, alt text, link with UTM tags, scheduled time in UTC, timezone of the audience, status (draft, approved, scheduled, published, failed), approver, published URL.
5. Add an approval gate: only posts with status `approved` and a named approver can be scheduled.
6. Schedule by audience timezone, not your own. Start with 2 to 3 slots per day per channel and adjust after 4 weeks of data.
7. Publish with idempotency: before sending, check that the post id has no published URL; after success, write the URL and timestamp back immediately so a retry cannot double-post.
8. Handle failures: on rate-limit responses wait until the reset time the API reports; on auth errors stop the queue for that account and alert the owner; never loop retries without a cap (for example 3 attempts with exponential backoff).
9. Log every action (who approved, what was sent, response status) and keep a kill switch that pauses all scheduled posts, used during incidents or sensitive news events.
10. Weekly, pull post metrics (impressions, engagements, link clicks) and join them with conversions by `utm_content`.

## Checks (done when)
- No token or password appears in the repository or queue data.
- Every published post has a stored URL and approver.
- Re-running the publisher on the same queue publishes nothing twice.
- A paused queue publishes nothing, verified with a test post.
- Each post link carries UTM tags that show up in analytics.

## Pitfalls
- Scraping or browser automation to post can break platform terms and get accounts suspended; use official APIs.
- Scheduling in server time posts at 3 a.m. for the audience. Store UTC and convert per audience.
- Retrying a timed-out request blindly can double-post. Check status first.
- Shared admin passwords with no two-factor are a takeover risk; use per-person roles.
- Leaving scheduled posts running during a crisis looks tone-deaf; use the kill switch.
