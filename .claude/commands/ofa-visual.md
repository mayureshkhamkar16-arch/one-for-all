---
description: Attach a PNG screenshot to the current session's receipt. Headless chromium on a local HTML file or `http://localhost`. External URLs are allowed only when `OFA_OFFLINE` is not set.
---

Entry: `python3 scripts/receipts_visual.py --file <path> --out .ofa/receipts/<session>/shot.png [--mobile]`

Or with a running local server:

`python3 scripts/receipts_visual.py --url http://localhost:3000 --out .ofa/receipts/<session>/shot.png`

Where it fires automatically:

- `design-master` step 11: captures the final layout before sign-off.
- `scaffold-from-screenshot`: before and after capture so the diff is visible.
- `figma-export`: captures the HTML source next to the exported JSON.
- `qa-jury`: one capture per critical path.

Chromium lookup order: `/opt/pw-browsers/chromium` (cloud env), `/usr/bin/chromium`, `/usr/bin/google-chrome`, macOS Chrome, playwright Python API. If none is found, the receipt still gets a `.txt` placeholder and the audit note says so.
