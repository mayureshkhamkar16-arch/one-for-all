---
name: frontend-architecture
description: Designs the structure of a frontend app, choosing rendering model, folder layout, module boundaries and data flow that scale with the team.
category: frontend
triggers: [frontend architecture, folder structure, feature folders, module boundaries, micro frontend, monorepo frontend, spa or ssr]
agents: [archify, deep-modules, plan-critic]
---
# Frontend Architecture

You produce a written architecture: rendering model per route, feature-based folders with enforced boundaries, a data layer, and a decision record for each choice.

## When to use
- Starting a new web app or a large rewrite.
- Teams step on each other, and imports cross every folder.
- Debating SPA, SSR, static, or micro frontends.
- Onboarding takes weeks because nobody can find where things live.

## Steps
1. List constraints first: SEO needs, auth model, expected traffic, offline needs, team count, deployment targets, and supported browsers and devices.
2. Choose rendering per route type:
   - Public, indexable content: static generation or SSR with caching.
   - Authenticated dashboards: SSR shell or SPA with client data fetching.
   - Highly interactive tools (editors, canvases): client heavy, lazy loaded.
3. Organize by feature, not by file type:
   ```
   src/
     app/          routing, providers, app shell
     features/     checkout/, search/, profile/  (ui, model, api, tests per feature)
     shared/       ui kit, lib, config  (no feature imports)
   ```
4. Define dependency rules: `app` may import `features` and `shared`; a feature may import `shared` and other features only through their public `index.ts`; `shared` imports nothing above it.
5. Enforce rules with tooling: ESLint `no-restricted-imports` or `eslint-plugin-boundaries`, or `dependency-cruiser` rules in CI.
6. Separate state by kind: server cache (query library), URL state (router), form state (form library), and small global UI state (store or context).
7. Put all HTTP access behind a typed API client per feature; components never call `fetch` directly.
8. Choose monorepo tooling only when you have several deployables or shared packages (pnpm workspaces plus Turborepo or Nx).
9. Consider micro frontends only for independently deployed teams with separate release cycles; prefer a modular monolith otherwise.
10. Write a short ADR for each major choice with context, options, decision and consequences, and draw one diagram of modules and data flow.

## Checks (done when)
- Every route has a stated rendering mode and reason.
- Boundary rules run in CI and the current code passes them.
- A new engineer can locate any feature's UI, API calls and tests in one folder.
- Server state, URL state, form state and UI state each have one named tool.
- ADRs exist for rendering, state, styling and repo layout decisions.

## Pitfalls
- Folder by type (`components/`, `hooks/`, `utils/`) scatters each feature across the tree; group by feature.
- A `shared` or `utils` folder that imports features creates cycles; enforce direction.
- Micro frontends adopted for one team add runtime and version complexity with no gain.
- Global stores that hold server data duplicate the cache and go stale; use a query cache.
- Architecture docs that are never enforced drift within weeks; put rules in lint and CI.
