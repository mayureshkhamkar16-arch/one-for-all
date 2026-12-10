# 65: Speed engine (find what is slow, make it fast, prove nothing changed)

Entry: `python3 scripts/speed.py <scan|profile|record|check|bench|gate|restore|hook>`. Agent: `agents/speed-engineer.md`. Command: `/ofa-speed`. Hook: PostToolUse on every Edit and Write.

## Why

Vibe-coded apps get slow in a few predictable ways: one database or API call per item in a loop, blocking file or process calls inside request handlers, React effects that run on every render, quadratic lookups, heavy imports, images that all load at once. A model asked to "make it faster" often rewrites code and calls it done because it compiles. Done here means two things, both measured: the new code gives the same answers as the old code on every case, and it is faster.

## Three layers

| Layer | When it runs | What it does |
|---|---|---|
| Hook | after every Edit or Write, automatically | scans the edited file; `fix` level patterns go back to the model as a blocking reason so it fixes them in the same turn; `advise` level ones are added as context |
| Scan | `speed.py scan PATH` | the same rules across a whole project; `--fix` applies the safe fixes (lazy images and iframes) |
| Gate | `speed.py record`, then `gate` | proves a rewrite of one function or command: same answers, fresh inputs agree with the saved original, measured speed-up |

## Rules

| Rule | Level | Pattern | Fix |
|---|---|---|---|
| SP-01 | fix | I/O awaited inside a loop (fetch, axios, ORM and DB clients, requests, httpx, Django ORM, PHP DB calls): N+1 | `Promise.all(items.map(...))` or `asyncio.gather` keeps order and per-item results; for big lists one IN query plus a map that restores order and missing items |
| SP-03 | fix | sync file or process calls inside request handlers; `time.sleep`, `requests`, `urlopen` inside `async def` | the async form |
| SP-07 | fix | `useEffect` / `useLayoutEffect` without a dependency array | pass `[]` or the values it reads |
| SP-02 | advise | regex with a fixed pattern compiled in a loop | hoist it; engines cache patterns, so measure before calling it a win |
| SP-04 | advise | whole lodash, moment, or `import * as` icon packs | per-method imports, Intl, date-fns, dayjs |
| SP-05 | advise | `JSON.parse(JSON.stringify(x))` | `structuredClone` |
| SP-06 | advise | `.includes` / `.indexOf` / `.find` on a collection inside a loop or filter | a Set or Map built once (reference 23) |
| SP-08 | advise | images after the first, and iframes, without `loading` | `loading="lazy" decoding="async"` (safe fix) |
| SP-09 | advise | script in `<head>` without defer, async or module | `defer` |
| SP-10 | advise | `list.pop(0)` / `insert(0, x)` | `collections.deque` |
| SP-11 | advise | regex built from a variable inside a loop | cache per distinct pattern |

Only rules whose cost was measured and whose fix keeps behavior are `fix` level. SP-02 was measured: hoisting `new RegExp("literal")` out of a Node loop gave 0.95x (V8 caches the compiled pattern), so it stays advice.

Escape: `ofa-speed: ok <reason>` on the line, or on a comment-only line just above, when the slow form is required (each call depends on the previous one, a rate limit forbids parallel calls). Turn the hook off with `OFA_SPEED=off` or all hooks with `OFA_HOOK_PROFILE=off`.

## The gate (how a speed-up is proven)

1. `profile -- CMD` runs the real command with the CPU profiler (Node through `NODE_OPTIONS=--cpu-prof`, Python through cProfile) and lists functions by self time, with library and runtime frames tagged. A run that is mostly waiting is called out: faster code will not help, round trips will.
2. `record NAME --fn FILE:FUNC --inputs CASES.jsonl` runs the original twice (it must answer the same both times), saves every answer (return value with type markers for NaN, -0, Dates, Maps, Sets, tuples and objects; error type and message; the arguments after the call; what it printed), times it, and keeps a copy of the source. `--cmd "COMMAND"` does the same for a whole script or CLI (stdout and exit code per case).
3. The rewrite happens.
4. `gate NAME` passes only when all of these hold:
   - every recorded case gives the same answer, compared exactly (key order and float bits included);
   - fresh inputs (recorded arguments with one change each: a number nudged, a string cut, a list reordered) give the same answer from the saved original and the new code, run side by side. A rewrite that memorised the recording fails here. `--fresh 0` turns this off and the verdict says so;
   - the new code is at least `--min-speedup` (default 1.1x) faster: for `--fn`, both versions are timed in the same session, interleaved, best of three passes per process; for `--cmd`, against the timing saved at record;
   - no `fix` level pattern is left in the file.
5. `restore NAME` puts the recorded original back after three failed rewrites.

`gate` writes `.ofa/speed/NAME/gate.json` and `reports/harden-speed-NAME.json` (merge_reports schema, gate `G-speed`).

## Limits (stated, not hidden)

- `--fn` covers Python and JavaScript modules (TypeScript where the installed Node strips types, 22.18 and later). Functions that need live services, the clock or randomness must get those as arguments or be recorded with `--cmd` against a fixed fixture.
- `--cmd` compares stdout and the exit code, not stderr or files written; record from a fixture whose output files are stale so a no-op cannot pass.
- Timing on a busy machine is noise: run the gate when nothing else builds, twice when the margin is thin.

## Swarm performance checks

`scripts/swarm.py run` also measures what users feel on the live app: time to first byte, compression, page weight, total JavaScript, render-blocking scripts, caching headers on static assets, images without dimensions or lazy loading, and request count (reference 57).
