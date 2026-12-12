---
name: react-patterns
description: Structures React components, hooks and data flow with modern patterns so UI code stays predictable, testable and easy to change.
category: frontend
triggers: [react component, custom hook, react patterns, useeffect, lift state, compound component, react refactor, props drilling]
agents: [language-reviewer, deep-modules, code-review-jury]
---
# React Component and Hook Patterns

You end with components that own one job, derive instead of sync state, keep effects for real external systems, and expose small prop APIs.

## When to use
- Starting a new feature or screen in a React 18 or 19 codebase.
- A component has grown past roughly 200 lines or juggles several unrelated states.
- Bugs come from stale state, double fetches or effects that fight each other.
- Reviewing a pull request that adds hooks, context or render props.

## Steps
1. Split by responsibility: data loading, state, and presentation. Presentational components take props and render; they never fetch.
2. Derive values during render instead of mirroring them in state. If a value can be computed from props or other state, compute it.
   ```tsx
   const visible = items.filter(i => i.name.includes(query)); // no useState + useEffect pair
   ```
3. Use `useEffect` only to sync with something outside React (subscriptions, timers, DOM APIs, non-React widgets). Event-driven work goes in the event handler.
4. Return a cleanup from every effect that subscribes, sets a timer or opens a connection. Test it by enabling `<StrictMode>`, which mounts, unmounts and remounts in development.
5. Reset state with a `key` when the identity changes (`<Profile key={userId} />`) rather than an effect that clears fields.
6. Extract a custom hook (`useXxx`) when two components share stateful logic. Hooks return values and callbacks, not JSX.
7. Choose the composition tool by need:
   - `children` and slots for layout wrappers.
   - Compound components with context (`<Tabs><Tabs.List/><Tabs.Panel/></Tabs>`) for widgets with shared internal state.
   - Controlled plus uncontrolled support (`value`/`defaultValue`/`onChange`) for reusable inputs.
8. Keep context narrow: one context per concern, and split rarely changing values (theme, user) from fast changing ones (form drafts).
9. Fetch server data with a cache library or framework loader (TanStack Query, SWR, Next.js server components, React Router loaders), not hand-rolled `useEffect` + `fetch`.
10. Type props explicitly in TypeScript, prefer union types for variants (`variant: "primary" | "ghost"`) over many booleans.
11. Run the official hooks lint rules (`eslint-plugin-react-hooks`, rules `rules-of-hooks` and `exhaustive-deps`) as errors in CI.

## Checks (done when)
- No `useEffect` exists only to copy props into state or to react to a user event.
- Every subscribing effect returns a cleanup, and StrictMode double mount causes no duplicate requests or listeners.
- `eslint-plugin-react-hooks` reports zero errors and no `eslint-disable` for `exhaustive-deps` without a written reason.
- Each shared stateful behavior lives in exactly one custom hook.
- Lists render with stable `key` values from data ids, never array index for reorderable lists.

## Pitfalls
- Silencing `exhaustive-deps` hides stale closures; restructure with a functional update `setX(x => x + 1)` or move the function inside the effect instead.
- Putting objects or arrays created during render into context value re-renders every consumer; memoize the value or split the context.
- Boolean prop explosions (`isLarge isPrimary isOutline`) create impossible combinations; use a variant union.
- Fetching in effects without abort leads to race conditions; use `AbortController` or a data library that handles it.
- Mutating state arrays in place (`push`, `sort`) skips re-renders; copy first or use `toSorted`.
