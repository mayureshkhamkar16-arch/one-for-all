---
name: web-performance-budget
description: Sets and enforces web performance budgets for Core Web Vitals and bundle size, measured in the lab and the field, failing CI on regressions.
category: frontend
triggers: [performance budget, core web vitals, lcp, inp, cls, lighthouse ci, bundle size limit, page speed]
agents: [speed-engineer, benchmark-suite, ci-pipeline]
---
# Web Performance Budgets

You get written budgets per page type, automated lab checks that fail the build, and field monitoring that shows what real users experience.

## When to use
- Pages slowed down gradually and nobody noticed until users complained.
- Launching a site and setting performance targets.
- Search or conversion is suffering and Core Web Vitals are poor.
- Bundle size keeps growing with each feature.

## Steps
1. Set user-centric targets at the 75th percentile of real users, per page type: LCP at or under 2.5 s, INP at or under 200 ms, CLS at or under 0.1.
2. Translate targets into lab budgets per route on a throttled mobile profile:
   - JavaScript transferred (compressed) for the initial route, for example 170 KB.
   - Total page weight, number of requests, and third-party script bytes.
   - Lighthouse performance score floor, for example 90.
3. Collect field data with the `web-vitals` library sent to your analytics or RUM tool, tagged by route, device class and connection type. Also check CrUX data if your site has enough traffic.
4. Add Lighthouse CI: install `@lhci/cli`, create `lighthouserc.json` with URLs and assertions, run `lhci autorun` in CI.
   ```json
   { "ci": { "collect": { "url": ["http://localhost:3000/"], "numberOfRuns": 3 },
     "assert": { "assertions": {
       "largest-contentful-paint": ["error", { "maxNumericValue": 2500 }],
       "cumulative-layout-shift": ["error", { "maxNumericValue": 0.1 }],
       "total-byte-weight": ["warn", { "maxNumericValue": 1000000 }] } } } }
   ```
5. Add bundle budgets with `size-limit` or your bundler's performance hints, checked on every pull request with a size diff comment.
6. Fix the usual causes in order of impact: render-blocking scripts and CSS, unoptimized hero image, large JS hydration, third-party tags, layout shifts from late content.
7. Govern third parties: list each tag with owner, purpose and cost; load non-critical ones after interaction or idle, and remove unused ones.
8. Review field dashboards weekly; when a metric breaches budget, open an issue with the route and suspected change.
9. Revisit budgets each quarter; tighten when met consistently.

## Checks (done when)
- Budgets are written per page type and stored in the repo.
- CI fails when a Lighthouse assertion or bundle limit is exceeded.
- Field data for LCP, INP and CLS is collected and viewable by route.
- 75th percentile field values meet targets on key routes, or a tracked plan exists.
- Every third-party script has an owner and a justification.

## Pitfalls
- Optimizing only lab scores on a fast desktop; field data on mid-range phones is what matters.
- Single Lighthouse runs are noisy; use several runs and the median.
- Budgets with warnings only get ignored; fail the build for key metrics.
- Tag managers let anyone add scripts outside review; include them in the budget.
- Measuring INP in the lab is limited; rely on field data and interaction profiling.
