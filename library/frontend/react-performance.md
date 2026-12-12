---
name: react-performance
description: Profiles and fixes slow React rendering using the Profiler, memoization, virtualization and code splitting, guided by measured interaction latency.
category: frontend
triggers: [react slow, re-render, usememo, react profiler, virtualize list, react compiler, inp react, laggy input]
agents: [speed-engineer, benchmark-suite, qa-perf-a11y-master]
---
# React Rendering Performance

You find the components that actually cost time, cut wasted renders and heavy work, and prove the gain with before and after numbers.

## When to use
- Typing, scrolling or opening a panel feels laggy, or field data shows poor INP.
- A list or table with hundreds or thousands of rows renders slowly.
- Bundle size grew and first load got slower after adding features.
- Someone proposes wrapping everything in `memo` without evidence.

## Steps
1. Reproduce on a throttled profile: Chrome DevTools Performance panel with 4x CPU slowdown, production build (`npm run build` then serve), not dev mode.
2. Record with React DevTools Profiler; enable "Record why each component rendered". Note the slowest commits and their components.
3. Classify each hot spot:
   - Too many renders: parent state changes re-render large subtrees.
   - Expensive render: heavy computation, large lists, big markdown or chart work.
   - Long tasks outside React: JSON parsing, layout thrash, third party scripts.
4. Move state down: keep fast-changing state (input text, hover) in the smallest component that needs it, or lift content up as `children` so it is not re-rendered.
5. If the React Compiler is enabled in the build, let it memoize and remove manual `useMemo`/`useCallback` noise. Otherwise apply `memo`, `useMemo` and `useCallback` only where the Profiler shows a measurable saving.
6. Virtualize long lists with a windowing library (TanStack Virtual, react-window) so only visible rows mount.
7. Keep input responsive with `useTransition` or `useDeferredValue` for the expensive part (filtering results), leaving the input update urgent.
   ```tsx
   const deferred = useDeferredValue(query);
   const results = useMemo(() => search(items, deferred), [items, deferred]);
   ```
8. Split code at route and heavy widget level with `React.lazy` plus `<Suspense>`, and check the bundle with your bundler analyzer.
9. Move CPU-heavy pure work (parsing, diffing) to a Web Worker.
10. Re-measure with the same throttle and record numbers in the pull request.

## Checks (done when)
- Target interaction has a measured duration before and after, under 200 ms on the throttled profile.
- Profiler shows the edited subtree no longer re-renders on unrelated state changes.
- Lists over roughly 200 rows are virtualized or paginated.
- Production bundle for the route did not grow, or growth is justified in the PR.
- No new `memo` or `useMemo` exists without a Profiler reason.

## Pitfalls
- Profiling in development mode exaggerates cost; StrictMode and dev checks double some work. Always confirm in a production build.
- `memo` is defeated by new object, array or function props each render; fix the prop identity or the memo is useless.
- `useMemo` with a dependency that changes every render is pure overhead.
- Virtualized lists break find-in-page, anchor links and screen reader counts; provide `aria-rowcount` or pagination where that matters.
- Context with a frequently changing value re-renders every consumer; split it or use a selector-based store.
