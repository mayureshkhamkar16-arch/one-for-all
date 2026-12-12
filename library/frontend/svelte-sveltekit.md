---
name: svelte-sveltekit
description: Builds Svelte 5 components with runes and SvelteKit routes with load functions, form actions and adapters for fast full-stack apps.
category: frontend
triggers: [svelte, sveltekit, svelte 5 runes, svelte state, sveltekit load, form actions, sveltekit adapter]
agents: [slice-builder, language-reviewer, speed-engineer]
---
# Svelte 5 and SvelteKit

You ship SvelteKit routes that load data on the server, mutate through progressive form actions, and use Svelte 5 runes for clear reactivity.

## When to use
- Starting a SvelteKit app or adding routes.
- Migrating Svelte 4 components (`export let`, `$:`) to Svelte 5 runes.
- Deciding where data loads (server or universal) and how forms submit.
- Choosing a deployment adapter.

## Steps
1. Use runes for component state: `$state` for mutable values, `$derived` for computed values, `$effect` only for side effects touching the outside world, `$props` for inputs.
   ```svelte
   <script lang="ts">
     let { items }: { items: Item[] } = $props();
     let query = $state("");
     let visible = $derived(items.filter(i => i.name.includes(query)));
   </script>
   <input bind:value={query} />
   ```
2. Migrate old components with `npx sv migrate svelte-5`, then review each file by hand.
3. Structure routes under `src/routes`: `+page.svelte`, `+layout.svelte`, `+page.server.ts` for server-only loads and actions, `+page.ts` for universal loads, `+server.ts` for API endpoints, `+error.svelte` for errors.
4. Load secrets-dependent or database data in `+page.server.ts`; return plain serializable objects. Use `depends` and `invalidate` to refresh.
5. Handle mutations with form actions in `+page.server.ts`, validate input, and return `fail(400, { errors })` on invalid data. Add `use:enhance` from `$app/forms` for progressive enhancement.
6. Put auth checks in `hooks.server.ts` (`handle`) and attach the user to `event.locals`; still authorize inside each action.
7. Read environment values through `$env/static/private` or `$env/dynamic/private` on the server and the `public` variants on the client.
8. Choose rendering per route with `export const prerender`, `ssr` and `csr` options.
9. Pick an adapter for the target (`adapter-node`, `adapter-static`, or a platform adapter) and set it in `svelte.config.js`.
10. Type check with `npx sv check` or `svelte-check`, and build with `vite build`.

## Checks (done when)
- No `export let` or `$:` remains in migrated components.
- Forms work with JavaScript disabled and enhance when enabled.
- Private env and database modules are imported only from server files.
- Every action validates input and checks authorization.
- `svelte-check` reports zero errors and the build succeeds with the chosen adapter.

## Pitfalls
- Using `$effect` to sync one state into another causes extra renders and loops; use `$derived`.
- Importing `$env/static/private` from a universal `+page.ts` fails the build; move the load to `+page.server.ts`.
- Assuming `hooks.server.ts` protects actions automatically; re-check authorization in each action.
- Returning class instances or functions from server loads breaks serialization.
- Shared module-level stores on the server leak state between requests; keep per-request data in `locals` or context.
