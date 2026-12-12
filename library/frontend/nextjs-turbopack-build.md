---
name: nextjs-turbopack-build
description: Moves a Next.js project onto Turbopack for dev and production builds, porting webpack customizations and fixing build failures safely.
category: frontend
triggers: [turbopack, next build slow, next dev slow, webpack to turbopack, nextjs build error, turbopack loader, nextjs bundler]
agents: [build-error-resolver, speed-engineer, migration-safety]
---
# Next.js Builds on Turbopack

You run Next.js dev and builds on Turbopack with every custom webpack behavior ported or replaced, and output verified equal to the old build.

## When to use
- Cold start or hot refresh in `next dev` takes many seconds on a large app.
- Upgrading to a Next.js major where Turbopack is the default bundler.
- A `webpack()` function in `next.config` blocks the switch.
- A build fails only under Turbopack.

## Steps
1. Record a baseline with the current bundler: cold `next dev` start time, time to first page compile, `next build` duration, and per-route bundle sizes from a bundle analyzer or Lighthouse (Next.js 16 no longer prints First Load JS in the build output).
2. Check your installed version and CLI help (`npx next dev --help`, `npx next build --help`) to see which bundler is default (Turbopack from Next.js 16) and which flag selects it (`--webpack` or `--turbopack`).
3. Inventory customizations in `next.config.*`: the `webpack()` callback, custom loaders, aliases, `DefinePlugin`, Babel config files, and PostCSS plugins.
4. Port each one:
   - Aliases: `turbopack.resolveAlias` in `next.config`.
   - Loaders for file types (SVG as components, raw text): `turbopack.rules` with webpack-compatible loaders that do not need plugin APIs.
   - Build-time constants: environment variables or `env` in config instead of `DefinePlugin`.
   - Babel: remove custom `.babelrc` where possible, since SWC handles TypeScript and JSX; keep only needs SWC cannot cover and confirm support.
   ```js
   // next.config.mjs
   export default {
     turbopack: {
       rules: { "*.svg": { loaders: ["@svgr/webpack"], as: "*.js" } },
       resolveAlias: { "@legacy": "./src/legacy" },
     },
   };
   ```
5. Webpack plugins that use the compiler API have no direct port; replace with a prebuild script, a framework feature, or drop them.
6. Start `next dev` with Turbopack, open every route group once, and fix errors in order: module resolution, CSS, then runtime.
7. Run the production build with Turbopack, then serve with `next start` and run the e2e suite against it.
8. Compare against the baseline: route table, static versus dynamic markers, bundle sizes (analyzer), and environment variable inlining.
9. Keep the old bundler path in CI for one release as a fallback, then remove the dead `webpack()` code.

## Checks (done when)
- `next dev` and `next build` succeed on Turbopack with zero warnings about ignored webpack config.
- Every customization from the inventory is ported, replaced or explicitly dropped with a note.
- E2E tests pass against the Turbopack production build.
- Route static or dynamic status and bundle sizes match the baseline within 5 percent, or differences are explained.
- Dev cold start and build time improvements are recorded in the PR.

## Pitfalls
- Assuming the `webpack()` callback still runs; Turbopack ignores it. In Next.js 16, `next build` fails if a webpack config exists, but `next build --turbopack` skips it and features silently disappear. Diff behavior, not just build success.
- Loaders that rely on webpack internals (`this._compiler`, plugin hooks) fail; pick an alternative package.
- CSS ordering differences can change cascade results; check visual regressions on pages with global CSS plus CSS modules.
- Old config keys from early previews were renamed; follow the current docs for your installed version.
- Mixing a migration with a Next.js major upgrade makes failures hard to attribute; upgrade first, switch bundler second.
