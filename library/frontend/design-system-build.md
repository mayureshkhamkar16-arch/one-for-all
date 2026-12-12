---
name: design-system-build
description: Builds a component library and design system with tokens, accessible primitives, documentation and versioned releases that teams adopt.
category: frontend
triggers: [design system, component library, ui kit, storybook, shared components, design system release, headless components]
agents: [design-master, qa-perf-a11y-master, docs-master]
---
# Building a Design System

You deliver a versioned package of tokens and accessible components, documented with live examples, with a contribution and release process.

## When to use
- Several apps or teams rebuild the same buttons, inputs and dialogs.
- Visual drift between products and no single source for colors or spacing.
- Starting a component library from scratch or rescuing an abandoned one.
- Moving from a copied kit to a maintained package.

## Steps
1. Audit the current UI: screenshot every variant of buttons, inputs, selects, modals, tables, and count duplicates. Pick the top 10 to 15 components by usage.
2. Define tokens first (color, type, spacing, radius, shadow, motion), then build components only from tokens.
3. Build on accessible headless primitives (Radix, React Aria, Ark UI, Headless UI, or your framework equivalent) rather than writing focus management and keyboard handling from scratch.
4. Design each component API: variants as unions, sizes as a small scale, `asChild` or polymorphic `as` only where needed, forward refs, and pass through native attributes.
5. Style with one approach (CSS variables plus CSS modules, Tailwind with tokens, or a zero-runtime CSS-in-JS) and avoid runtime style injection in hot paths.
6. Document in Storybook (or similar): one story per state, controls for props, usage do and do not notes, and accessibility notes. Add the a11y addon.
7. Test: unit tests for behavior, interaction tests in stories, visual regression snapshots, and axe checks in CI.
8. Package with a build tool that emits ESM and type declarations; mark CSS as side effects in `package.json` so it is not tree-shaken away; declare framework packages as `peerDependencies`.
9. Version with semantic versioning and Changesets or a similar tool; publish a changelog and migration notes for every breaking change.
10. Set governance: owners, a contribution guide, a request template, and a deprecation policy with codemods for renamed props.
11. Track adoption: count imports of the package versus local look-alikes across repos.

## Checks (done when)
- Every component uses tokens only, with zero hard-coded colors or pixel spacing in component styles.
- Each component passes axe checks and keyboard tests in CI.
- Storybook documents all variants and states, and builds in CI.
- Package installs into a fresh app and tree-shakes unused components.
- Releases follow semver with a changelog entry per change.

## Pitfalls
- Building 60 components before any team adopts one; ship the core set and iterate with real consumers.
- Leaking internal class names as public API makes every refactor breaking; expose props only.
- Wrapping a component per product need creates prop bloat; prefer composition and slots.
- Skipping peer dependencies causes duplicate framework copies and broken hooks.
- No deprecation path means teams pin old versions forever.
