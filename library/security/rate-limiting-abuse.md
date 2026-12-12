---
name: rate-limiting-abuse
description: Designs rate limits and abuse controls for logins, APIs and costly flows, keyed on the right identity, to stop stuffing, scraping and spend attacks.
category: security
triggers: [rate limiting, throttling, brute force protection, credential stuffing, api abuse, bot protection, 429 too many requests, scraping prevention]
agents: [security-master, backend-data-master, observability-watchdog]
---
# Rate limiting and abuse prevention

Limits on every expensive or sensitive action, keyed by user, account target and source, returning clear 429 responses, with monitoring that catches abuse that stays under the limits.

## When to use
- Exposing login, signup, password reset, OTP, search, export or LLM endpoints.
- Running paid third-party calls (SMS, email, AI) on user demand.
- Seeing scraping, credential stuffing, card testing or fake signups.
- Publishing a public API with usage tiers.

## Steps
1. List actions and their cost: security impact (login, OTP verify), money (SMS, AI tokens, payment attempts), and load (search, export).
2. Choose keys per action, often more than one:
   - Per source IP or subnet for anonymous traffic.
   - Per target account for login and reset (stops distributed stuffing on one user).
   - Per authenticated user or API key for normal use.
   - Global per action as a circuit breaker.
3. Pick algorithms: token bucket or sliding window for APIs; strict low counts for OTP and login (for example 5 attempts per account per 15 minutes with backoff).
4. Enforce at the edge for volume and in the app for business keys. Example nginx edge limit:
   ```nginx
   limit_req_zone $binary_remote_addr zone=login:10m rate=5r/m;
   location /login { limit_req zone=login burst=10 nodelay; }
   ```
   In the app, use a shared store (for example Redis with atomic increments and expiry) so all instances share counters.
5. Respond with `429 Too Many Requests` and a `Retry-After` header; keep the message generic.
6. Get the client IP correctly: trust `X-Forwarded-For` only from your own proxies, and take the right-most untrusted hop.
7. Add friction before blocking: progressive delays, a challenge after repeated failures, email confirmation for signups.
8. Protect costly flows with budgets: daily caps per user for SMS and AI spend, and a global daily spend alert.
9. Monitor: failed login ratio, signups per hour, OTP sends per country or prefix, 429 counts, and spend. Alert on change, not only thresholds.
10. Document limits for API clients and test them in CI with a burst test.

## Checks (done when)
- Every sensitive and costly endpoint has at least one limit, listed in a table.
- Login and OTP are limited per target account as well as per source.
- Limits hold across multiple app instances.
- 429 responses include `Retry-After` and do not leak account existence.
- Spend caps and alerts exist for paid third-party calls.

## Pitfalls
- Limiting only by IP: botnets and shared NATs defeat or misfire it.
- Trusting any `X-Forwarded-For` value, which lets attackers pick their own key.
- In-memory counters per instance, which multiply the real limit by the instance count.
- Hard account lockout, which attackers use to lock real users out.
- Forgetting SMS pumping: attackers trigger OTPs to premium numbers to bill you.
