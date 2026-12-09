#!/usr/bin/env python3
"""Static responsive / all-device anti-pattern scanner (stdlib only).

  responsive_lint.py PATH [PATH ...] [--fail-on error|warn|never] [--ignore RL-03,RL-12] [--json]

Scans .html .htm .css .scss .sass .less .js .jsx .ts .tsx .vue .svelte .php files. It checks SOURCE patterns that commonly
break layouts on some devices (the universal contracts, UC-01). It cannot see computed layout: pair it with the
Playwright viewport sweep (qa-perf-a11y-master). Exit: 0 ok · 1 findings at/above --fail-on (default error) · 2 usage.

RL-01 error  HTML page without viewport meta            RL-08 warn  overflow-x:hidden on html/body (masks overflow bugs)
RL-02 error  viewport blocks zoom (user-scalable=no,    RL-09 warn  <img>/<iframe>/<video> without width+height/aspect
             maximum-scale<5)                           RL-10 warn  backdrop-filter without -webkit- prefix (plain CSS)
RL-03 warn   100vh without dvh/svh alternative          RL-11 warn  fixed bottom bar without safe-area env()
RL-04 error  width:100vw (horizontal-scroll bug)        RL-12 warn  static inline style attribute (prefer your styling system)
RL-05 warn   fixed px width > 360 (not max-/min-)       RL-13 warn  userAgent sniffing (use feature detection)
RL-06 warn   :hover rules not gated by (hover:hover)    RL-14 warn  html/body font-size in px (blocks user text scaling)
RL-07 warn   input/select/textarea font-size < 16px (iOS zoom-on-focus)
"""
import json
import os
import re
import sys

EXT = {".html", ".htm", ".css", ".scss", ".sass", ".less", ".js", ".jsx", ".ts", ".tsx", ".vue", ".svelte", ".php"}
SKIP_DIRS = {"node_modules", ".git", "dist", "build", ".next", "vendor", "__pycache__", "coverage"}
SEV = {"error": 2, "warn": 1}
RULES = {
    "RL-01": "error", "RL-02": "error", "RL-03": "warn", "RL-04": "error", "RL-05": "warn", "RL-06": "warn", "RL-07": "warn",
    "RL-08": "warn", "RL-09": "warn", "RL-10": "warn", "RL-11": "warn", "RL-12": "warn", "RL-13": "warn", "RL-14": "warn",
}


def line_of(text, pos):
    return text.count("\n", 0, pos) + 1


def strip_comments(t):
    t = re.sub(r"/\*.*?\*/", lambda m: re.sub(r"[^\n]", " ", m.group(0)), t, flags=re.S)
    t = re.sub(r"<!--.*?-->", lambda m: re.sub(r"[^\n]", " ", m.group(0)), t, flags=re.S)
    return t


def css_blocks(t):
    for m in re.finditer(r"([^{}]+)\{([^{}]*)\}", t):
        yield m.group(1).strip(), m.group(2), m.start()


def lint_text(path, raw):
    t = strip_comments(raw)
    ext = os.path.splitext(path)[1].lower()
    out = []

    def add(rule, pos, msg):
        out.append({"file": path, "line": line_of(t, pos), "rule": rule, "severity": RULES[rule], "message": msg})

    is_page = ext in {".html", ".htm", ".php"} and re.search(r"<html[\s>]", t, re.I) and re.search(r"<head[\s>]", t, re.I)
    vp = re.search(r"<meta[^>]+name=[\"']viewport[\"'][^>]*>", t, re.I)
    if is_page and not vp:
        add("RL-01", 0, "no <meta name=viewport> - mobile browsers render a ~980px desktop layout")
    if vp:
        tag = vp.group(0)
        if re.search(r"user-scalable\s*=\s*(no|0)", tag, re.I):
            add("RL-02", vp.start(), "user-scalable=no blocks pinch-zoom (accessibility + WCAG 1.4.4)")
        m = re.search(r"maximum-scale\s*=\s*([0-9.]+)", tag, re.I)
        if m and float(m.group(1)) < 5:
            add("RL-02", vp.start(), f"maximum-scale={m.group(1)} restricts zoom")

    css_like = ext in {".css", ".scss", ".sass", ".less", ".vue", ".svelte"} or "<style" in t.lower()
    if css_like or ext in {".html", ".htm", ".php"}:
        for m in re.finditer(r"(?<![\w-])(?:min-)?height\s*:\s*100vh\b", t):
            window = t[max(0, m.start() - 200): m.end() + 200]
            if not re.search(r"\b(dvh|svh|lvh)\b|-webkit-fill-available", window):
                add("RL-03", m.start(), "100vh jumps with mobile browser toolbars; use 100svh/100dvh with 100vh fallback")
        for m in re.finditer(r"(?<![\w-])width\s*:\s*100vw\b", t):
            add("RL-04", m.start(), "100vw includes the scrollbar -> horizontal scroll; use 100% / inline-size:100%")
        for m in re.finditer(r"(?<![\w-])width\s*:\s*(\d{3,5})px", t):
            if int(m.group(1)) > 360:
                add("RL-05", m.start(), f"fixed width {m.group(1)}px overflows small screens; use max-width/%/rem/clamp()")
        has_hover_gate = re.search(r"hover\s*:\s*hover", t)
        for sel, body, pos in css_blocks(t):
            if ":hover" in sel and not has_hover_gate:
                add("RL-06", pos, "hover styles without @media (hover:hover) - sticky hover on touch devices")
                break
        for sel, body, pos in css_blocks(t):
            if re.search(r"(^|[\s,>+~])(input|select|textarea)\b", sel):
                m = re.search(r"font-size\s*:\s*(\d+(?:\.\d+)?)px", body)
                if m and float(m.group(1)) < 16:
                    add("RL-07", pos, f"form control font-size {m.group(1)}px < 16px -> iOS Safari zooms on focus")
            if re.search(r"(^|,)\s*(html|body)\s*(,|$)", sel):
                if re.search(r"overflow-x\s*:\s*hidden", body):
                    add("RL-08", pos, "overflow-x:hidden on html/body hides, not fixes, overflow; find the overflowing element")
                if re.search(r"(?<![\w-])font-size\s*:\s*\d+(\.\d+)?px", body):
                    add("RL-14", pos, "px font-size on html/body ignores user text-size settings; use % / rem")
        for m in re.finditer(r"(?<![-\w])backdrop-filter\s*:", t):
            window = t[max(0, m.start() - 160): m.end() + 160]
            if "-webkit-backdrop-filter" not in window:
                add("RL-10", m.start(), "add -webkit-backdrop-filter for Safari support or verify current Baseline support")
        if re.search(r"position\s*:\s*fixed", t) and re.search(r"bottom\s*:\s*0", t) and "safe-area-inset" not in t:
            m = re.search(r"position\s*:\s*fixed", t)
            add("RL-11", m.start(), "fixed bottom element without env(safe-area-inset-bottom) - hidden by iPhone home indicator")

    if ext in {".html", ".htm", ".php", ".jsx", ".tsx", ".vue", ".svelte"}:
        for m in re.finditer(r"<(img|iframe|video)\b[^>]*>", t, re.I):
            tag = m.group(0)
            if re.search(r"\bfill\b|aspect-|aspect_ratio|aspect-ratio", tag):
                continue
            has_w = re.search(r"\bwidth\s*=", tag, re.I)
            has_h = re.search(r"\bheight\s*=", tag, re.I)
            if not (has_w and has_h):
                add("RL-09", m.start(), f"<{m.group(1).lower()}> without width+height (or aspect-ratio) causes layout shift")
        for m in re.finditer(r"\sstyle\s*=\s*(\"[^\"]*\"|'[^']*'|\{\{)", t):
            if not re.match(r"\s*style\s*=\s*[\"']\s*--", m.group(0)):
                add("RL-12", m.start(), "static inline style attribute - prefer your styling system (classes, modules, tokens); runtime values are fine")
    if re.search(r"navigator\s*\.\s*userAgent|\buser-agent\b.*sniff", t):
        m = re.search(r"navigator\s*\.\s*userAgent", t)
        if m:
            add("RL-13", m.start(), "UA sniffing breaks on new/foreign browsers; use feature detection (@supports, 'x' in window)")
    return out


def walk(paths):
    for p in paths:
        if os.path.isfile(p):
            yield p
        else:
            for root, dirs, files in os.walk(p):
                dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
                for f in sorted(files):
                    if os.path.splitext(f)[1].lower() in EXT:
                        yield os.path.join(root, f)


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    paths, fail_on, ignore, as_json = [], "error", set(), False
    i = 0
    try:
        while i < len(argv):
            a = argv[i]
            if a == "--fail-on":
                fail_on = argv[i + 1]; i += 1
                if fail_on not in ("error", "warn", "never"):
                    raise ValueError("--fail-on must be error|warn|never")
            elif a == "--ignore":
                ignore = {x.strip() for x in argv[i + 1].split(",") if x.strip()}; i += 1
            elif a == "--json":
                as_json = True
            elif a.startswith("--"):
                raise ValueError(f"unknown option {a}")
            else:
                paths.append(a)
            i += 1
        for p in paths:
            if not os.path.exists(p):
                raise ValueError(f"path not found: {p}")
    except (IndexError, ValueError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    if not paths:
        print("error: PATH required", file=sys.stderr)
        return 2
    findings, scanned = [], 0
    for f in walk(paths):
        try:
            raw = open(f, encoding="utf-8", errors="ignore").read()
        except OSError:
            continue
        scanned += 1
        findings += [x for x in lint_text(f, raw) if x["rule"] not in ignore]
    errs = sum(1 for x in findings if x["severity"] == "error")
    warns = len(findings) - errs
    if as_json:
        print(json.dumps({"scanned": scanned, "errors": errs, "warnings": warns, "findings": findings}, indent=2))
    else:
        for x in sorted(findings, key=lambda x: (x["file"], x["line"])):
            print(f"{x['file']}:{x['line']}: {x['severity'].upper()} {x['rule']} {x['message']}")
        print(f"scanned {scanned} file(s): {errs} error(s), {warns} warning(s)")
    if fail_on == "never":
        return 0
    return 1 if (errs or (fail_on == "warn" and warns)) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
