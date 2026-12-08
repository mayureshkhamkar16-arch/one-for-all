# Next.js rules

Extends `rules/react.md`.

## Version

- Next 14 or 15 with the App Router. Pages Router only for legacy; migrate opportunistically.
- React Server Components by default.

## Server vs client

- Server Components for data, templates, and anything static. Mark with no directive.
- Client Components only when the component needs state, effects, or browser APIs; `"use client"` at the top.
- Server Actions for mutations; the `"use server"` directive on the function.

## Data fetching

- `fetch` on the server with revalidation controls: `cache: 'force-cache'`, `next: { revalidate: 60 }`, or `cache: 'no-store'`.
- No `useEffect` fetches on initial load; the server does it.
- Streaming responses via Suspense boundaries.

## Rendering strategies

- Static where possible, dynamic where needed, streaming for user-specific.
- `generateStaticParams` for PPR and ISR pages.
- `generateMetadata` for every page that has unique SEO.

## Routing

- File convention over code. Loading, error, not-found, template files per route group.
- Parallel routes for complex layouts. Intercepting routes for modal-over-page.
- Middleware runs in Edge; keep it stateless and under 1 MB.

## Images

- `next/image` always for layout images. Width, height, alt, and a sensible `sizes` attribute.
- Priority on the LCP image, lazy on everything else.

## Fonts

- `next/font/local` or `next/font/google`. Preload the ones in above-the-fold.

## SEO

- `robots.txt` and `sitemap.xml` as static or dynamic routes.
- `generateMetadata` returns `openGraph`, `twitter`, `canonical`.
- Structured data via JSON-LD in a `<script type="application/ld+json">`.

## Deployment

- Vercel is the default host; others work via `output: 'standalone'`.
- Environment variables under `NEXT_PUBLIC_*` are exposed to the client; audit before shipping.
- `revalidateTag` and `revalidatePath` from Server Actions for cache busting.

## Testing

- Playwright for the full app under `next start`.
- Unit tests on utilities with `vitest`.
