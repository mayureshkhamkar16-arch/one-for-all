# Vue: security
Load with rules/vue.md when the task touches security.

## Do
- Rely on `{{ }}` and attribute bindings, which escape by default.
- Use `v-html` only with content cleaned by DOMPurify (`DOMPurify.sanitize(html)`), ideally inside one wrapper component.
- Validate URL bindings yourself: Vue does not sanitise `:href` or `:src`. Allow only `http:`, `https:` and `mailto:`.
- Ship the runtime-only build so no template compiler runs in the browser and CSP needs no `unsafe-eval`.
- Treat `import.meta.env.VITE_*` values as public; keep secrets on the server.
- Serialise SSR state with a safe serializer such as `devalue`, never raw `JSON.stringify` into a script tag.
- Keep tokens in `HttpOnly` cookies; send a CSRF header on state-changing requests.
- Treat router guards as UX; authorize every request on the server.
- Restrict `:style` and `:class` bindings fed by user input to known values.
- Enable `vue/no-v-html` and allow it only in the audited wrapper.
- Map dynamic component names through an allowlist before `<component :is>`.

## Avoid
- `v-html` with user or CMS content that has not been sanitised.
- Using user input as a template or passing it to `compile`.
- Storing JWTs in `localStorage`.
- `eval` or `new Function` inside computed properties or directives.

## Check
- `grep -rn "v-html" src/` and review every hit.
- `npx eslint . --rule 'vue/no-v-html: error'`
- `npm audit --omit=dev --audit-level=high`
