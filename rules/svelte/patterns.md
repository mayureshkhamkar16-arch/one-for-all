# Svelte: patterns
Load with rules/svelte.md when the task touches patterns.

## Do
- Declare state with `let count = $state(0)` and derive with `$derived(count * 2)` or `$derived.by(() => ...)`.
- Return a cleanup function from `$effect` when it subscribes to something.
- Type props with an interface: `let { items, onselect }: Props = $props();`.
- Pass markup as snippets (`{#snippet row(item)}`) and render with `{@render row(item)}`; children arrive as the `children` snippet.
- Share reactive state through `.svelte.ts` modules that export classes or objects with `$state` fields.
- Use `setContext` and `getContext` for subtree state instead of module globals on the server.
- Load page data in `+page.ts` or `+page.server.ts` and read it from `let { data } = $props()`.
- Mutate with form actions and progressive enhancement via `use:enhance`.
- Read page state from `$app/state` (SvelteKit 2.12 plus) instead of `$app/stores`.
- Group routes with layout groups such as `(app)` and `(marketing)`.
- Import shared code through the `$lib` alias (`#lib` subpath import in SvelteKit 3).

## Avoid
- `$effect` to sync one piece of state into another. Use `$derived`.
- `export let`, `$:` and stores in new runes-mode components.
- Module-level mutable state in server code; it is shared between requests.
- `on:click` style directives in runes mode.

## Check
- `npx svelte-check --fail-on-warnings`
- `npx eslint .` with `eslint-plugin-svelte`.
- `npx sv migrate svelte-5` for components still on legacy syntax.
