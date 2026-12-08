#!/usr/bin/env python3
"""Legal change alerts: fetch public legal pages, hash contents, flag diffs, draft PR body.

Usage: python3 scripts/legal_alerts.py --run

Config at .ofa/legal-alerts.yml: one URL per line prefixed with `- `. Max 20 URLs. Rate-limited to 1 request per source per hour (local throttle file).
Stdlib only.
"""
import argparse
import hashlib
import time
import urllib.request
import sys
from datetime import date, datetime
from pathlib import Path

ROOT = Path.cwd()
CFG = ROOT / ".ofa" / "legal-alerts.yml"
STATE = ROOT / ".ofa" / "legal-alerts"
UA = "OFA-legal-alerts/1.0"


def load_cfg():
    if not CFG.exists():
        print(f"WARN: no config at {CFG}; add one URL per line prefixed with `- `", file=sys.stderr)
        return []
    urls = []
    for line in CFG.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("- "):
            line = line[2:].strip()
        if line.startswith("http"):
            urls.append(line)
    return urls[:20]


def can_fetch(slug, min_hours=1):
    STATE.mkdir(parents=True, exist_ok=True)
    stamp = STATE / f"{slug}.last"
    if stamp.exists():
        age_h = (time.time() - stamp.stat().st_mtime) / 3600
        if age_h < min_hours:
            return False
    stamp.touch()
    return True


def digest_url(url):
    return hashlib.sha256(url.encode()).hexdigest()[:12]


def run():
    urls = load_cfg()
    if not urls:
        return 1
    STATE.mkdir(parents=True, exist_ok=True)
    today = date.today().isoformat()
    report = [f"# Legal alerts  --  {today}", ""]
    changes = 0
    for url in urls:
        slug = digest_url(url)
        if not can_fetch(slug):
            report.append(f"- {url}: throttled (checked within last hour)")
            continue
        prev_hash_file = STATE / f"{slug}.hash"
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=20) as r:
                body = r.read()
        except Exception as e:
            report.append(f"- {url}: fetch failed ({e})")
            continue
        cur_hash = hashlib.sha256(body).hexdigest()
        prev_hash = prev_hash_file.read_text(encoding="utf-8").strip() if prev_hash_file.exists() else ""
        if not prev_hash:
            report.append(f"- {url}: first snapshot (hash {cur_hash[:10]})")
        elif cur_hash != prev_hash:
            changes += 1
            report.append(f"- {url}: CHANGED (was {prev_hash[:10]}, now {cur_hash[:10]})")
            report.append(f"  - review the source; if a clause change affects the project, open a PR.")
        else:
            report.append(f"- {url}: no change (hash {cur_hash[:10]})")
        prev_hash_file.write_text(cur_hash, encoding="utf-8")
    report.append("")
    report.append(f"Changes detected: {changes}")
    report.append("")
    report.append("Guidance: this flags page-level change; it does not read the clauses. Open the source URL and compare before opening a PR. Named local counsel still ships.")
    out = STATE / f"{today}-report.md"
    out.write_text("\n".join(report), encoding="utf-8")
    print("\n".join(report))
    return 0


def main():
    parser = argparse.ArgumentParser(description="Legal change alerts.")
    parser.add_argument("--run", action="store_true")
    args = parser.parse_args()
    if not args.run:
        parser.print_help()
        return 2
    return run()


if __name__ == "__main__":
    sys.exit(main())
