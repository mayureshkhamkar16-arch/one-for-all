---
name: load-testing
description: Plans and runs load, stress and soak tests with clear SLO thresholds to find capacity limits and bottlenecks before real traffic does.
category: quality
triggers: [load test, stress test, soak test, k6, capacity test, performance test, how many users, throughput test, rps]
agents: [speed-engineer, benchmark-suite, observability-watchdog]
---
# Load testing

You know how much traffic the system handles within its latency and error targets, where it breaks first, and whether it degrades gracefully, backed by repeatable test scripts.

## When to use
- Before a launch, sale or campaign with an expected traffic spike.
- After an architecture change: new database, cache, queue or hosting.
- Setting autoscaling limits or capacity budgets.
- Investigating slowdowns that only appear under concurrency.

## Steps
1. Define targets from real or expected data: peak requests per second, concurrent users, the mix of endpoints, and SLOs such as p95 under 500 ms and error rate under 1 percent.
2. Choose the test type: load (expected peak), stress (ramp past peak until failure), spike (sudden jump), soak (expected load for 2 to 8 hours to find leaks).
3. Use a production-like environment with the same instance sizes and realistic data volumes. Never load test production or third parties without written approval.
4. Write a script with realistic flows and think time. k6 example:
   ```js
   import http from 'k6/http';
   import { check, sleep } from 'k6';
   export const options = {
     stages: [{ duration: '2m', target: 50 }, { duration: '5m', target: 200 }, { duration: '2m', target: 0 }],
     thresholds: { http_req_duration: ['p(95)<500'], http_req_failed: ['rate<0.01'] },
   };
   export default function () {
     const res = http.get(`${__ENV.BASE_URL}/api/products`);
     check(res, { 'status 200': (r) => r.status === 200 });
     sleep(1);
   }
   ```
5. Run with `k6 run -e BASE_URL=https://staging.example.com load.js`. Run the load generator outside the system under test so it does not steal CPU.
6. Watch server-side metrics during the run: CPU, memory, DB connections and slow queries, queue depth, cache hit rate, GC pauses, error logs.
7. Find the knee: the load where latency rises sharply or errors appear. That is the practical capacity, not the crash point.
8. Fix the first bottleneck (often DB queries, connection pool size, N+1 calls, missing cache, synchronous external calls), then rerun the same script.
9. Store scripts in the repo and run a short smoke load test in CI or nightly to catch regressions.

## Checks (done when)
- Targets and SLOs are written down before the test runs.
- The script fails automatically when thresholds are breached.
- Results report RPS, p50, p95, p99 and error rate at each stage, plus the identified bottleneck.
- The system meets SLOs at expected peak with headroom (commonly 1.5 to 2 times).
- A soak run shows flat memory and stable latency over time.

## Pitfalls
- Testing only one endpoint with no think time. Real traffic mixes reads, writes and pauses.
- A single load generator that saturates its own CPU or network, producing fake limits.
- Ignoring caches: all requests for the same item hit cache and look fast. Vary IDs and inputs.
- Looking at averages. Use percentiles; averages hide the slow tail users feel.
- Forgetting rate limits, WAF or autoscaling cooldowns that differ between staging and production.
