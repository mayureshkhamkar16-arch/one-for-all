#!/usr/bin/env python3
"""Audit one page across phone to ultra-wide viewports with Playwright (Python).

  viewport_audit.py URL [--out DIR] [--widths 230,280,...] [--chrome PATH] [--no-shots] [--sweep]

Checks per width: horizontal overflow (error), content stretched across very wide screens or stranded at the
left edge (warn), overlong text lines (warn), tiny text and small tap targets on phones (warn), upscaled images (warn).
Default widths cover 230 (stress floor) and 280 (folded phone) through 5120 (super ultra-wide), including 2560, 2680, 3180, 3440 and 3840.
Widths up to 820 run as a touch phone (mobile flag, touch, device pixel ratio 3 up to 430).
--sweep also checks horizontal overflow at every 10px from 230 to 600, which catches breakage between the named widths.
Exit 1 when any error is found. Requires: pip install playwright, plus a browser (playwright install chromium,
or --chrome PATH to an installed Chrome). Screenshots go to --out (default .ofa/viewports).
"""
import argparse
import json
import sys
from pathlib import Path

WIDTHS = [230, 280, 320, 360, 375, 390, 412, 430, 768, 820, 1024, 1280, 1440, 1920, 2560, 2680, 3180, 3440, 3840, 5120]
HEIGHTS = {230: 500, 280: 653, 320: 568, 360: 800, 375: 812, 390: 844, 412: 915, 430: 932, 768: 1024, 820: 1180, 1024: 768}

JS = """
() => {
  const vw = window.innerWidth, out = {overflow: [], tinyText: 0, smallTargets: 0, longLines: 0, upscaled: 0};
  const doc = document.documentElement;
  out.scrollWidth = doc.scrollWidth;
  if (doc.scrollWidth > vw + 1) {
    for (const el of document.querySelectorAll('body *')) {
      const r = el.getBoundingClientRect();
      if (r.width > 0 && r.right > vw + 1 && out.overflow.length < 5) {
        out.overflow.push((el.tagName.toLowerCase() + (el.id ? '#' + el.id : '') + (el.className && typeof el.className === 'string' ? '.' + el.className.trim().split(/\\s+/).slice(0, 2).join('.') : '')).slice(0, 80));
      }
    }
  }
  let minLeft = vw, maxRight = 0, seen = 0;
  for (const el of document.querySelectorAll('p,h1,h2,h3,h4,li,button,a,label,span')) {
    const hasText = [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim().length > 1);
    if (!hasText) continue;
    const r = el.getBoundingClientRect(), cs = getComputedStyle(el);
    if (r.width === 0 || r.height === 0 || cs.visibility === 'hidden' || cs.display === 'none') continue;
    seen++; minLeft = Math.min(minLeft, r.left); maxRight = Math.max(maxRight, r.right);
    const fs = parseFloat(cs.fontSize);
    if (fs < 12) out.tinyText++;
    if (el.tagName === 'P' && el.textContent.trim().length > 200 && r.width / (fs * 0.5) > 100) out.longLines++;
  }
  out.contentSpan = seen ? Math.round(maxRight - minLeft) : 0;
  out.contentLeft = Math.round(minLeft); out.contentRight = Math.round(maxRight);
  for (const el of document.querySelectorAll('button,[role=button],input:not([type=hidden]),select,summary')) {
    const r = el.getBoundingClientRect();
    if (r.width > 0 && (r.width < 44 || r.height < 44)) out.smallTargets++;
  }
  for (const img of document.images) {
    if (img.naturalWidth > 0 && img.clientWidth > img.naturalWidth * 1.1) out.upscaled++;
  }
  return out;
}
"""


def judge(w, m):
    issues = []
    if m["scrollWidth"] > w + 1:
        issues.append(("error", f"horizontal overflow ({m['scrollWidth']}px > {w}px); culprits: {', '.join(m['overflow']) or 'unknown'}"))
    if w >= 1920 and m["contentSpan"] > 1800:
        issues.append(("warn", f"content spans {m['contentSpan']}px; cap it in a centered container (about 1280 to 1600px) and keep full-bleed backgrounds only"))
    if w >= 1920 and m["contentSpan"] and m["contentLeft"] < w * 0.08 and m["contentRight"] < w * 0.6:
        issues.append(("warn", "content hugs the left edge on a wide screen; center the container"))
    if m["longLines"]:
        issues.append(("warn", f"{m['longLines']} paragraph(s) exceed about 100 characters per line; limit measure to 45-75ch"))
    if w <= 768 and m["tinyText"]:
        issues.append(("warn", f"{m['tinyText']} text element(s) below 12px"))
    if w <= 768 and m["smallTargets"]:
        issues.append(("warn", f"{m['smallTargets']} control(s) smaller than 44x44px"))
    if m["upscaled"]:
        issues.append(("warn", f"{m['upscaled']} image(s) rendered larger than their source; supply larger sources or srcset"))
    return issues


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("url")
    ap.add_argument("--out", default=".ofa/viewports")
    ap.add_argument("--widths", default=",".join(map(str, WIDTHS)))
    ap.add_argument("--chrome", default=None)
    ap.add_argument("--no-shots", action="store_true")
    ap.add_argument("--sweep", action="store_true")
    a = ap.parse_args(argv)
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("error: pip install playwright (then playwright install chromium)", file=sys.stderr)
        return 3
    try:
        widths = [int(x) for x in a.widths.split(",") if x.strip()]
    except ValueError:
        print("error: --widths must be comma-separated integers", file=sys.stderr)
        return 2
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    report, errors = [], 0
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=a.chrome) if a.chrome else p.chromium.launch()
        for w in widths:
            phone = w <= 820
            page = browser.new_page(
                viewport={"width": w, "height": HEIGHTS.get(w, 1080 if w < 2560 else 1440)},
                is_mobile=phone, has_touch=phone, device_scale_factor=3 if w <= 430 else (2 if phone else 1))
            page.goto(a.url, wait_until="networkidle")
            m = page.evaluate(JS)
            issues = judge(w, m)
            if not a.no_shots:
                page.screenshot(path=str(out / f"w{w}.png"))
            page.close()
            errors += sum(1 for s, _ in issues if s == "error")
            report.append({"width": w, "issues": [{"severity": s, "message": t} for s, t in issues]})
        if a.sweep:
            page = browser.new_page(viewport={"width": 230, "height": 800}, is_mobile=True, has_touch=True)
            page.goto(a.url, wait_until="networkidle")
            bad = []
            for w in range(230, 601, 10):
                page.set_viewport_size({"width": w, "height": 800})
                sw = page.evaluate("document.documentElement.scrollWidth")
                if sw > w + 1:
                    bad.append(w)
            page.close()
            errors += len(bad)
            report.append({"width": "sweep 230-600 step 10", "issues": [{"severity": "error", "message": f"horizontal overflow at {w}px"} for w in bad]})
        browser.close()
    print(json.dumps({"url": a.url, "errors": errors, "results": report}, indent=2))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
