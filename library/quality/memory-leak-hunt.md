---
name: memory-leak-hunt
description: Confirms and locates memory leaks by comparing heap snapshots over time, finding what retains objects, and verifying the fix with a soak run.
category: quality
triggers: [memory leak, out of memory, oom, heap growth, memory keeps growing, heap snapshot, retained memory, high memory usage]
agents: [debug-loop, speed-engineer, observability-watchdog]
---
# Memory leak hunt

A suspected leak is confirmed or ruled out with data, the retaining reference is found, and a fix is proven by memory staying flat under sustained load.

## When to use
- Process memory grows steadily until restart or OOM kill.
- Containers get killed with exit code 137 or OOMKilled status.
- A browser tab gets slower and heavier the longer it stays open.
- Latency rises over hours along with GC time.

## Steps
1. Confirm the pattern from metrics: resident memory over hours or days under steady traffic. A real leak keeps rising after GC; a cache warming up rises then plateaus.
2. Reproduce locally or in staging with a repeatable load loop that exercises the suspect flow many times.
3. Take heap snapshots at intervals under the same load, after forcing or waiting for GC:
   - Node: start with `node --inspect app.js`, take snapshots in Chrome DevTools Memory panel, or send a signal when started with `--heapsnapshot-signal=SIGUSR2`.
   - Python: `tracemalloc.start()`, then compare `tracemalloc.take_snapshot()` results with `snapshot.compare_to(old, 'lineno')`.
   - Go: `go tool pprof -http=:8080 http://localhost:6060/debug/pprof/heap`, compare two profiles with `-base`.
   - JVM: heap dump with `jcmd <pid> GC.heap_dump file.hprof`, analyze with Eclipse MAT.
   - Native: `valgrind --leak-check=full ./app` or AddressSanitizer builds.
   - Browser: DevTools Memory panel, snapshot before and after repeating an action, use the comparison view.
4. Compare snapshots: sort by objects whose count grows with each iteration. Note the type and allocation site.
5. Follow the retainer path to the root: what still holds a reference. Common culprits:
   - Unbounded caches or maps keyed by request, user or ID.
   - Event listeners, subscriptions, intervals and timers never removed.
   - Closures capturing large objects.
   - Global arrays used as queues or logs.
   - Goroutines or threads blocked forever, holding their stacks.
   - Detached DOM nodes still referenced from JavaScript.
6. Fix the owner: bound caches (LRU with max size and TTL), remove listeners on cleanup, cancel timers and contexts, close resources.
7. Run a soak test for several hours at steady load and check memory stays flat after warmup.
8. Add a memory metric alert (for example sustained growth or above 80 percent of the limit) so recurrence is caught early.

## Checks (done when)
- Growth is confirmed with snapshots, not only total memory graphs.
- The retaining reference chain is identified and documented.
- After the fix, a soak run shows flat memory after warmup.
- Alerts exist for memory growth or near-limit usage.

## Pitfalls
- Raising the memory limit or scheduling restarts and calling it fixed.
- Taking snapshots without GC in between, mistaking garbage for leaks.
- Comparing snapshots from different load levels.
- Assuming the language runtime leaks. It is nearly always application references.
- Running heap dumps on production without considering pause time and sensitive data in the dump.
