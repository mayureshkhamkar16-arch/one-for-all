# Node.js: performance
Load with rules/node.md when the task touches performance.

## Do
- Profile with `node --cpu-prof app.js` and open the `.cpuprofile` in Chrome DevTools; heap with `node --heap-prof`.
- Watch event loop lag with `perf_hooks.monitorEventLoopDelay()` and alert above about 100 ms p99.
- Move CPU-heavy work to `node:worker_threads` or a worker pool such as `piscina`.
- Stream large files and responses with `pipeline()`; never `readFileSync` inside a request.
- Run independent awaits together with `Promise.all`; cap fan-out with `p-limit`.
- Size the DB pool (`pg` `max`) to what the database allows divided by instance count.
- Reuse HTTP connections; the global `fetch` in Node 20 plus keeps connections alive through undici.
- Cache hot reads with `lru-cache` and a `ttl`; always set `max`.
- Set `--max-old-space-size` to fit the container memory limit.
- Use all cores with several processes behind a load balancer or `node:cluster`.
- Paginate large responses instead of `JSON.stringify` on huge arrays.
- Load test before and after with `autocannon`.

## Avoid
- `await` inside a loop for independent calls. Batch them.
- Sync APIs on the request path: `fs.*Sync`, `crypto.pbkdf2Sync`, `zlib.*Sync`.
- Unbounded in-memory maps used as caches. They leak.
- Regexes with catastrophic backtracking on input.
- Logging at debug level with string building in hot paths.

## Check
- `npx autocannon -c 100 -d 30 http://localhost:3000/`
- `node --cpu-prof app.js` then inspect the profile flame chart.
- `node --heapsnapshot-signal=SIGUSR2 app.js` and compare two snapshots for leaks.
