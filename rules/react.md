# Rules: React 18/19 (hooks, Next-friendly)

Load when the task touches React 18/19. Apply on top of the field skill, never instead of it.

- Function components + hooks only. Keys must be stable ids, never array index for dynamic lists.
- Rules of hooks: no hooks in conditions/loops. Every effect lists real deps; no lying to the linter.
- `useEffect` is for synchronising with external systems, not for deriving state; derive during render or `useMemo`.
- Clean up effects (listeners, timers, subscriptions, GSAP/Lenis contexts) in the return.
- Lift state only as far as needed; colocate. Avoid prop-drilling with context, not with globals.
- Never set state in render; never mutate state or props. Treat state as immutable.
- Lists/forms: controlled inputs, labelled, `aria-*` correct. Suspense/boundaries for async and errors.
- Memoise only after a measured problem; `React.memo`/`useMemo`/`useCallback` are not free.
- Respect `prefers-reduced-motion`; animate transform/opacity only.
