---
name: benchmark-optimization-loop
description: Runs a measure, profile, change, re-measure loop on one performance target, keeping only changes that beat the baseline beyond noise.
category: quality
triggers: [optimize performance, make it faster, optimization loop, speed up, perf regression, tune hot path, reduce latency]
agents: [speed-engineer, benchmark-suite]
---
# Benchmark optimization loop

One performance target improves step by step, each kept change backed by a benchmark result outside noise and a profile that explains it, with correctness unchanged.

## When to use
- A specific path is too slow for a stated goal (for example p95 over 300 ms, build over 5 minutes).
- A performance regression needs to be won back.
- Tuning a hot loop, query, parser or serializer.
- An agent proposes "optimizations" that need proof.

## Steps
1. Set a numeric goal and stop condition: "parse 100 MB in under 2 s on the reference machine" or "p95 under 200 ms at 100 RPS".
2. Build a repeatable benchmark for exactly that target with realistic inputs (see benchmark methodology: warmup, 10 or more runs, spread). Save the baseline result to a file.
3. Make sure tests cover the code you will touch; optimization must not change outputs. Add a golden output check if needed.
4. Profile the baseline to find where time actually goes:
   ```bash
   go test -bench=BenchmarkParse -cpuprofile cpu.out && go tool pprof -top cpu.out
   py-spy record -o profile.svg -- python bench.py
   node --cpu-prof bench.js        # open the .cpuprofile in Chrome DevTools
   ```
5. Pick the single biggest cost. Form one hypothesis: "allocations in the tokenizer dominate" or "N+1 queries in the list endpoint".
6. Make one change addressing it. Typical wins in order of payoff: remove repeated work (cache, hoist out of loops, batch queries), better algorithm or data structure, fewer allocations and copies, I/O batching and streaming, then concurrency.
7. Rerun tests, then the benchmark. Compare to the current best with a statistical tool (`benchstat`, hyperfine output).
8. Keep the change only if the improvement is outside noise and tests pass. Otherwise revert. Log each attempt: hypothesis, change, result, kept or reverted.
9. Re-profile after each kept change; the hotspot moves.
10. Stop when the goal is met or remaining gains are inside noise. Add a CI benchmark or threshold so the gain is not lost.

## Checks (done when)
- The numeric goal is met on the reference setup, or the log shows why it cannot be with current design.
- Every kept change has a before and after measurement outside noise.
- Tests and golden outputs are unchanged.
- The attempt log records reverted ideas too.
- A regression guard exists in CI or a scheduled job.

## Pitfalls
- Optimizing without a profile, based on intuition. Measure where time goes first.
- Several changes at once, so you cannot tell which helped or hurt.
- Micro-optimizing code that is 2 percent of total time.
- Trading readability for a gain inside noise. Revert it.
- Benchmark inputs that do not match production, leading to wins that vanish in real use.
