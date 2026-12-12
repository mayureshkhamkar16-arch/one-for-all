---
name: benchmark-methodology
description: Designs trustworthy benchmarks with warmup, repetitions, controlled environment and statistical comparison, so performance claims are real and repeatable.
category: quality
triggers: [benchmark, benchmarking, microbenchmark, compare performance, is it faster, hyperfine, benchstat, perf measurement, benchmark noise]
agents: [benchmark-suite, speed-engineer]
---
# Benchmark methodology

Performance comparisons are made with controlled conditions, enough samples and a statistical test, so "faster" means measurably and repeatably faster, with the noise level stated.

## When to use
- Claiming a change makes code faster or slower.
- Choosing between two libraries, algorithms or configurations.
- Setting up performance regression checks in CI.
- Results from a quick timing look surprising or inconsistent.

## Steps
1. Define the question and the metric: latency per operation, throughput, memory allocated, startup time. Pick the inputs that match real usage (size, shape, distribution).
2. Use a proper harness, not ad hoc timers:
   ```bash
   hyperfine --warmup 3 --runs 20 'old-binary input.txt' 'new-binary input.txt'
   go test -bench=BenchmarkParse -benchmem -count=10 ./... > new.txt && benchstat old.txt new.txt
   pytest --benchmark-only                     # pytest-benchmark
   cargo bench                                 # criterion or built-in
   ```
   For JVM use JMH; for JavaScript use a harness with warmup such as tinybench or `vitest bench`.
3. Control the environment: same machine, AC power, no other heavy processes, fixed CPU governor if possible, same runtime version and flags, same data. Record all of it.
4. Warm up before measuring to exclude JIT compilation, cache filling and lazy initialization, unless cold start is the metric.
5. Prevent the compiler from removing work: consume results (Go `b.Loop` or a sink variable, JMH `Blackhole`, returning values).
6. Collect enough samples: at least 10 runs or until the confidence interval is narrow. Report median and spread (standard deviation or interquartile range), plus p95 and p99 for latency.
7. Compare with a statistical test: benchstat reports a p-value and delta; hyperfine reports mean plus or minus deviation. Treat differences inside the noise as no change.
8. Interleave or alternate runs of A and B to reduce drift from thermal throttling and background load.
9. Verify the result explains itself: profile both versions and confirm the faster one does less of the expected work.
10. Save the benchmark code, inputs, environment and raw results in the repo so anyone can reproduce.

## Checks (done when)
- The benchmark measures the operation users care about with realistic inputs.
- Warmup, run count and environment are recorded.
- Results include a spread measure, not just one number.
- A statistical comparison shows the change is outside noise, or the claim is withdrawn.
- Another person can rerun it and get results within the stated noise.

## Pitfalls
- Timing a single run with a wall clock. Noise can be larger than the effect.
- Benchmarking on a laptop on battery or a shared CI runner and trusting small differences.
- Dead code elimination making the benchmark measure nothing.
- Tiny inputs that fit in cache when real data does not. Test at production sizes too.
- Reporting averages for latency. Tail percentiles matter to users.
