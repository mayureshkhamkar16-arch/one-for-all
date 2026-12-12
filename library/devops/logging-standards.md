---
name: logging-standards
description: Defines structured JSON logging with levels, correlation IDs, redaction and retention; use when log output is inconsistent, noisy, costly or leaks data.
category: devops
triggers: [logging, structured logs, json logs, log levels, correlation id, pii in logs, log retention, log redaction]
agents: [observability-watchdog, security-master, backend-data-master]
---
# Logging Standards

Every service writes consistent structured logs that are searchable, correlated with traces, free of secrets and personal data, and affordable to keep.

## When to use
- Starting a service or standardizing many services.
- Searching logs during incidents is slow because formats differ.
- A review finds tokens, passwords or personal data in logs.
- Log ingestion cost is growing faster than traffic.

## Steps
1. Write JSON to stdout, one event per line; let the platform ship it (Fluent Bit, Vector, OpenTelemetry Collector). Do not write log files inside containers.
2. Standard fields on every line:
```json
{"timestamp":"2026-01-15T10:22:03.120Z","level":"error","service":"checkout",
 "version":"1.8.2","env":"prod","trace_id":"<TRACE_ID>","span_id":"<SPAN_ID>",
 "request_id":"<REQUEST_ID>","event":"payment_declined","message":"card declined",
 "http.route":"/api/pay","duration_ms":182}
```
   Timestamps in UTC ISO 8601 with milliseconds. Use OpenTelemetry semantic convention names where they exist.
3. Levels with clear meaning: `error` needs attention, `warn` unexpected but handled, `info` business events and lifecycle, `debug` off in production by default and switchable at runtime.
4. Log events, not prose: a stable `event` name plus fields, so queries do not depend on message wording.
5. Propagate a request or correlation ID from the edge (accept the incoming header or generate one) and include `trace_id` from the active span.
6. Redact at the source with an allowlist of fields for request logging; never log passwords, tokens, full card numbers, session cookies or authorization headers. Mask emails and phone numbers where not needed.
7. Log errors once at the boundary that handles them, with the stack trace in a field, not on every layer that rethrows.
8. Control volume: sample repetitive success logs, drop health-check logs, and rate-limit identical errors.
9. Set retention by class, for example 7 to 30 days hot for application logs, longer in cheap storage for audit logs, as required by your legal and contract obligations.
10. Separate audit logs (who did what, when) into an append-only store with restricted access.

## Checks (done when)
- Every service's logs parse as JSON and contain the standard fields.
- A query by `trace_id` returns log lines from all services on that request.
- An automated test or scanner finds no secrets or full card numbers in a sample of production logs.
- Debug level can be enabled for one service without a redeploy.
- Daily log volume per service is tracked against a budget.

## Pitfalls
- Logging whole request or response bodies leaks personal data and explodes volume.
- Multi-line stack traces split into separate events when not in a JSON field.
- String-concatenated messages with variable data make grouping and alerting impossible.
- Logging inside hot loops at info level costs more than the feature.
- Different field names (`userId`, `user_id`, `uid`) across services break cross-service queries; publish a field dictionary.
