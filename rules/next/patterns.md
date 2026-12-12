# Next.js: patterns
Load with rules/next.md when the task touches patterns.

## Do
- Use the App Router (`app/`) for new work, with `layout.tsx`, `page.tsx`, `loading.tsx`, `error.tsx` and `not-found.tsx` per segment.
- Default to Server Components; add `'use client'` only on the smallest leaf component that needs state, effects or browser APIs.
- Fetch data in Server Components close to where it is used, and pass serializable props down.
- Put mutations in Server Actions (`'use server'`) and call `revalidatePath` or `revalidateTag` after writes.
- Keep data access in one server-only module (for example `lib/data/*.ts` with `import 'server-only'`) that also checks permissions.
- Use `useActionState` (React 19) or `useFormStatus` for form pending and error states.
- Use route groups `(marketing)` for layout organization and dynamic segments `[id]` with `generateStaticParams` for known paths.
- Generate metadata with `export const metadata` or `generateMetadata` per page.
- Use `next/link` for internal navigation, `next/image` for images and `next/font` for fonts.
- Read request data only where needed (`cookies()`, `headers()`, `searchParams`) since it makes the route dynamic; `await` them in Next 15.
- Validate environment variables at startup with a schema module and import from it instead of `process.env` everywhere.
- Colocate components, tests and styles inside the route segment or a `components/` folder by feature.

## Avoid
- `'use client'` at the top of a layout or page by default. It pushes the whole tree to the client.
- Fetching your own Route Handlers from Server Components. Call the data function directly.
- `useEffect` plus `fetch` for initial page data. Fetch on the server.
- Importing server code into Client Components. Pass data or a Server Action as props.
- Mixing Pages Router and App Router patterns for the same route. Migrate route by route.

## Check
- `next build` succeeds and its route table shows the expected static and dynamic markers per route.
- `npx eslint .` with `eslint-config-next` (`next lint` was removed in Next 16) passes.
- `npx tsc --noEmit` reports no errors.
