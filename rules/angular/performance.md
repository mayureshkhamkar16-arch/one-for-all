# Angular: performance
Load with rules/angular.md when the task touches performance.

## Do
- Use `OnPush` with signals; move to zoneless with `provideZonelessChangeDetection()` once third-party code allows it.
- Give every `@for` a stable `track` key.
- Defer heavy widgets with `@defer (on viewport)` or `(on idle)`.
- Lazy load routes and set a preloading strategy (`withPreloading(PreloadAllModules)`) where bandwidth allows.
- Use `NgOptimizedImage` (`ngSrc`, `width`, `height`, `priority` on the LCP image).
- Render on the server with hydration: `provideClientHydration(withEventReplay())`.
- Set bundle `budgets` in `angular.json` with `maximumError` so CI fails on growth.
- Use pure pipes or `computed` instead of template method calls.
- Virtualise long lists with `cdk-virtual-scroll-viewport`.
- Share HTTP streams with `shareReplay({ bufferSize: 1, refCount: true })`.
- In zone-based apps, run high-frequency listeners in `NgZone.runOutsideAngular`.

## Avoid
- Default change detection on large component trees.
- Importing whole utility libraries such as `lodash` or `moment`.
- Many subscriptions to the same HTTP call.
- Eagerly loading every feature in the main bundle.

## Check
- Angular DevTools profiler: record the slow interaction and inspect change detection cycles.
- `ng build --configuration production --stats-json` and inspect the output with an esbuild metafile analyser.
- `npx lighthouse https://localhost:4200 --only-categories=performance`
