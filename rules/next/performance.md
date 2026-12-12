# Next.js: performance
Load with rules/next.md when the task touches performance.

## Do
- Keep routes static where possible; check the `next build` output and fix accidental dynamic rendering from `cookies()`, `headers()` or uncached fetches.
- Cache data on purpose: `fetch(url, { next: { revalidate: 3600, tags: ['products'] } })`, `unstable_cache`, or the `'use cache'` directive (Next 16 with `cacheComponents` enabled).
- Use `revalidateTag(tag, 'max')` (Next 16 needs the profile argument) or `updateTag` in Server Actions after writes instead of disabling caching for the whole route.
- Stream slow parts with `<Suspense fallback={...}>` and `loading.tsx` so the shell renders first.
- Fetch in parallel with `Promise.all` instead of chained awaits in a Server Component.
- Use `next/image` with `width`, `height` or `fill` plus `sizes`, and `priority` only for the LCP image.
- Load fonts with `next/font` to self-host and avoid layout shift.
- Load heavy client-only components with `next/dynamic` and `ssr: false` only when they cannot render on the server.
- Keep Client Components small and push `'use client'` to leaves to cut JavaScript sent to the browser.
- Load third-party scripts with `next/script` using `strategy="lazyOnload"` or `"afterInteractive"`.
- Analyze bundles with `@next/bundle-analyzer` (`ANALYZE=true next build`).
- Track Core Web Vitals in production with `useReportWebVitals` or your hosting analytics; target LCP under 2.5 s, INP under 200 ms, CLS under 0.1.

## Avoid
- Sequential awaits that create request waterfalls. Start independent fetches together.
- Large client libraries (charts, editors, date libraries) imported in shared layouts. Import them where used, dynamically.
- `<img>` tags for content images. Use `next/image`.
- `export const dynamic = 'force-dynamic'` as a quick fix. Find the dynamic API call and cache or isolate it.
- Huge props passed from Server to Client Components. They are serialized into the HTML payload; pass only needed fields.

## Check
- `ANALYZE=true next build` shows no unexpected large chunks in shared bundles.
- `npx lighthouse <url> --only-categories=performance` on the production build scores 90 or more on key pages.
- The `next build` route table shows the intended routes as static or ISR, not dynamic.
