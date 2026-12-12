# Nuxt: performance
Load with rules/nuxt.md when the task touches performance.

## Do
- Prerender static pages and use `isr` or `swr` in `routeRules` for semi-static ones.
- Load non-critical data with `useLazyFetch` or `lazy: true`.
- Shrink payloads with `pick` or `transform` on `useFetch`.
- Cache server work with `defineCachedEventHandler` or `defineCachedFunction` and a `maxAge`.
- Serve images through `<NuxtImg>` with `sizes` and a modern `format`.
- Self-host and subset fonts with `@nuxt/fonts`.
- Load heavy components lazily with the `Lazy` prefix and delay hydration with `hydrate-on-visible` (Nuxt 3.16 plus).
- Run independent requests in parallel inside one `useAsyncData` with `Promise.all`.
- Reuse cached data across navigations with `getCachedData`.
- Keep global plugins light; import heavy libraries where used.

## Avoid
- Large `useState` objects; they are serialised into every page.
- Client-only rendering for content pages.
- Sequential `await $fetch` waterfalls in setup.
- Importing large libraries in global plugins.

## Check
- `npx nuxi analyze`
- `npx lighthouse http://localhost:3000 --only-categories=performance`
- Measure the `__NUXT_DATA__` payload size in the page source of key routes.
