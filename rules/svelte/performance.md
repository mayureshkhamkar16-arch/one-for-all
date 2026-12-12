# Svelte: performance
Load with rules/svelte.md when the task touches performance.

## Do
- Prerender static routes with `export const prerender = true`.
- Stream slow data by returning un-awaited promises from server `load` and rendering them with `{#await}`.
- Use the `fetch` passed to `load` so SvelteKit inlines and deduplicates server responses.
- Start independent requests in parallel and call `await parent()` only after them.
- Set cache headers in `load` with `setHeaders({ 'cache-control': 'public, max-age=60' })`.
- Preload on intent with `data-sveltekit-preload-data="hover"`.
- Optimise images with `@sveltejs/enhanced-img` (`<enhanced:img>`).
- Hold large immutable data in `$state.raw` to skip deep proxies.
- Key each blocks so Svelte moves rows instead of recreating them.
- Load heavy components with dynamic `import()` when needed.
- Virtualise very long lists.

## Avoid
- Deep `$state` on huge arrays that never change in place.
- Awaiting `parent()` before your own fetches (waterfall).
- Global `fetch` inside `load`.
- Client-only rendering for content pages.

## Check
- `npx vite build` and review chunk sizes in the output.
- `npx lighthouse http://localhost:4173 --only-categories=performance`
- Chrome DevTools Performance panel with 4x CPU throttling on key interactions.
