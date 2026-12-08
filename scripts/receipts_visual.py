#!/usr/bin/env python3
"""Visual receipts: take a screenshot of a URL or local HTML file using headless chromium.

Usage:
  python3 scripts/receipts_visual.py --url http://localhost:3000 --out .ofa/receipts/<session>/shot.png
  python3 scripts/receipts_visual.py --file path/to/index.html --out .ofa/receipts/<session>/shot.png [--mobile]

Uses the pre-installed chromium at /opt/pw-browsers/chromium (cloud env) or playwright chromium (local).
Honors OFA_OFFLINE: file mode works; URL mode refused when pointing to non-local hosts.
Stdlib only when calling playwright CLI; if playwright is not present the script falls back to returning a text receipt placeholder.
"""
import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlparse


CHROMIUM_PATHS = [
    "/opt/pw-browsers/chromium",
    "/usr/bin/chromium",
    "/usr/bin/chromium-browser",
    "/usr/bin/google-chrome",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
]


def pick_chromium():
    for p in CHROMIUM_PATHS:
        if os.path.isfile(p) or (os.path.isdir(p) and os.access(p, os.X_OK)):
            return p
    which = shutil.which("chromium") or shutil.which("chromium-browser") or shutil.which("google-chrome")
    return which


def is_local(url):
    host = urlparse(url).hostname or ""
    return host in ("localhost", "127.0.0.1", "0.0.0.0", "::1") or host.endswith(".local")


def shoot(target, out, mobile):
    out_path = Path(out)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    try:
        import json
        script = f"""
import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True, args=['--no-sandbox'])
        ctx_kwargs = {{}}
        if {mobile!r}:
            iphone = p.devices.get('iPhone 13')
            if iphone: ctx_kwargs = iphone
        context = await browser.new_context(**ctx_kwargs)
        page = await context.new_page()
        await page.goto({target!r}, wait_until='domcontentloaded', timeout=20000)
        await page.screenshot(path={str(out_path)!r}, full_page=True)
        await browser.close()

asyncio.run(main())
"""
        r = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True, timeout=60)
        if r.returncode == 0 and out_path.exists():
            print(f"shot: {out_path}")
            return 0
        print(r.stderr.strip() or "playwright failed", file=sys.stderr)
    except Exception as e:
        print(f"playwright path failed: {e}", file=sys.stderr)

    chromium = pick_chromium()
    if not chromium:
        print("no chromium/playwright available; writing a text placeholder", file=sys.stderr)
        out_path.with_suffix(".txt").write_text(f"no-shot: {target}\n", encoding="utf-8")
        return 0
    try:
        subprocess.run([chromium, "--headless", "--no-sandbox", "--disable-gpu",
                        f"--screenshot={out_path}", "--window-size=1280,2400", target],
                       capture_output=True, text=True, timeout=60, check=True)
        print(f"shot: {out_path}")
        return 0
    except subprocess.CalledProcessError as e:
        print(f"chromium failed: {e.stderr}", file=sys.stderr)
        return 2


def main():
    parser = argparse.ArgumentParser(description="Capture a visual receipt.")
    g = parser.add_mutually_exclusive_group(required=True)
    g.add_argument("--url")
    g.add_argument("--file")
    parser.add_argument("--out", required=True)
    parser.add_argument("--mobile", action="store_true")
    args = parser.parse_args()

    if args.url:
        if os.environ.get("OFA_OFFLINE") == "1" and not is_local(args.url):
            print("OFA_OFFLINE=1 blocks external URLs; use --file instead.", file=sys.stderr)
            return 2
        target = args.url
    else:
        p = Path(args.file).resolve()
        if not p.exists():
            print(f"not found: {p}", file=sys.stderr); return 2
        target = p.as_uri()

    return shoot(target, args.out, args.mobile)


if __name__ == "__main__":
    sys.exit(main())
