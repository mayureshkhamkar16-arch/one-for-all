---
name: latency-critical-systems
description: Engineers services for low and predictable tail latency with budgets, timeouts, hedging and host tuning; use when p99 or p99.9 latency matters to users.
category: devops
triggers: [low latency, tail latency, p99, latency budget, jitter, timeouts and retries, hedged requests, kernel tuning, gc pauses]
agents: [speed-engineer, benchmark-suite, observability-watchdog]
---
# Latency-Critical Systems

Requests meet an explicit tail-latency target under real load, with every hop budgeted, measured and protected from slow dependencies.

## When to use
- Trading, real-time bidding, gaming, voice and video, search or checkout paths with strict SLOs.
- p99 is many times p50 and users notice intermittent slowness.
- Fan-out services where one slow backend drags every response.

## Steps
1. Set the target as a percentile under load, for example p99 under 50 ms at 2x peak traffic, and split it into a budget per hop (edge, service, cache, database).
2. Measure correctly: histograms with fine buckets, load generators that avoid coordinated omission (open-model, constant arrival rate tools such as wrk2 or k6 constant-arrival-rate), and percentiles from the client side.
3. Timeouts on every network call, derived from the budget, and propagate deadlines downstream so work stops when the caller has given up.
4. Retries only for idempotent calls, with a retry budget (for example at most 10% extra load), jittered backoff, and never at multiple layers at once.
5. Hedged requests for read fan-outs: send a second request after the p95 delay and use whichever answers first; cap hedges to a small percentage.
6. Reduce work on the hot path: precompute, cache in-process with bounded size, avoid synchronous logging, batch and pipeline I/O, keep payloads small (binary encoding where it helps).
7. Keep connections warm: pools sized for peak, keep-alive, TLS session reuse, DNS cached.
8. Tame runtime pauses: tune or choose garbage collectors for low pause (for example ZGC or Shenandoah on the JVM, GOGC and memory limit in Go), avoid large heap churn, preallocate buffers.
9. Host tuning where it matters: dedicated or isolated CPU cores, CPU frequency governor set to performance, NUMA-aware placement, avoid noisy neighbors, disable swap for the process, and check NIC interrupt distribution. Change one thing at a time and benchmark.
10. Load shed and apply backpressure: reject early with a fast error when queues exceed a bound rather than letting latency explode.
11. Place compute near data and users; avoid cross-region calls on the request path.

## Checks (done when)
- p99 and p99.9 at target load are measured with an open-model load test and meet the target.
- Every outbound call has a timeout under its budget, verified in code review or config.
- Killing or slowing one dependency raises p99 only within the budget, not to the timeout ceiling.
- GC or runtime pause metrics stay under the agreed limit.
- Results are reproducible across three runs within a small variance.

## Pitfalls
- Reporting averages or server-side only percentiles hides queueing seen by clients.
- Retry storms: retries at every layer multiply load during an incident.
- Benchmarking on laptops or shared CI runners gives noisy, misleading numbers.
- Unbounded in-memory queues turn overload into multi-second latency instead of fast rejection.
- Tuning the kernel before fixing algorithmic or I/O hot spots in the code.
