# Incident timeline

## 2026-11-14 UTC

- 14:03  PagerDuty S1 fires: 5xx rate > 2% for 5 minutes on api-prod.
- 14:04  Engineer on call acks; opens status page.
- 14:05  `/ofa-incident S1 5xx spike` invoked. Chain: CONTAIN -> PRESERVE -> ROTATE.
- 14:06  CONTAIN: traffic shed to 50% via WAF rule (existing). 5xx drops to 0.8%.
- 14:08  PRESERVE: pod logs + last deploy diff copied to `.ofa/incidents/2026-11-14/`.
- 14:10  ROTATE: incident channel opened; backup owner paged.
- 14:14  Root cause: recent deploy's new query path hits a missing index on `events.user_id`. Confirmed via `pg_stat_statements` on the preserved snapshot.
- 14:18  Mitigation: `CREATE INDEX CONCURRENTLY` on the index. 2-minute create on 50M-row table.
- 14:21  5xx rate back to baseline (0.02%).
- 14:24  WAF throttle removed.
- 14:30  Postmortem opened (see postmortem.md).
