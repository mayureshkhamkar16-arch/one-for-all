---
name: observability-stack
description: Instruments services with OpenTelemetry metrics, logs and traces and builds RED and USE dashboards; use when a system cannot answer why it is slow or failing.
category: devops
triggers: [observability, opentelemetry, prometheus, grafana, tracing, metrics, dashboards, red metrics, slo, otel collector]
agents: [observability-watchdog, devops-master, speed-engineer]
---
# Observability Stack

Every service emits correlated metrics, logs and traces, so an engineer can go from an alert to the failing request and line of code in minutes.

## When to use
- Launching a service, or a service exists with only ad hoc logs.
- Incidents take long because nobody can see where latency or errors come from.
- Defining SLOs and need trustworthy SLIs.

## Steps
1. Instrument with OpenTelemetry SDKs and auto-instrumentation for HTTP, gRPC, database and queue clients. Set `OTEL_SERVICE_NAME` and resource attributes `service.version` and `deployment.environment`.
2. Export OTLP to an OpenTelemetry Collector, not directly to vendors, so backends can change without code changes. In the collector add `memory_limiter` and `batch` processors and tail sampling if trace volume is high.
3. Metrics per service, RED for request paths: Rate, Errors, Duration (histograms, not averages). USE for resources: Utilization, Saturation, Errors (CPU, memory, disk, connection pools, queue depth).
4. Keep label cardinality bounded: route templates (`/users/{id}`), status class, method. Never user IDs, emails or raw URLs as metric labels.
5. Backends: Prometheus-compatible storage (Prometheus, Mimir, Thanos, VictoriaMetrics) for metrics; Loki, Elasticsearch or OpenSearch for logs; Tempo or Jaeger for traces; or a managed vendor.
6. Correlate: put `trace_id` and `span_id` in every log line; enable exemplars so a latency spike links to a trace.
7. Define SLIs and SLOs for user journeys, for example 99.9% of checkout requests succeed and 99% finish under 800 ms over 28 days.
8. Example PromQL for error ratio and p99:
```promql
sum(rate(http_server_request_duration_seconds_count{http_response_status_code=~"5.."}[5m]))
/ sum(rate(http_server_request_duration_seconds_count[5m]))

histogram_quantile(0.99, sum by (le) (rate(http_server_request_duration_seconds_bucket[5m])))
```
   Metric names vary by SDK and semantic convention version; check what your exporter emits.
9. Dashboards: one service overview (RED, saturation, deploy markers, dependencies), one per critical journey; keep them in git as code.
10. Set retention and sampling to budget: for example 100% of error traces, a small percentage of successful ones.

## Checks (done when)
- From an error alert, you can open a matching trace and its logs in under 2 minutes.
- Every service reports name, version and environment on all telemetry.
- No metric has unbounded cardinality (check series count per metric).
- SLO dashboards show current error budget burn.
- Dashboards and collector config are version-controlled.

## Pitfalls
- Average latency hides tail pain; use histograms and percentiles.
- High-cardinality labels can take down the metrics backend and multiply cost.
- Sampling away all error traces; keep errors and slow requests with tail sampling.
- Health check endpoints flooding traces and logs; filter them at the collector.
- Clock skew across hosts breaks trace timelines; run NTP or chrony everywhere.
