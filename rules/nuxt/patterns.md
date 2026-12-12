# Nuxt: patterns
Load with rules/nuxt.md when the task touches patterns.

## Do
- Load page data with `useFetch('/api/items', { key: 'items', pick: ['id', 'name'] })` or `useAsyncData('key', () => $fetch(...))`.
- Call `$fetch` directly only in event handlers, actions and server code.
- Share SSR-safe state with `useState('cart', () => [])` or Pinia via `@pinia/nuxt`.
- Name server routes by method: `server/api/items.get.ts`, `server/api/items.post.ts`.
- Put server helpers in `server/utils` (auto-imported) and keep database access there.
- Write route middleware with `defineNuxtRouteMiddleware` and redirect with `navigateTo`.
- Split plugins by side with `.client.ts` and `.server.ts`.
- Set page meta with `definePageMeta` and SEO tags with `useSeoMeta`.
- Choose rendering per path in `routeRules`, for example `'/blog/**': { isr: 3600 }`, `'/admin/**': { ssr: false }`.
- Share config and components across apps with layers (`extends`).
- Handle errors with `error.vue`, `showError` and `clearError`.

## Avoid
- Touching `window` or `document` in setup without `import.meta.client` or `onMounted`.
- Module-level mutable state in server code; it leaks between requests.
- Calling `useFetch` inside event handlers or after `await` outside setup context.
- Heavy plugins that block hydration.

## Check
- `npx nuxi typecheck`
- `npx eslint .` with `@nuxt/eslint`.
- `npx nuxi analyze`
