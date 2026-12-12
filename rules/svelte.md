# Rules: Svelte 5 and SvelteKit 2

Load when the task touches Svelte. Apply on top of the field skill, never instead of it.

- Svelte 5 with runes and SvelteKit 2 on new work; TypeScript via `<script lang="ts">`.
- State with `$state`, derived values with `$derived`, side effects with `$effect` only for external systems.
- Props with `let { title, onsave } = $props()`; two-way props marked `$bindable()`.
- Event attributes (`onclick={...}`) and callback props instead of `on:` directives and `createEventDispatcher`.
- Snippets and `{@render ...}` instead of slots.
- Keyed each blocks: `{#each items as item (item.id)}`.
- Data in `load` functions; mutations in form actions with `use:enhance`.
- Server-only code in `$lib/server` and `+page.server.ts`; private env through `$env/static/private` or `$env/dynamic/private`.
- `{@html}` only with sanitised content.
- `svelte-check` and ESLint with `eslint-plugin-svelte` on every PR; Vitest and Playwright for tests.
