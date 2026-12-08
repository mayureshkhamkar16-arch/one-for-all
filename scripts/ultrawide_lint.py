#!/usr/bin/env python3
"""Static check for ultra-wide screen behavior (stdlib only). Companion to responsive_lint.py.

  ultrawide_lint.py PATH [PATH ...] [--json] [--fail-on-warn]

UW-01 warn  full HTML page with inline styles only and no content max-width (stretches on 2560px+ screens)
UW-02 warn  responsive rules exist but none at or above 1536px (no large-screen behavior)
UW-03 warn  unbounded viewport-unit font size (font-size in vw without clamp or min/max)
Use viewport_audit.py for the real-browser check. Exit 1 only with --fail-on-warn and findings.
"""
import json
import os
import re
import sys

EXT = {".html", ".htm", ".css", ".scss", ".less", ".jsx", ".tsx", ".vue", ".svelte", ".php"}
SKIP = {"node_modules", ".git", "dist", "build", ".next", "vendor", "__pycache__", "coverage"}


def lint_text(path, raw):
    t = re.sub(r"/\*.*?\*/|<!--.*?-->", "", raw, flags=re.S)
    ext = os.path.splitext(path)[1].lower()
    out = []

    def add(rule, msg):
        out.append({"file": path, "rule": rule, "severity": "warn", "message": msg})

    page = ext in {".html", ".htm", ".php"} and re.search(r"<html[\s>]", t, re.I) and re.search(r"<head[\s>]", t, re.I)
    if page and not re.search(r"rel=[\"']stylesheet", t, re.I) and not re.search(r"max-width|max-w-|max-inline-size|\bcontainer\b", t):
        add("UW-01", "no content max-width: layout stretches edge to edge on 2560px+ screens; use a centered capped container")
    mins = [float(x) * (16 if u in ("em", "rem") else 1) for x, u in re.findall(r"min-width\s*:\s*([\d.]+)(px|em|rem)", t)]
    tw = set(re.findall(r"\b(sm|md|lg|xl):", t))
    if (len(mins) >= 2 or len(tw) >= 2) and not any(v >= 1536 for v in mins) and not re.search(r"\b(2xl|3xl|4xl):|min-\[", t):
        add("UW-02", "responsive rules stop below 1536px; add a large-screen rule or a capped container for 1920 to 5120px")
    for m in re.finditer(r"font-size\s*:\s*([^;}]+)", t):
        v = m.group(1)
        if re.search(r"\dvw\b", v) and not re.search(r"clamp\(|min\(|max\(", v):
            add("UW-03", f"font-size '{v.strip()}' grows without bound on wide screens; wrap in clamp()")
            break
    return out


def walk(paths):
    for p in paths:
        if os.path.isfile(p):
            yield p
        for root, dirs, files in os.walk(p):
            dirs[:] = [d for d in dirs if d not in SKIP]
            for f in files:
                if os.path.splitext(f)[1].lower() in EXT:
                    yield os.path.join(root, f)


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    paths = [a for a in argv if not a.startswith("--")]
    findings = []
    for f in walk(paths):
        try:
            findings += lint_text(f, open(f, encoding="utf-8", errors="replace").read())
        except OSError:
            continue
    if "--json" in argv:
        print(json.dumps(findings, indent=2))
    else:
        for x in findings:
            print(f"{x['file']}: {x['rule']} {x['message']}")
        print(f"{len(findings)} finding(s)")
    return 1 if findings and "--fail-on-warn" in argv else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
