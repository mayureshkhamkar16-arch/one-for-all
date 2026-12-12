---
name: state-management
description: Chooses and implements frontend state by kind, separating server cache, URL, form and client state to remove sync bugs and over-rendering.
category: frontend
triggers: [state management, redux, zustand, tanstack query, global state, server state, url state, store design]
agents: [archify, deep-modules, language-reviewer]
---
# Frontend State Management

You classify every piece of state, give each class one tool, and remove duplicated or derived state that causes sync bugs.

## When to use
- Global store holds API data and it goes stale or out of sync.
- Picking between Redux Toolkit, Zustand, signals, Pinia, or context.
- Filters and pagination reset on reload or cannot be shared as links.
- Many components re-render on any store change.

## Steps
1. Inventory state in the feature and tag each item:
   - Server state: data owned by the backend (lists, records).
   - URL state: filters, sort, page, selected tab, search query.
   - Form state: in-progress edits and validation errors.
   - Client UI state: modals, theme, sidebar, wizard step.
   - Derived: anything computable from the above.
2. Delete derived state; compute it during render or with a selector or computed value.
3. Move server state into a query cache (TanStack Query, SWR, RTK Query, Apollo, or the framework loader). Set `staleTime` per query, use query keys that include all parameters, and invalidate after mutations.
   ```ts
   const { data } = useQuery({ queryKey: ["orders", { page, status }], queryFn: () => api.orders({ page, status }), staleTime: 30_000 });
   ```
4. Move URL state into search params via the router so reloads and shared links restore the view.
5. Keep form state in a form library or local component state, not the global store.
6. For remaining client state, start local; lift to context or a small store only when distant components share it. Choose one store library for the app.
7. Subscribe with selectors so components re-render only for the slice they read (`useStore(s => s.count)`).
8. Make updates immutable (or use the library's immutable helper), and keep actions named after events (`cartItemAdded`) not setters.
9. Add optimistic updates only where latency hurts, with rollback on error.
10. Persist client state (`localStorage`) only for preferences, with a version key and migration.

## Checks (done when)
- No API response is copied into a global store alongside a query cache.
- Reloading a filtered view restores the same filters from the URL.
- No state value exists that can be derived from other state.
- Store consumers use selectors; React DevTools shows no store-wide re-renders on unrelated updates.
- Mutations invalidate or update the affected query keys.

## Pitfalls
- Using one global store for everything leads to stale server data and broad re-renders.
- Query keys missing a parameter return cached data for the wrong filter.
- Syncing state with effects (`useEffect(() => setB(f(a)), [a])`) creates extra renders and flicker; derive instead.
- Persisting whole stores to storage ships stale shapes after deploys; version and migrate.
- Optimistic updates without rollback leave the UI lying after a failed request.
