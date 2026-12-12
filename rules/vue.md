# Rules: Vue 3 (Composition API, Vite)

Load when the task touches Vue. Apply on top of the field skill, never instead of it.

- Vue 3.4 plus with Vite. Every component is `<script setup lang="ts">`; no Options API or mixins in new code.
- Type props and emits: `defineProps<{ ... }>()`, `defineEmits<{ ... }>()`; two-way binding with `defineModel()`.
- `ref` for state, `computed` for derived values, `watch` with explicit sources; `watchEffect` sparingly.
- Never mutate props; emit an event or use `defineModel`.
- Reuse logic in composables named `useThing` that accept `MaybeRefOrGetter` and return refs.
- Shared state in Pinia setup stores; read with `storeToRefs` to keep reactivity.
- `v-for` always with a stable `:key`; never `v-if` on the same element as `v-for`.
- Multi-word PascalCase component names; one component per `.vue` file.
- `v-html` only with sanitised content.
- `vue-tsc --noEmit` and ESLint with `eslint-plugin-vue` on every PR; tests in Vitest with Vue Test Utils.
