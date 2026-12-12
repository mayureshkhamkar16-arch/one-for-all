---
name: vite-setup
description: Sets up and tunes a Vite project with env handling, aliases, proxies, chunking and test integration for fast dev and lean production builds.
category: frontend
triggers: [vite, vite config, vite build, vite env, vite proxy, vite alias, manual chunks, vitest setup]
agents: [build-error-resolver, speed-engineer, ci-pipeline]
---
# Vite Project Setup and Tuning

You get a Vite config that loads env safely, resolves aliases, proxies the API in dev, splits bundles sensibly, and shares settings with Vitest.

## When to use
- Creating a new SPA or library with Vite.
- Migrating from Create React App or webpack.
- Dev server CORS errors, missing env values, or large production chunks.
- Wiring Vitest to reuse the app config.

## Steps
1. Scaffold with `npm create vite@latest` and pick the framework template; use TypeScript.
2. Configure aliases in both Vite and TypeScript so imports resolve in the editor and the build:
   ```ts
   // vite.config.ts
   import { defineConfig } from "vite";
   import react from "@vitejs/plugin-react";
   import { fileURLToPath, URL } from "node:url";
   export default defineConfig({
     plugins: [react()],
     resolve: { alias: { "@": fileURLToPath(new URL("./src", import.meta.url)) } },
     server: { proxy: { "/api": { target: "http://localhost:8080", changeOrigin: true } } },
   });
   ```
   Mirror it in `tsconfig.json` with `"paths": { "@/*": ["./src/*"] }`.
3. Handle env: only variables prefixed `VITE_` reach client code via `import.meta.env`. Keep `.env.local` out of git, commit `.env.example`, and type them in `src/vite-env.d.ts` via `interface ImportMetaEnv`.
4. Never put secrets in `VITE_` variables; anything exposed is readable in the bundle.
5. Use the dev proxy instead of enabling permissive CORS on the backend for local work.
6. Set `build.target` to match your supported browsers and `base` when deploying under a sub-path.
7. Inspect bundles with `rollup-plugin-visualizer`, then split with dynamic `import()` at routes first; use manual chunk groups only for stable vendor groups (`build.rolldownOptions.output.codeSplitting` in Vite 8; `build.rollupOptions.output.manualChunks` in Vite 7 and earlier).
8. Add Vitest via `test` in the same config (with `/// <reference types="vitest/config" />`) or a `vitest.config.ts` that merges it with `mergeConfig`.
9. Preview the production build locally with `vite preview` before deploying.
10. For SPAs served by a static host, configure history fallback to `index.html` on the host.

## Checks (done when)
- `vite build` passes with no chunk size warning, or the warning is reviewed and the limit justified.
- Aliases resolve in the editor, the build, and tests.
- `.env.example` lists every variable and no secret uses the `VITE_` prefix.
- API calls in dev go through the proxy with no CORS errors.
- `vite preview` serves deep links correctly.

## Pitfalls
- Reading `process.env` in client code; Vite uses `import.meta.env`, and `process` is undefined in the browser.
- Over-splitting with `manualChunks` creates many tiny requests and circular chunk issues; split by route first.
- Forgetting `base` for sub-path deploys breaks asset URLs.
- CommonJS-only dependencies can fail in dev; check `optimizeDeps.include` or switch to an ESM build of the package.
- Expecting `.env` changes to hot reload; restart the dev server.
