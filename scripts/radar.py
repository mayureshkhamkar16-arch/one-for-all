#!/usr/bin/env python3
"""Competitor radar: fetch URLs listed in .ofa/radar.yml, diff vs last snapshot, flag moves.

Usage: python3 scripts/radar.py --run

Only the URLs the user listed. Rate-limited to 1 request per host per 5 seconds. Stdlib only (urllib).
"""
import argparse
import hashlib
import json
import re
import time
import urllib.request
import urllib.error
import sys
from datetime import date
from pathlib import Path

ROOT = Path.cwd()
CFG = ROOT / ".ofa" / "radar.yml"
STORE = ROOT / ".ofa" / "radar"

UA = "OFA-radar/1.0 (public-pages-only)"
PRICE_HINT = re.compile(r"\$[\d,]+|Rs\.?\s*[\d,]+|₹[\d,]+|per\s+month|per\s+year|/mo|/yr", re.I)
HASH_NOISE = re.compile(r"(?:(?:-|/)[a-f0-9]{8,32}(?:\.[a-z0-9]{2,5})?)|(?:nonce|csrf|token)=\"?[^\"\s>]+", re.I)


def parse_cfg():
    if not CFG.exists():
        print(f"WARN: no config at {CFG}; create it with lines like `- https://example.com/pricing` (max 5)", file=sys.stderr)
        return []
    return read_url_list(CFG, 5)


def read_url_list(path, limit):
    """`- https://...` lines from a config file, comments skipped. Shared with legal_alerts.py."""
    urls = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line.startswith("- "):
            line = line[2:].strip()
        if line.startswith(("http://", "https://")):
            urls.append(line)
    return urls[:limit]


def fetch(url, timeout=15):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", errors="replace")


def normalize(html):
    html = HASH_NOISE.sub("", html)
    html = re.sub(r"\s+", " ", html)
    return html


def digest(url):
    return hashlib.sha256(url.encode()).hexdigest()[:12]


def run():
    urls = parse_cfg()
    if not urls:
        return 1
    STORE.mkdir(parents=True, exist_ok=True)
    today = date.today().isoformat()
    report_lines = [f"# Radar  --  {today}", ""]
    for url in urls:
        slug = digest(url)
        prev_path = STORE / f"{slug}-latest.txt"
        try:
            text = fetch(url)
        except Exception as e:
            report_lines.append(f"## {url}\n\n- fetch failed: {e}\n")
            continue
        normalized = normalize(text)
        price_bits = PRICE_HINT.findall(normalized)
        prev_normalized = prev_path.read_text(encoding="utf-8") if prev_path.exists() else ""
        if not prev_normalized:
            change = "first snapshot, no prior to compare"
        else:
            changed = normalized != prev_normalized
            delta_len = abs(len(normalized) - len(prev_normalized))
            prev_prices = set(PRICE_HINT.findall(prev_normalized))
            new_prices = set(price_bits) - prev_prices
            removed_prices = prev_prices - set(price_bits)
            if changed and (new_prices or removed_prices):
                change = f"PRICE MOVED. added: {sorted(new_prices)}; removed: {sorted(removed_prices)}"
            elif changed:
                change = f"content changed (approx {delta_len} chars delta)"
            else:
                change = "no change"
        report_lines.append(f"## {url}\n\n- {change}\n- price hints: {price_bits[:6]}\n")
        prev_path.write_text(normalized, encoding="utf-8")
        time.sleep(5)
    report = "\n".join(report_lines)
    out = STORE / f"{today}.md"
    out.write_text(report, encoding="utf-8")
    print(f"wrote {out}")
    print(report)
    return 0


def main():
    parser = argparse.ArgumentParser(description="Competitor radar: diff 5 pages the user named.")
    parser.add_argument("--run", action="store_true")
    args = parser.parse_args()
    if not args.run:
        parser.print_help()
        return 2
    return run()


if __name__ == "__main__":
    sys.exit(main())
