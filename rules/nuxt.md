# Rules: Nuxt (3 and 4, Nitro)

Load when the task touches Nuxt. Extends `rules/vue.md`. Apply on top of the field skill, never instead of it.

- Nuxt 3.13 plus or Nuxt 4 on new work, TypeScript on; `nuxi typecheck` in CI.
- Fetch page data with `useFetch` or `useAsyncData` and a stable key; use `$fetch` only in event handlers and server code.
- SSR-safe shared state with `useState` or Pinia via `@pinia/nuxt`; never module-level mutable state.
- Server code under `server/` with `defineEventHandler`; validate input with `readValidatedBody` and `getValidatedQuery`.
- Secrets in private `runtimeConfig`, set by `NUXT_*` env vars; only `runtimeConfig.public` reaches the browser.
- Guard browser-only code with `import.meta.client` or `<ClientOnly>`; suffix plugins `.client.ts` or `.server.ts`.
- Rendering per route with `routeRules` (prerender, ISR, SWR, client-only).
- SEO with `useSeoMeta` and `useHead` on every page.
- Images with `@nuxt/image` and fonts with `@nuxt/fonts`.
- Lint with `@nuxt/eslint`; test with `@nuxt/test-utils` and Vitest.
