# React: performance
Load with rules/react.md when the task touches performance.

## Do
- Measure with the React DevTools Profiler or `<Profiler onRender>` before memoising.
- Split routes with `React.lazy(() => import("./Page"))` inside `Suspense`.
- Add `memo`, `useMemo` and `useCallback` where the Profiler shows wasted renders, or adopt the React Compiler.
- Virtualise lists over about 100 rows with `@tanstack/react-virtual` or `react-window`.
- Keep typing responsive with `useTransition` or `useDeferredValue` around expensive updates.
- Keep state as close to its consumers as possible so updates re-render less.
- Start independent fetches in parallel at the route level to avoid waterfalls.
- Give images `width`, `height` and `loading="lazy"` below the fold.
- Debounce inputs that trigger network requests.
- Track field data with `web-vitals` (`onLCP`, `onINP`, `onCLS`).
- Import per function (`lodash-es/debounce`) and check bundle size on every dependency change.

## Avoid
- One app-wide context whose value changes often. Every consumer re-renders.
- Passing fresh object or array literals to memoised children.
- Heavy computation in render without memoisation.
- Fetching in nested children one after another.
- Importing entire icon or utility libraries.

## Check
- React DevTools Profiler: record the slow interaction and read the flame graph.
- `npx source-map-explorer dist/assets/*.js`
- `npx lighthouse https://localhost:5173 --only-categories=performance`
