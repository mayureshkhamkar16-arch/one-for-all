# JavaScript: performance
Load with rules/javascript.md when the task touches performance.

## Do
- Measure first: `performance.now()` around hot code, `node --cpu-prof` for Node, and the browser Performance panel for frontends.
- Keep the event loop free: move CPU-heavy work to `worker_threads` in Node or a Web Worker in the browser.
- Stream large data with `node:stream` and `pipeline()` instead of reading whole files into memory.
- Use `Map` and `Set` for lookups in loops instead of `array.find` or `array.includes` on large arrays.
- Run independent IO concurrently with `Promise.all`, and cap concurrency with a limiter such as `p-limit`.
- Reuse HTTP connections; Node 20 `fetch` (undici) keeps connections alive by default, so share one client.
- Cache expensive pure results with memoization keyed by stable inputs, and bound the cache size (for example `lru-cache`).
- Debounce or throttle high-frequency browser events (scroll, resize, input).
- Split frontend bundles with dynamic `import()` and check bundle size with a visualizer such as `rollup-plugin-visualizer`.
- Batch DOM reads before writes and use `requestAnimationFrame` for visual updates.
- Use `structuredClone` instead of `JSON.parse(JSON.stringify(x))` for deep copies.
- Compress responses (gzip or Brotli) and set cache headers on static assets.

## Avoid
- Sync APIs like `fs.readFileSync` or `crypto.pbkdf2Sync` in request handlers. Use the async versions.
- Building large strings or arrays with repeated spreading in loops (`acc = [...acc, x]`). Push to one array.
- `await` inside a loop for independent calls. Collect promises and await them together.
- Unbounded in-memory caches or listeners that are never removed. They leak memory.
- Importing whole libraries for one function (`import _ from 'lodash'`). Import the specific module or use built-ins.

## Check
- `node --cpu-prof app.js` then open the `.cpuprofile` in Chrome DevTools to confirm the hot function dropped.
- `npx autocannon -c 50 -d 20 http://localhost:3000/` shows throughput and p99 latency before and after.
- `npx clinic doctor -- node app.js` reports no event loop blocking.
