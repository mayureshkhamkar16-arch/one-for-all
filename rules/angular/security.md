# Angular: security
Load with rules/angular.md when the task touches security.

## Do
- Rely on Angular's built-in sanitisation for `[innerHTML]`, `[href]` and `[src]` bindings.
- If trusted HTML must bypass sanitisation, clean it with DOMPurify first and keep the bypass in one audited pipe.
- Change the DOM through bindings or `Renderer2`, never through `ElementRef.nativeElement`.
- Ship AOT builds only (the default); never compile templates from user input at runtime.
- Enable Trusted Types: CSP `require-trusted-types-for 'script'; trusted-types angular angular#bundler`.
- Provide a CSP nonce with the `ngCspNonce` attribute on the root element or the `CSP_NONCE` token.
- Configure XSRF with `provideHttpClient(withXsrfConfiguration({ cookieName: 'XSRF-TOKEN', headerName: 'X-XSRF-TOKEN' }))`.
- Attach auth headers in an interceptor only for requests to your own API origin.
- Keep tokens in `HttpOnly` cookies set by the server.
- Treat route guards (`CanActivateFn`) as UX; enforce authorization on the server.
- Keep everything in `environment.ts` public; it ships in the bundle.
- Stay within supported Angular versions to receive security fixes.

## Avoid
- `bypassSecurityTrustHtml`, `bypassSecurityTrustUrl` or `bypassSecurityTrustResourceUrl` on user data.
- `nativeElement.innerHTML = ...`.
- Building template strings dynamically.
- Secrets or private keys in environment files.
- Storing JWTs in `localStorage`.

## Check
- `grep -rn "bypassSecurityTrust" src/` and review every hit.
- `npm audit --omit=dev --audit-level=high`
- `ng lint` with angular-eslint template rules enabled.
