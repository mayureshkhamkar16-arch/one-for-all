#!/usr/bin/env python3
"""Deterministic AI-slop detector for UI and code. No model call, runs in CI and on every write.

  slop_scan.py PATH [PATH ...] [--fail-on error|warn|never] [--only design|code] [--ignore SL-D03,SL-C02] [--json]

Design rules SL-D* (html, css, scss, jsx, tsx, vue, svelte, astro, php): AI-tell palettes and gradients, gradient
headline text, eyebrow-label spam, identical shadow cards, glass overuse, centered-everything, hype copy,
lorem ipsum and placeholder images, plus the interaction floor: transition all, slow hover, blocked zoom or paste,
removed focus outline, small input text, inline styles.
Code rules SL-C* (py, js, ts, jsx, tsx, mjs, go, rb, php): swallowed errors, hardcoded secrets, eval, debug prints,
TODO stubs, commented-out code, what-comments, pass-through wrappers, repeated lines, three-deep nested loops, any.
Sources: references/36 and 59 (rules written in our own words from impeccable, taste-skill, frontend-design,
emilkowalski/skills and the Vercel web interface guidelines).
Exit: 0 clean at the --fail-on level (default error), 1 findings at or above it, 2 usage.
"""
import json
import os
import re
import sys

sys.dont_write_bytecode = True
DESIGN_EXT = {".html", ".htm", ".css", ".scss", ".sass", ".less", ".jsx", ".tsx", ".vue", ".svelte", ".astro", ".php"}
CODE_EXT = {".py", ".js", ".ts", ".jsx", ".tsx", ".mjs", ".cjs", ".go", ".rb", ".php"}
SKIP = {".git", "node_modules", "dist", "build", ".next", "vendor", "__pycache__", ".venv", "venv", "coverage", ".ofa", "out", "target"}
TESTY = re.compile(r"(^|/)(tests?|__tests__|spec|e2e|fixtures?)(/|$)|\.(test|spec)\.\w+$")

# (id, severity, regex, message, fix) applied per line
LINE_RULES = {
    "design": [
        ("SL-D01", "warn", r"from-(purple|violet|indigo|fuchsia)-\d+[^\"'`]*to-(pink|blue|cyan|fuchsia|purple)-\d+|linear-gradient\([^)]*#(8b5cf6|a855f7|6366f1|7c3aed|ec4899)",
         "default AI purple-to-pink/blue gradient", "pick a palette from references/38 tied to the brand, not the model default"),
        ("SL-D03", "error", r"transition\s*:\s*all\b|\btransition-all\b", "transition: all animates layout and color by accident",
         "list the exact properties (transform, opacity) and keep them under 300ms"),
        ("SL-D04", "warn", r"\bduration-(500|700|1000)\b|transition[^;{]*\b(0\.[5-9]|[1-9](\.\d+)?)s\b", "hover or UI transition slower than 400ms",
         "UI feedback under 300ms, exits faster than enters, ease-out cubic-bezier(0.23,1,0.32,1)"),
        ("SL-D05", "error", r"user-scalable\s*=\s*(no|0)|maximum-scale\s*=\s*1(\.0)?\b", "viewport blocks pinch zoom",
         "remove user-scalable=no and maximum-scale=1"),
        ("SL-D06", "error", r"onPaste\s*=\s*\{?[^}]*preventDefault|addEventListener\(\s*['\"]paste['\"][^)]*preventDefault", "paste is blocked",
         "never block paste, password managers and accessibility tools need it"),
        ("SL-D08", "error", r"\blorem ipsum\b", "lorem ipsum left in UI", "write the real copy or a specific draft"),
        ("SL-D09", "warn", r"via\.placeholder\.com|placehold\.co|placekitten|source\.unsplash\.com|picsum\.photos", "placeholder image service",
         "use real product images or a designed illustration"),
        ("SL-D12", "warn", r"\b(unlock the power|revolutioniz\w+|supercharge|seamless(ly)?|elevate your|game[- ]chang\w+|cutting[- ]edge|empower\w* you|next[- ]level|unleash)\b",
         "hype copy (AI tell)", "say what the product does with a number or a concrete outcome"),
        ("SL-D16", "error", r"outline\s*:\s*(none|0)\b|\boutline-none\b", "focus outline removed",
         "keep a visible :focus-visible style (2px ring, 3:1 contrast)"),
        ("SL-D21", "warn", r"\sstyle\s*=\s*[\"']|style=\{\{", "inline style", "move to Tailwind utilities or design tokens"),
        ("SL-D23", "warn", r">\s*Welcome to\b", "generic 'Welcome to' hero", "lead with the user's outcome, not a greeting"),
    ],
    "code": [
        ("SL-C02", "warn", r"\b(TODO|FIXME|XXX|HACK)\b|implement (this )?later|placeholder implementation", "unfinished stub",
         "finish it or delete it; no TODO stubs in shipped code"),
        ("SL-C04", "error", r"catch\s*\(\s*\w*\s*\)\s*\{\s*\}|except(\s+(Exception|BaseException)(\s+as\s+\w+)?)?\s*:\s*pass\b|\.catch\(\s*\(\s*\)\s*=>\s*\{\s*\}\s*\)", "error swallowed silently",
         "handle it, log it with context, or let it propagate"),
        ("SL-C08", "error", r"(?i)\b(api[_-]?key|secret|passw(or)?d|access[_-]?token|private[_-]?key)\b\s*[:=]\s*['\"][A-Za-z0-9_\-/+=]{12,}['\"]", "hardcoded secret",
         "move to an environment variable, rotate the leaked value"),
        ("SL-C09", "error", r"(?<![\w.])eval\s*\(|new Function\s*\(", "eval or new Function", "parse data explicitly; never execute strings"),
        ("SL-C10", "warn", r"dangerouslySetInnerHTML|\.innerHTML\s*=", "raw HTML injection point", "render text, or sanitize with a vetted library"),
        ("SL-C06", "warn", r"(//|#)\s*(increment|decrement|loop (through|over)|set \w+ to|return the|call the|initiali[sz]e (the )?variable|create a new)\b",
         "comment says what, not why", "delete it, or explain why the code is this way"),
        ("SL-C05", "warn", r":\s*any\b(?![-\w])|as any\b", "TypeScript any", "type it, or use unknown and narrow"),
    ],
}
DEBUG_RX = re.compile(r"^\s*(console\.(log|debug)\(|print\(|var_dump\(|fmt\.Println\(\"debug)")
CODEY_COMMENT = re.compile(r"^\s*(//|#)\s*(\w+(\.\w+)*\s*\(.*\)\s*;?|\w+\s*=\s*.+|return\b.*|if\s*\(.*\)\s*\{?|for\s*\(.*\)|import\s+\w+|const\s+\w+\s*=)\s*$")
WRAPPER_PY = re.compile(r"^\s*def (\w+)\(([^)]*)\):\s*\n\s+return ([\w.]+)\(\2\)\s*$", re.M)
WRAPPER_JS = re.compile(r"(?:function\s+(\w+)\s*\(([^)]*)\)\s*\{\s*return\s+([\w.]+)\(\2\);?\s*\}|const\s+(\w+)\s*=\s*\(([^)]*)\)\s*=>\s*([\w.]+)\(\5\))")


def walk(paths):
    for p in paths:
        if os.path.isfile(p):
            yield p
            continue
        for dp, dns, fns in os.walk(p):
            dns[:] = [d for d in dns if d not in SKIP]
            for fn in fns:
                yield os.path.join(dp, fn)


def scan_file(path, kinds, ignore):
    ext = os.path.splitext(path)[1].lower()
    groups = [k for k in kinds if ext in (DESIGN_EXT if k == "design" else CODE_EXT)]
    if not groups:
        return [], {}
    try:
        text = open(path, encoding="utf-8", errors="ignore").read()
    except OSError:
        return [], {}
    if len(text) > 1_500_000 or ".min." in path:
        return [], {}
    out, lines, testy = [], text.splitlines(), bool(TESTY.search(path.replace(os.sep, "/")))

    def add(rid, sev, line, msg, fix):
        if rid not in ignore:
            out.append({"rule": rid, "severity": sev, "file": path, "line": line, "msg": msg, "fix": fix})

    for g in groups:
        for i, line in enumerate(lines, 1):
            if "slop-ok" in line:  # explicit, reviewed exception
                continue
            for rid, sev, rx, msg, fix in LINE_RULES[g]:
                if g == "code" and ((testy and rid in ("SL-C08", "SL-C05")) or (rid == "SL-C05" and ext not in (".ts", ".tsx"))):
                    continue
                if re.search(rx, line, re.I if rid not in ("SL-C02", "SL-C08") else 0):
                    add(rid, sev, i, msg, fix)
    counts = {}
    if "design" in groups:
        for key, rx in (("gradtext", r"bg-clip-text[^\"'`]*text-transparent|text-transparent[^\"'`]*bg-clip-text|background-clip\s*:\s*text"),
                        ("eyebrow", r"uppercase[^\"'`]*tracking-(widest|\[0\.\d+em\])[^\"'`]*text-xs|text-xs[^\"'`]*uppercase[^\"'`]*tracking-widest"),
                        ("card", r"rounded-(2xl|3xl)[^\"'`]*shadow-(lg|xl|2xl)|shadow-(lg|xl|2xl)[^\"'`]*rounded-(2xl|3xl)"),
                        ("glass", r"backdrop-blur|backdrop-filter\s*:\s*blur"), ("center", r"\btext-center\b|text-align\s*:\s*center"),
                        ("left", r"\btext-left\b|text-align\s*:\s*left"), ("arrow", "→|&rarr;"), ("important", r"!important"),
                        ("font", r"font-family\s*:[^;]*|font-(sans|serif|mono)\b|fontFamily"), ("inter", r"\b(Inter|Roboto|Arial|Open Sans)\b"),
                        ("emoji", "[\U0001F300-\U0001FAFF\u2600-\u27BF]")):
            counts[key] = len(re.findall(rx, text))
        for i, line in enumerate(lines, 1):
            if re.search(r"<input\b|<textarea\b|<select\b", line) and re.search(r"\btext-(xs|sm)\b|font-size\s*:\s*(1[0-5]|[0-9])px", line):
                add("SL-D07", "warn", i, "form field text under 16px (iOS zooms the page)", "use 16px or more on inputs")
    if "code" in groups and not testy:
        run = 0
        for i, line in enumerate(lines, 1):
            if DEBUG_RX.search(line) and not path.endswith((".py",)) or (path.endswith(".py") and re.match(r"^\s*print\(\s*f?[\"'](debug|here|xxx|got here)\b", line, re.I)):
                add("SL-C03", "warn", i, "debug print left in source", "remove it or use the project logger")
            run = run + 1 if CODEY_COMMENT.match(line) else 0
            if run == 3:
                add("SL-C01", "warn", i - 2, "commented-out code block", "delete it; git keeps history")
        for m in re.finditer(r"except(\s+(Exception|BaseException)(\s+as\s+\w+)?)?\s*:\s*\n\s*pass\b|catch\s*\([^)]*\)\s*\{\s*\n\s*\}", text):
            add("SL-C04", "error", text.count("\n", 0, m.start()) + 1, "error swallowed silently", "handle it, log it with context, or let it propagate")
        for rx in (WRAPPER_PY, WRAPPER_JS):
            for m in rx.finditer(text):
                add("SL-C11", "warn", text.count("\n", 0, m.start()) + 1, "pass-through wrapper adds a name and nothing else", "call the wrapped function directly")
        seen = {}
        for i, line in enumerate(lines, 1):
            s = line.strip()
            if len(s) > 30 and not s.startswith(("//", "#", "*", "import", "from", "<", "}", ")")) and not s.endswith((":", "{")):
                seen.setdefault(s, []).append(i)
        for s, at in seen.items():
            if len(at) >= 4:
                add("SL-C12", "warn", at[0], f"same line repeated {len(at)} times", "extract one helper or loop")
        if path.endswith(".py"):
            stack = []
            for i, line in enumerate(lines, 1):
                m = re.match(r"^(\s*)for\b", line)
                if line.strip():
                    ind = len(line) - len(line.lstrip())
                    stack = [x for x in stack if x < ind]
                    if m:
                        stack.append(ind)
                        if len(stack) == 3:
                            add("SL-C13", "warn", i, "three nested loops (likely O(n^3))", "index with a dict or set first (references/23)")
    return out, counts


def duplicate_blocks(files, ignore, window=6):
    """Copy-paste detector: the same 6 normalized code lines in two places means a helper should be reused."""
    if "SL-C14" in ignore:
        return []
    seen, out, reported = {}, [], set()
    for f in files:
        if os.path.splitext(f)[1].lower() not in CODE_EXT or TESTY.search(f.replace(os.sep, "/")):
            continue
        try:
            raw = open(f, encoding="utf-8", errors="ignore").read().splitlines()
        except OSError:
            continue
        norm = [(i, re.sub(r"\s+", " ", l.strip())) for i, l in enumerate(raw, 1)]
        norm = [(i, l) for i, l in norm if len(l) > 3 and not l.startswith(("//", "#", "*", "import ", "from ", "}", ")", "]"))]
        for k in range(len(norm) - window + 1):
            chunk = "\n".join(l for _, l in norm[k:k + window])
            if len(chunk) < 160:
                continue
            first = seen.setdefault(chunk, (f, norm[k][0]))
            key = (first, f)
            if first != (f, norm[k][0]) and key not in reported and not (first[0] == f and abs(first[1] - norm[k][0]) < window):
                reported.add(key)
                out.append({"rule": "SL-C14", "severity": "warn", "file": f, "line": norm[k][0],
                            "msg": f"duplicated block, same code at {first[0]}:{first[1]}", "fix": "reuse one helper instead of a second copy"})
    return out


def project_rules(counts, ignore):
    out = []

    def add(rid, sev, msg, fix):
        if rid not in ignore:
            out.append({"rule": rid, "severity": sev, "file": "(project)", "line": 0, "msg": msg, "fix": fix})

    c = lambda k: counts.get(k, 0)
    if c("gradtext") > 2:
        add("SL-D10", "warn", f"gradient headline text used {c('gradtext')} times", "one signature moment at most; solid type elsewhere")
    if c("eyebrow") > 3:
        add("SL-D18", "warn", f"{c('eyebrow')} uppercase tracked eyebrow labels", "drop most; let hierarchy come from size and weight")
    if c("card") > 6:
        add("SL-D13", "warn", f"{c('card')} identical rounded shadow cards", "vary the layout: list, table, bento, or one feature in depth")
    if c("glass") > 4:
        add("SL-D19", "warn", f"backdrop blur used {c('glass')} times", "keep glass for one overlay; it costs GPU and contrast")
    if c("center") > 15 and c("center") > 2 * max(1, c("left")):
        add("SL-D15", "warn", f"centered text {c('center')} times vs left {c('left')}", "left-align body copy; center only short headings")
    if c("arrow") > 5:
        add("SL-D14", "warn", f"{c('arrow')} arrows on links or CTAs", "keep the arrow for the one primary action")
    if c("important") > 10:
        add("SL-D20", "warn", f"{c('important')} !important rules", "fix specificity instead")
    if c("font") and c("inter") >= c("font"):
        add("SL-D02", "warn", "only default fonts (Inter, Roboto, Arial, Open Sans)", "pick a real pairing from references/40")
    if c("emoji") > 3:
        add("SL-D11", "warn", f"{c('emoji')} emoji used as UI icons", "use an icon set with consistent stroke and size")
    return out


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if argv else 2

    def opt(name, default):
        if name in argv:
            i = argv.index(name)
            if i + 1 < len(argv):
                return argv[i + 1]
            raise SystemExit(f"{name} needs a value")
        return default

    fail_on = opt("--fail-on", "error")
    kinds = [opt("--only", None)] if "--only" in argv else ["design", "code"]
    ignore = set(filter(None, opt("--ignore", "").split(",")))
    flags_with_values = {"--fail-on", "--only", "--ignore"}
    paths = [a for i, a in enumerate(argv) if not a.startswith("--") and (i == 0 or argv[i - 1] not in flags_with_values)]
    if fail_on not in ("error", "warn", "never") or not paths or any(k not in ("design", "code") for k in kinds):
        print(__doc__, file=sys.stderr)
        return 2
    findings, totals, files = [], {}, list(walk(paths))
    if "code" in kinds:
        findings += duplicate_blocks(files, ignore)
    for f in files:
        fs, counts = scan_file(f, kinds, ignore)
        findings += fs
        for k, v in counts.items():
            totals[k] = totals.get(k, 0) + v
    findings += project_rules(totals, ignore)
    findings.sort(key=lambda x: (x["severity"] != "error", x["file"], x["line"]))
    if "--json" in argv:
        print(json.dumps(findings, indent=1))
    else:
        for x in findings:
            print(f"{x['severity']:5} {x['rule']} {x['file']}:{x['line']} {x['msg']}. Fix: {x['fix']}")
        e = sum(x["severity"] == "error" for x in findings)
        print(f"{len(findings)} findings ({e} error, {len(findings) - e} warn)")
    worst = {"error": any(x["severity"] == "error" for x in findings), "warn": bool(findings), "never": False}[fail_on]
    return 1 if worst else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
