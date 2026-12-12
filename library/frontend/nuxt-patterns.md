---
name: nuxt-patterns
description: Builds Nuxt apps with correct data fetching, server routes, rendering modes and runtime config so pages hydrate cleanly and stay fast.
category: frontend
triggers: [nuxt, usefetch, useasyncdata, nuxt server route, nitro, nuxt ssr, hydration mismatch, runtime config]
agents: [slice-builder, speed-engineer, security-master]
---
# Nuxt Application Patterns

You build Nuxt pages that fetch once on the server, hydrate without mismatch, pick a rendering mode per route, and keep secrets on the server.

## When to use
- Starting or extending a Nuxt 3 or 4 app.
- Data is fetched twice (server then client) or pages flash empty.
- Hydration mismatch warnings appear in the console.
- Deciding between SSR, static, SPA or hybrid rendering per route.

## Steps
1. Follow the directory conventions: `pages/` for routes, `components/` and `composables/` auto-imported, `middleware/` for route guards (these live under `app/` in Nuxt 4), and `server/api/` and `server/routes/` at the project root for Nitro handlers.
2. Fetch page data with `useFetch` or `useAsyncData`, not raw `$fetch` in `setup`, so the server payload is reused on hydration.
   ```ts
   const { data, status, error, refresh } = await useFetch("/api/products", {
     query: { page }, key: "products",
   });
   ```
3. Use `$fetch` for user-triggered actions (form submit, button click) where hydration reuse does not apply.
4. Pass `lazy: true` for non-critical data and render a placeholder based on `status`.
5. Write server endpoints with `defineEventHandler`; validate input with `readValidatedBody` or `getValidatedQuery` and a schema, and throw `createError({ statusCode, statusMessage })` on failure.
6. Configure secrets in `runtimeConfig` (server only) and public values in `runtimeConfig.public`; override them per environment with `NUXT_` prefixed variables.
7. Set rendering per route with `routeRules` in `nuxt.config`: `prerender: true` for marketing pages, `swr` or `isr` for catalog pages, `ssr: false` for client-only dashboards.
8. Wrap browser-only widgets in `<ClientOnly>` and guard browser APIs with `import.meta.client`.
9. Share state with `useState(key, init)` for SSR-safe singletons or Pinia via its Nuxt module; never use module-level mutable variables for per-user state.
10. Set head and SEO tags with `useSeoMeta` and `useHead`.
11. Run `nuxi typecheck` and `nuxi build`, then preview the output with `nuxi preview`.

## Checks (done when)
- No hydration mismatch warnings on any route in a production preview.
- Network tab shows page data is not re-fetched on the client after SSR.
- Secrets appear only in non-public `runtimeConfig` and never in the client bundle.
- Every server route validates input and returns typed errors.
- `routeRules` documents the rendering mode for each route group.

## Pitfalls
- Module-level `let` state on the server leaks data between users; use `useState` or request context.
- Rendering `Date.now()`, random ids or locale-dependent formatting in SSR causes mismatches; compute on the client or pass from the server.
- Duplicate `key` values in `useAsyncData` share cached data across unrelated calls.
- Calling `useFetch` inside event handlers creates reactive watchers each time; use `$fetch` there.
- Putting API keys in `runtimeConfig.public` ships them to every browser.
