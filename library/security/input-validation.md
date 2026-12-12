---
name: input-validation
description: Validates and encodes untrusted input at every trust boundary with schemas, allowlists and parameterized sinks to stop injection and bad data.
category: security
triggers: [input validation, sanitize input, sql injection, xss prevention, schema validation, zod, pydantic, command injection, output encoding]
agents: [security-master, backend-data-master, code-review-jury]
---
# Input validation and safe sinks

All untrusted input checked against a strict schema where it enters, and every dangerous sink (SQL, shell, HTML, paths) used in a way that cannot be turned into code.

## When to use
- Adding an endpoint, form, CLI argument, webhook or queue consumer.
- Handling data from files, third-party APIs or LLM output.
- Fixing an injection or XSS bug and wanting to close the whole class.
- Reviewing code that builds queries, commands or HTML with strings.

## Steps
1. Find the boundaries: HTTP handlers, message consumers, file parsers, environment and config, third-party responses, model output. Everything crossing one is untrusted.
2. Parse into a typed schema at the boundary and reject on failure. Use the schema library already in the project:
   ```ts
   const Body = z.object({ email: z.string().email().max(254), qty: z.number().int().min(1).max(100) }).strict();
   const body = Body.parse(await req.json());
   ```
   In Python, a pydantic model with `extra="forbid"` serves the same role.
3. Prefer allowlists: enums for known values, regex anchored with `^` and `$` for formats, explicit min and max for lengths, numbers and array sizes.
4. Normalize before validating: decode once, apply Unicode normalization (NFC or NFKC as fits), resolve paths, then check. Never validate and then decode again.
5. Make sinks safe independent of validation:
   - SQL: parameterized queries or the ORM's bound parameters; never string concatenation. Allowlist column names for dynamic sorting.
   - Shell: avoid it; if needed, pass an argument array without a shell (`subprocess.run([...], shell=False)`).
   - HTML: framework auto-escaping on; avoid `innerHTML`, `dangerouslySetInnerHTML` and `v-html`; sanitize rich text with a maintained HTML sanitizer.
   - Paths: join with a fixed base, resolve, and confirm the result stays inside the base.
   - Redirects: allowlist targets or use relative paths only.
6. Cap request body size at the server or proxy, and set parser limits for JSON depth and multipart parts.
7. Return generic validation errors to clients; log details server-side without echoing raw input into logs unescaped.
8. Add tests with hostile inputs: quotes, `../`, null bytes, very long strings, unexpected types, extra fields.

## Checks (done when)
- Every boundary has a schema that rejects unknown fields and out-of-range values.
- No SQL, shell or HTML is built by string concatenation with input (grep confirms).
- Body size and parser limits are configured.
- Hostile-input tests exist for each public endpoint and pass.

## Pitfalls
- Validating on the client only; attackers call the API directly.
- Using blocklists of "bad characters", which miss encodings and new payloads.
- Sanitizing for one context and outputting into another (HTML-escaped text placed into a JavaScript string or URL).
- Treating data from your own database or LLM as trusted when users wrote it.
- Silently coercing bad input instead of rejecting it, hiding bugs and attacks.
