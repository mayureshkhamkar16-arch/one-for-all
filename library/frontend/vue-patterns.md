---
name: vue-patterns
description: Writes Vue 3 components with the Composition API, script setup, typed props and composables so state and reactivity stay correct.
category: frontend
triggers: [vue 3, composition api, script setup, vue composable, vue reactivity, defineprops, pinia, vue component]
agents: [language-reviewer, deep-modules, code-review-jury]
---
# Vue 3 Composition API Patterns

You end with small Vue 3 single file components using `<script setup lang="ts">`, typed contracts, composables for shared logic, and no reactivity leaks.

## When to use
- Building new Vue 3 components or migrating from the Options API.
- Reactivity bugs: values not updating, lost reactivity after destructuring.
- Logic duplicated across components or mixins.
- Setting up shared state with Pinia.

## Steps
1. Use `<script setup lang="ts">` for every new component. Declare contracts with macros:
   ```vue
   <script setup lang="ts">
   const props = withDefaults(defineProps<{ title: string; count?: number }>(), { count: 0 });
   const emit = defineEmits<{ (e: "select", id: string): void }>();
   const model = defineModel<string>();
   </script>
   ```
2. Pick reactive primitives deliberately: `ref` for any value (default choice), `reactive` only for objects you never replace, `computed` for derived values, `shallowRef` for large immutable data.
3. Keep reactivity when destructuring: use `toRefs(props)` or access `props.x` directly; in Vue 3.5+ destructured `defineProps` is reactive, but passing a destructured value into a function still needs a getter.
4. Use `watch` with explicit sources for side effects, and `watchEffect` only for short effects. Clean up with the `onCleanup` callback or `onWatcherCleanup` in 3.5+.
5. Extract shared logic into composables (`useXxx.ts`) that return refs and functions; accept `MaybeRefOrGetter` inputs and read them with `toValue`.
6. Put cross-component state in Pinia setup stores; use `storeToRefs(store)` when destructuring state.
7. Prefer props down and events up; use `provide`/`inject` with an `InjectionKey<T>` for deep trees only.
8. Use slots (including scoped slots) for layout flexibility instead of many config props.
9. Lint with `eslint-plugin-vue` (recommended config) and type check templates with `vue-tsc --noEmit` in CI.
10. Lazy load heavy components with `defineAsyncComponent` and route level `() => import(...)`.

## Checks (done when)
- All components use `script setup` with typed `defineProps` and `defineEmits`.
- `vue-tsc --noEmit` passes with no `any` in props.
- No component mutates a prop; two-way binding uses `defineModel` or emitted events.
- Every watcher or listener that allocates resources is cleaned up.
- Shared logic lives in composables, with zero mixins in new code.

## Pitfalls
- Destructuring a `reactive` object or a store without `toRefs`/`storeToRefs` breaks reactivity.
- Reassigning a `reactive` variable replaces the proxy and disconnects watchers; use `ref` when you replace whole objects.
- Deep watching large objects is expensive; watch a specific getter instead.
- `v-if` together with `v-for` on one element has confusing precedence; filter in a computed.
- Using array index as `:key` in reorderable lists corrupts component state.
