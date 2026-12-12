---
name: performance-profiling
description: Profiles CPU, wall time, I/O and queries in apps and services with sampling profilers and flame graphs to locate the real cause of slowness.
category: quality
triggers: [profiling, profile cpu, flame graph, why is it slow, slow endpoint, pprof, py-spy, slow query, hot path]
agents: [speed-engineer, debug-loop, observability-watchdog]
---
# Performance profiling

You know where time goes in the slow path, from a profile or trace taken under realistic conditions, and can name the function, query or wait that dominates it.

## When to use
- An endpoint, job, page or CLI command is slower than expected.
- CPU usage is high without an obvious reason.
- Before optimizing anything, to find the actual hotspot.
- A performance regression appeared between releases.

## Steps
1. Reproduce the slowness with a fixed input or request and a timing. Without a reproduction you cannot confirm a fix.
2. Decide what kind of slow it is: CPU-bound (high CPU), I/O or wait-bound (low CPU, high wall time), lock contention, or GC pressure. Check `top` or container metrics during the slow operation.
3. Use a sampling profiler, which is low overhead and safe for staging:
   ```bash
   py-spy record -o profile.svg --pid <PID>             # Python, running process
   py-spy top --pid <PID>
   node --cpu-prof app.js                              # Node, writes .cpuprofile
   go tool pprof -http=:8080 http://localhost:6060/debug/pprof/profile?seconds=30
   perf record -g -p <PID> && perf report              # native code on Linux
   ```
   For JVM use async-profiler or Java Flight Recorder.
4. Read the flame graph: wide frames are where time is spent. Look for your code under framework frames, and for unexpected wide frames such as JSON serialization, regex, logging or hashing.
5. For wait-bound slowness, use tracing instead: distributed traces (OpenTelemetry) show time per database call, HTTP call and queue wait. Look for sequential calls that could be parallel and repeated identical queries (N+1).
6. Database: enable the slow query log, then run `EXPLAIN ANALYZE` (PostgreSQL) or `EXPLAIN` (MySQL) on the top queries. Look for sequential scans on large tables, missing indexes, and row estimates far from actual.
7. Frontend: use the browser Performance panel to record the interaction; look for long tasks over 50 ms, layout thrashing and large script evaluation.
8. Write the finding: the dominant cost, its share of total time, evidence (profile screenshot or trace link), and the proposed fix.
9. After fixing, profile again under the same conditions and compare.

## Checks (done when)
- The slow case is reproducible with a recorded baseline time.
- A profile or trace from realistic load identifies the top cost and its percentage.
- The type of bottleneck (CPU, I/O, lock, GC) is stated with evidence.
- The after-fix profile shows the hotspot reduced and the timing improved.

## Pitfalls
- Profiling a debug build or dev server with hot reload. Profile production-like builds.
- Using instrumenting profilers that distort timings of small functions. Prefer sampling.
- Profiling with tiny data where everything is fast. Use realistic sizes.
- Looking at CPU profiles for a problem that is waiting on the network or database.
- Leaving profiling endpoints (such as pprof) publicly reachable. Bind them to localhost or protect them.
