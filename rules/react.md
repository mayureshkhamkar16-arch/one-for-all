# React rules

Extends `rules/common.md` and `rules/typescript.md`.

## Version

- React 18 or 19.
- Function components only in new code.
- Concurrent features: `useTransition`, `useDeferredValue`, Suspense.

## State

- Lift state as little as possible. Reach for context after proving that prop drilling hurts.
- Server state is not client state: use `tanstack/react-query`, `swr`, or RSC data fetching. Never cache server state in `useState`.
- Reducers (`useReducer`) when the next state depends on the previous one and transitions are more than 3.
- Zustand or Jotai for client-wide state; redux only in legacy.

## Effects

- `useEffect` is a last resort. Try: derived state, event handler, controlled input first.
- Every effect names the thing it is synchronising in a comment.
- Cleanup return on every effect that subscribes.
- Never fetch in `useEffect` in new code; use RSC, `react-query`, or a loader.

## Components

- Named exports. One component per file for anything non-trivial.
- Props shape is a `type`, not an `interface`, with each field documented.
- `children` typed as `ReactNode`, event handlers as the specific event type.
- No inline arrow function in `render` for perf-sensitive lists; hoist or `useCallback`.
- Keys on lists are stable ids, never array index for mutable lists.

## Rendering and performance

- `React.memo` only after measuring with the Profiler.
- Do not use `useCallback` or `useMemo` to "be safe"; measure first.
- Virtualise long lists (`react-virtuoso`, `@tanstack/react-virtual`).
- Images: `next/image` or `@unpic/react`; set `loading="lazy"` when the native API suffices.

## Styling

- Tailwind utility classes or vanilla CSS modules. Not both.
- Design tokens from `DESIGN.md` only. No ad-hoc hex values in components.
- Variants via `cva` (`class-variance-authority`) or `tailwind-variants`.

## Accessibility

- Semantic elements first. `button` for buttons, not `div onClick`.
- `aria-*` only when the semantic gap cannot be closed with HTML.
- Focus states visible. Never `outline: none` without a replacement.
- Trap focus in modals, restore focus on close.

## Testing

- `vitest` + `@testing-library/react` for components.
- `playwright` for the 3 top user journeys.
- Query by role, by label, by text; never by class or test-id unless there is no other way.
