# Rules: JavaScript (ES2023, browser + Node)

Load when the task touches JavaScript. Apply on top of the field skill, never instead of it.

- `const` by default, `let` when reassigned, never `var`. Strict equality `===`.
- No blocking the main thread; debounce/throttle scroll and input handlers; prefer `requestAnimationFrame` for visual work.
- Guard every `JSON.parse`, `fetch`, and DOM lookup; handle the null/throw path.
- `fetch`: check `res.ok`, set a timeout via `AbortController`, never assume JSON.
- Never build HTML from untrusted strings with `innerHTML`; use `textContent` or sanitize.
- Avoid memory leaks: remove event listeners and observers on teardown; clear intervals/timeouts.
- Modules over globals; no top-level side effects in a shared module.
- Dates/money: use the platform `Intl` for formatting; money as integer minor units.
