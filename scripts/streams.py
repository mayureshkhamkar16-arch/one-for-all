#!/usr/bin/env python3
"""On-demand research streams: pull HN top, GitHub trending, into a digest.

Usage: python3 scripts/streams.py --run [--date YYYY-MM-DD]

Stdlib only (urllib). Public APIs only. No cron here; user triggers manually.
"""
import argparse
import json
import sys
import time
import urllib.request
from datetime import date
from pathlib import Path

ROOT = Path.cwd()
OUT_DIR = ROOT / ".ofa" / "streams"
UA = "OFA-streams/1.0 (public-only)"


def fetch_json(url, timeout=15):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8"))


def hn_top(n=10):
    try:
        ids = fetch_json("https://hacker-news.firebaseio.com/v0/topstories.json")[:n]
    except Exception as e:
        return [], str(e)
    items = []
    for i in ids:
        try:
            doc = fetch_json(f"https://hacker-news.firebaseio.com/v0/item/{i}.json")
            if doc and doc.get("title"):
                items.append({
                    "title": doc.get("title", ""),
                    "url": doc.get("url") or f"https://news.ycombinator.com/item?id={i}",
                    "score": doc.get("score", 0),
                })
            time.sleep(0.25)
        except Exception:
            continue
    return items, None


def run(target_date):
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    hn, err = hn_top()
    lines = [f"# Streams  --  {target_date}", "", "## Hacker News top 10", ""]
    if err:
        lines.append(f"- fetch failed: {err}")
    for item in hn:
        lines.append(f"- [{item['title']}]({item['url']})  ({item['score']} pts)")
    lines += ["", "## GitHub trending", "",
              "- GitHub trending requires the public trending page (no stable API); scrape manually or wait for v2.9 integration.",
              "",
              "## Awwwards / Product Hunt / Mobbin", "",
              "- These sites change markup often; v2.9 adds adapters. For now, open the sites manually and paste a line below.",
              "",
              "_Add your own notes under each heading; this file is yours._"]
    out = OUT_DIR / f"{target_date}.md"
    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {out}")
    print()
    print("\n".join(lines))
    return 0


def main():
    parser = argparse.ArgumentParser(description="On-demand research streams digest.")
    parser.add_argument("--run", action="store_true")
    parser.add_argument("--date", default=date.today().isoformat())
    args = parser.parse_args()
    if not args.run:
        parser.print_help()
        return 2
    return run(args.date)


if __name__ == "__main__":
    sys.exit(main())
