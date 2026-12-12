---
name: nextjs-app-router
description: Builds Next.js App Router features with correct server and client boundaries, caching, server actions and streaming for fast secure pages.
category: frontend
triggers: [next.js app router, server component, server action, use client, nextjs caching, revalidate, route handler, nextjs layout]
agents: [slice-builder, speed-engineer, security-master]
---
# Next.js App Router Features

You ship routes where data loads on the server, only interactive leaves ship JavaScript, caching is explicit, and mutations are validated server side.

## When to use
- Adding pages, layouts or API endpoints under `app/`.
- Migrating from the Pages Router (`pages/`, `getServerSideProps`).
- Pages are slow, over-fetch, or show stale data after a mutation.
- Unsure whether a component needs `"use client"`.

## Steps
1. Lay out routes as folders: `page.tsx`, `layout.tsx`, `loading.tsx`, `error.tsx` (must be a client component), `not-found.tsx`. Use route groups `(marketing)` for shared layouts without URL segments.
2. Default to Server Components. Add `"use client"` only to the smallest leaf that needs state, effects, browser APIs or event handlers. Pass server data down as serializable props.
3. Fetch data directly in server components (database, internal service, `fetch`). Run independent requests in parallel with `Promise.all`.
4. Make caching explicit and check the behavior for your installed Next.js major version, since defaults changed between releases. Use `fetch(url, { next: { revalidate: 60 } })` or `{ cache: "no-store" }`, tag data with `next: { tags: ["posts"] }`, and set `export const dynamic` or `revalidate` on segments when needed.
5. Stream slow parts: wrap them in `<Suspense fallback={...}>` so the shell renders first.
6. Write mutations as Server Actions (`"use server"`). In each action: authenticate, authorize, validate input with a schema (Zod or Valibot), then mutate, then `updateTag` (Next.js 16, read-your-writes), `revalidateTag(tag, "max")` or `revalidatePath`.
   ```ts
   "use server";
   export async function createPost(formData: FormData) {
     const user = await requireUser();
     const input = PostSchema.parse(Object.fromEntries(formData));
     await db.post.create({ data: { ...input, authorId: user.id } });
     updateTag("posts");
   }
   ```
7. Use Route Handlers (`app/api/x/route.ts`) for webhooks, third party callbacks and non-React clients.
8. Keep secrets server only: import `server-only` in modules that read secrets, and expose only `NEXT_PUBLIC_*` variables intentionally.
9. Set metadata with `export const metadata` or `generateMetadata`, and `generateStaticParams` for known dynamic paths.
10. Verify with `next build`: read the route table for static versus dynamic markers; measure per-route JS with a bundle analyzer (Next.js 16 no longer prints First Load JS).

## Checks (done when)
- `next build` passes and each route is static or dynamic by intent, not by accident.
- No module importing secrets or the database is reachable from a client component.
- Every Server Action checks auth and validates input before writing.
- Mutations visibly update the UI without a manual reload.
- Slow data sits behind `Suspense` and the page shell renders without waiting on it.

## Pitfalls
- Adding `"use client"` at a layout pulls the whole subtree into the client bundle; push it down to leaves.
- Server Actions are public HTTP endpoints; treat them like API routes and never trust hidden form fields.
- Reading `cookies()` or `headers()` makes a route dynamic; do it only where needed.
- Passing non-serializable values (class instances, functions) from server to client components fails at runtime.
- Assuming cache defaults from an old blog post; confirm against the docs for your installed version.
