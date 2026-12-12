---
name: content-hash-cache
description: Caches expensive results under a hash of all inputs so identical work is reused and changes invalidate automatically; use for builds and pipelines.
category: architecture
triggers: [content hash, content addressable, cache key, build cache, memoize by hash, deterministic cache, incremental build]
agents: [speed-engineer, ci-pipeline, benchmark-suite]
---
# Cache by content hash

Results are stored under a key computed from the exact inputs (files, parameters, tool versions), so a repeat run with the same inputs is a cache hit and any real change misses without manual invalidation.

## When to use
- Builds, tests, image processing, code generation or ML feature steps repeat on unchanged inputs.
- CI time is dominated by work that did not change.
- Time-based cache expiry serves stale results or discards valid ones.
- Several machines or runs should share computed artefacts.

## Steps
1. List every input that can change the output: source files, config files, environment variables that matter, command arguments, tool and library versions, platform (OS, CPU architecture).
2. Build the key deterministically:
   - Hash each file's bytes (SHA-256), sorted by normalised relative path.
   - Hash a canonical serialisation of parameters (sorted keys JSON).
   - Include tool version strings and a manual `CACHE_SCHEMA` number you bump when the output format changes.
   - Final key: SHA-256 over all the above.
   ```bash
   find src -type f -print0 | sort -z | xargs -0 sha256sum | sha256sum
   ```
3. Store outputs under the key in a content-addressed store (local directory, object storage bucket, or your build tool's remote cache). Write to a temp name, then rename atomically so readers never see partial results.
4. On lookup: compute the key; on hit, restore outputs and skip work; on miss, run, then store. Log hit or miss with the key.
5. Keep inputs explicit: the step must read only declared inputs. Undeclared inputs (current time, network calls, absolute paths) break correctness.
6. Make outputs reproducible: strip timestamps, fix file ordering, set locale and timezone, so identical inputs produce identical bytes.
7. Bound storage: least-recently-used eviction or a size cap; outputs are always reproducible, so eviction is safe.
8. In CI, use the platform cache action or build tool remote cache with the computed key, and a restore key prefix for partial reuse only where outputs are additive (dependency caches).
9. Measure hit rate and time saved per step; investigate steps with low hit rates for hidden inputs.

## Checks (done when)
- Running the same step twice on unchanged inputs is a cache hit the second time.
- Changing any single declared input (a file, a version, a parameter) causes a miss.
- Two machines produce the same key for the same inputs.
- Writes are atomic; a killed run leaves no corrupt entry.
- Hit rate and time saved are reported.

## Pitfalls
- Hashing file modification times instead of contents: touched files miss, changed ones may hit.
- Forgetting tool versions in the key: an upgraded compiler serves old outputs.
- Caching non-deterministic steps (network fetch without pinned versions): pin or exclude them.
- Absolute paths in keys or outputs: keys differ across machines. Normalise to relative paths.
- Caching secrets or credentials inside artefacts in a shared cache: exclude them.
