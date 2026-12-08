# Postmortem: 5xx spike on api-prod, 2026-11-14

## Impact
- 21 minutes elevated 5xx (peak 2.3% of requests).
- 43 user support tickets.
- No data loss.

## Root cause
Recent deploy introduced a query on `events.user_id` without the matching index. Query planner fell back to a sequential scan on a 50M-row table at p95 latency 9 seconds, triggering timeouts and 5xx.

## Why it reached prod
- Migration safety check ran but did not flag the missing index because the NEW code path was in the app PR, not the migration PR. The two were reviewed separately.

## Action items (owners named)
- AI-01 [backend-data-master owner]: migration-safety agent now cross-references app PR query patterns against existing indexes. Done.
- AI-02 [devops-master owner]: `EXPLAIN ANALYZE` added to the pre-deploy gate for any new DB query. Due 2026-11-21.
- AI-03 [security-master owner]: WAF emergency-throttle shortcut documented in `docs/runbooks/5xx-spike.md`. Done (see runbook.md).

## What went well
- `/ofa-incident` chain contained within 3 minutes.
- Preserved logs let us find the root cause fast.
- Rollback was not needed (forward fix was cheap).

## What to improve
- Cross-PR dependency detection is now a gate, not a hope.
