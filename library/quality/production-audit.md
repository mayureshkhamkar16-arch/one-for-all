---
name: production-audit
description: Audits a live production system for security headers, TLS, errors, performance, backups, monitoring and config drift, then ranks fixes.
category: quality
triggers: [production audit, prod health check, live site audit, production readiness, security headers check, go live review, ops audit]
agents: [observability-watchdog, security-master, devops-master]
---
# Production audit

A read-only review of a running system produces a ranked list of risks across security, reliability, performance and operations, each with evidence and a fix.

## When to use
- Taking over a system you did not build.
- Before a major launch or traffic event.
- Quarterly health review of a critical service.
- After an incident, to find similar weaknesses elsewhere.

## Steps
1. Get written permission and scope. Stay read-only: no load tests, scans or config changes without separate approval.
2. Edge and TLS:
   - `curl -sI https://example.com` and check `Strict-Transport-Security`, `Content-Security-Policy`, `X-Content-Type-Options: nosniff`, `Referrer-Policy`, frame protection, and absence of version-leaking `Server` or `X-Powered-By` values.
   - Check certificate expiry and auto-renewal, TLS 1.2 minimum, HTTP to HTTPS redirect.
3. Exposure: confirm no public admin panels, debug endpoints, `.git`, `.env`, source maps with secrets, open directory listings, or staging URLs indexed by search engines.
4. Errors: review the last 7 to 30 days in error tracking and logs. Top error signatures, rate trends, unhandled exceptions, 5xx rate per endpoint.
5. Performance: real-user Core Web Vitals if available, server p95 and p99 per endpoint, slow query log, cache hit rates.
6. Monitoring and alerting: are there alerts on error rate, latency, saturation and certificate expiry? Do they reach an on-call person? Is there a status page and runbook?
7. Data safety: backups exist, are encrypted, are stored off the primary account or region, and a restore was tested recently with a recorded time.
8. Config and secrets: secrets in a secret manager, not in repo or image; least-privilege IAM; production debug flags off; dependency and base image vulnerability scan results.
9. Capacity and cost: resource utilization, autoscaling limits, single points of failure, unused resources.
10. Write findings as: title, evidence (command output, screenshot, metric), impact, likelihood, fix, effort. Rank by impact times likelihood.

## Checks (done when)
- Every audit area above has a status: pass, finding, or not checked with a reason.
- Each finding includes reproducible evidence, not opinion.
- Backup restore has been verified by a real test, or its absence is a top finding.
- Findings are ranked and the top items have an owner and date.
- No change was made to production during the audit.

## Pitfalls
- Trusting documentation instead of checking the live system. Verify with real requests and consoles.
- Running active scanners against production without approval. That can trigger incidents or legal issues.
- Listing 80 equal findings. Rank them; teams act on the top five.
- Treating "backups enabled" as "restorable". Only a timed restore proves it.
- Forgetting third-party dependencies: DNS provider, CDN, email, payment provider status and failover.
