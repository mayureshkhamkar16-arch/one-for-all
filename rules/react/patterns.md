# React: patterns
Load with rules/react.md when the task touches patterns.

## Do
- Compose with `children` and render props before adding configuration props.
- Extract reused stateful logic into custom hooks named `useThing`.
- Derive values during render; do not mirror props into state with an effect.
- Model async state as a discriminated union: `{ status: "loading" } | { status: "error"; error } | { status: "ok"; data }`.
- Use `useReducer` when state transitions depend on each other.
- Fetch through a framework loader or TanStack Query, keyed by every input the request uses.
- Split contexts by concern and memoise the value object.
- Put error boundaries (`react-error-boundary`) and `Suspense` at route and widget edges.
- Reset a subtree by changing its `key` instead of writing reset effects.
- Use `useId` for label and description ids.
- Subscribe to external stores with `useSyncExternalStore`.
- Colocate component, styles, tests and stories by feature folder.

## Avoid
- `useEffect` to compute derived data. Compute it inline or with `useMemo`.
- Declaring components inside other components: they remount every render.
- Array index as key on lists that reorder, insert or delete.
- Prop drilling through five levels. Use composition or a focused context.
- Components over about 250 lines. Split by responsibility.

## Check
- `npx eslint .` with `react-hooks/rules-of-hooks` as error and `react-hooks/exhaustive-deps` as warn or error.
- `npx tsc --noEmit`
- Run in `<StrictMode>` in development to expose impure renders and missing effect cleanups.
