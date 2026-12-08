# 43: OFA self-benchmarks

Entry: `python3 scripts/bench.py`. Agent: `agents/benchmark-suite.md`. Output: Markdown summary to stdout and raw JSON at `.ofa/bench/latest.json`.

## Why this exists

Readers want numbers before they trust the project. The right numbers, measured the same way every time, on the same prompt set, on the same gate list. No cherry-picking, no competitor comparison, no marketing copy.

## What gets measured

1. **Route timing**: p50 and p95 of `scripts/route.py` over a fixed 15-prompt sample set. Includes the full parse plus plan render, not just regex scoring.
2. **Lint wall-clock**: full tree walk with `scripts/lint_text.py .`. Catches regressions when the repo grows.
3. **Repo size**: KB, file count, agents count, commands count, references count. One line per metric.
4. **Gate pass rate**: `scripts/check_suite.py` passes over total. The target is 100 percent; drops signal rot.

## Sample prompts (fixed; do not edit)

The 15 prompts in `SAMPLE_PROMPTS` live in the script itself and cover: BUILD, INCIDENT, HARDEN, AUDIT, UPGRADE, RESEARCH, GUIDE across stacks (PHP, Next, WordPress, static, Node), with Hinglish mixed in.

Changing the sample set means publishing a note in CHANGELOG under the version where it changed. Comparing numbers across different sample sets is dishonest.

## Methodology

- Python `time.perf_counter` around each route call. The call runs 50 times per prompt; p50 is the median of all 750 samples, p95 is the 95th percentile.
- Lint runs three times; median wall-clock reported.
- Host class recorded: cloud container, laptop, CI; whichever the operator ran on.
- Warm-up: the first call is discarded on each prompt to let the Python import cache settle.

## Output shape

```
# OFA benchmarks

Date: 2026-12-08

- Route: p50 37.25 ms, p95 44.01 ms, over 15 prompts
- Lint full tree: 698.98 ms
- Repo size: 1890.3 KB across 470 files; 60 agents, 62 commands, 59 references
- Gate pass rate: 343/343 (100.0%)

Raw log: .ofa/bench/latest.json
```

The JSON carries the full per-prompt breakdown so a reader can inspect tail behaviour.

## What not to measure

- No "quality" score. Quality is domain-specific and subjective; the juries exist for that.
- No competitor numbers. OFA competes on breadth and honesty, not on punching down.
- No "before and after" claims without the samples and the commit range.
- No wall-clock on agent runs; those are model-bound and change with the serving backend.

## Honesty rules

- A benchmark with a smaller sample than 15 is a smoke test, not a benchmark; label it as such.
- Numbers get units always. "37 ms" never "37".
- A regression over 20 percent on route p95 or lint wall-clock blocks a release until investigated.
- Host class and sample set are quoted next to the numbers in the README; never numbers alone.
