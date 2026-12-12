# Vue: performance
Load with rules/vue.md when the task touches performance.

## Do
- Hold large immutable data in `shallowRef` and mark third-party instances with `markRaw`.
- Cache derived values with `computed` instead of methods called in templates.
- Render static parts once with `v-once`; skip unchanged rows with `v-memo`.
- Lazy load routes: `component: () => import('./views/Report.vue')`.
- Keep a bounded cache of toggled views with `<KeepAlive :max="10">`.
- Virtualise long lists with `@tanstack/vue-virtual` or `vue-virtual-scroller`.
- Use `v-show` for frequent toggles and `v-if` for rarely shown content.
- Pass stable props; avoid new object literals each render to child components.
- Debounce watchers that trigger network requests.
- Split vendor chunks through `build.rolldownOptions` (`rollupOptions` before Vite 8) chunk settings when measured.
- Analyse bundles with `rollup-plugin-visualizer`.

## Avoid
- Deep `reactive` over huge datasets.
- `v-for` over thousands of rows without virtualisation.
- Heavy expressions inside templates.
- Registering every component globally.

## Check
- Vue DevTools performance timeline for component render times.
- `npx vite build` with `rollup-plugin-visualizer` and review the largest chunks.
- `npx lighthouse http://localhost:4173 --only-categories=performance`
