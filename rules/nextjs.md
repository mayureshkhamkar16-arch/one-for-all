# Rules: Next.js (App Router, 14/15)

Load when the task touches Next.js. Apply on top of the field skill, never instead of it.

- Server Components by default; add `"use client"` only where interactivity/state is needed. Keep client bundles small.
- Data fetching in server components / route handlers; never leak secrets to the client. `env` without `NEXT_PUBLIC_` stays server-only.
- Use the metadata API for SEO (title, OG, canonical); add `sitemap.(ts|xml)`, `robots.(ts|txt)` and JSON-LD.
- Cache deliberately: understand `fetch` cache, `revalidate`, and dynamic rendering; avoid accidental full-dynamic.
- Images via `next/image`; fonts via `next/font`. Error and loading boundaries per segment.
- Server actions: validate input, check auth, treat as a public endpoint.
