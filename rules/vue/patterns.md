# Vue: patterns
Load with rules/vue.md when the task touches patterns.

## Do
- Declare props with `defineProps<Props>()`; destructure reactively on Vue 3.5 plus, or use `withDefaults`.
- Declare emits with types: `defineEmits<{ save: [id: string] }>()`.
- Use `defineModel()` for `v-model` support (3.4 plus).
- Use `ref` for primitives and replaceable objects; use `toRefs` before destructuring a `reactive`.
- Derive with `computed`; keep side effects in `watch` with explicit sources and clean up with `onWatcherCleanup` (3.5).
- Write composables that accept `MaybeRefOrGetter` and read with `toValue`.
- Type `provide` and `inject` with an `InjectionKey<T>`.
- Write Pinia stores in setup style and read state with `storeToRefs`.
- Get template refs with `useTemplateRef('name')` (3.5).
- Pass content with slots and scoped slots instead of render props.
- Load heavy components with `defineAsyncComponent(() => import('./Chart.vue'))`.

## Avoid
- Mutating props. Emit an event or use `defineModel`.
- Mixins. Use composables.
- A global event bus. Use Pinia or `provide`.
- `deep: true` watchers on large objects. Watch the specific field.
- `$parent` and `$root` access.

## Check
- `npx eslint .` with `eslint-plugin-vue` flat `recommended` config.
- `npx vue-tsc --noEmit`
- Vue DevTools component inspector shows no unexpected reactive dependencies.
