---
description: Debug a page in a real browser: reproduce, read console, network, DOM and accessibility tree, fix, then re-verify with screenshots.
---

Run the `devtools-check` agent on `$ARGUMENTS` (a URL and the problem, such as "checkout button does nothing on mobile").

1. Needs a browser connection (Chrome DevTools MCP or Playwright); uses an isolated browser profile. Say what is missing if neither is available.
2. Reproduce first; capture console errors, failed requests and the element's computed styles.
3. Find the root cause in the source, fix it, reload, and verify the same steps pass.
4. Report before and after screenshots, the console and network evidence, and the fix.
