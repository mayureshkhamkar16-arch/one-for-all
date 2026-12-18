#!/usr/bin/env python3
"""Speed engine: find what is slow, make it faster, and prove it still behaves the same (stdlib only).

  speed.py scan PATH... [--fix] [--json]        slow-code rules (N+1, regex in loops, blocking I/O, effects
                                                without deps, heavy imports, quadratic lookups, eager images)
  speed.py profile [--top 15] [--out DIR] -- CMD ...   hottest functions of a real run (Node or Python)
  speed.py record NAME --fn FILE:FUNC --inputs CASES.jsonl [--runs 5]
  speed.py record NAME --cmd "COMMAND" [--inputs CASES.jsonl] [--runs 3]
  speed.py check NAME [--fresh 200] [--seed 7]  same answers as the recording (+ fresh inputs vs the original)
  speed.py bench NAME [--runs 5]                original vs current timing
  speed.py gate NAME [--min-speedup 1.1] [--fresh 200]   check + fresh inputs + bench + scan, exit 1 on any miss
  speed.py restore NAME                          put the recorded original back
  speed.py hook                                  PostToolUse hook: reads the tool call JSON on stdin

How a speed-up is proven (references/65): `record` runs the ORIGINAL on every case and saves each answer
(return value, error, what the call did to its arguments, what it printed) plus a copy of the source. You
rewrite the code (better algorithm or data structure per references/23, batching, caching). `gate` replays
every recorded case and, for --fn targets, also runs fresh inputs (recorded ones with one change) through
the saved original and the new code side by side, so a rewrite that only memorised the recording fails.
Then it times both and passes only when every answer matches and the new code is faster.

CASES.jsonl: one JSON array of positional arguments per line (or {"args": [...], "kwargs": {...}} for Python).
For --cmd, each line is a JSON array of extra arguments or {"args": [...], "stdin": "..."}.
--fn supports .py and .js/.mjs/.cjs/.ts (Node 22.18+ runs .ts). Output goes to .ofa/speed/<NAME>/.
Exit: 0 pass, 1 a check failed, 2 usage error. Opt out of the hook with OFA_SPEED=off.
"""
import json
import os
import random
import re
import shlex
import shutil
import statistics
import subprocess
import sys
import tempfile
import time

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = ".ofa/speed"
SKIP_DIRS = {"node_modules", ".git", "dist", "build", ".next", "vendor", "__pycache__", "coverage", ".ofa", "venv", ".venv"}
LANG = {".js": "js", ".jsx": "js", ".mjs": "js", ".cjs": "js", ".ts": "js", ".tsx": "js", ".vue": "js",
        ".svelte": "js", ".py": "py", ".php": "php", ".html": "html", ".htm": "html"}
MARKUP = {".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte", ".php"}
OK_MARK = "ofa-speed: ok"

# ---------------------------------------------------------------- scan rules
# level "fix": the hook hands it back to the model to fix now. "advise": reported, never blocks.
RULES = {
    "SP-01": ("fix", "I/O call awaited inside a loop (N+1): one round trip per item",
              "Run the calls together: await Promise.all(items.map(...)) / asyncio.gather(...) keeps the same order and the same per-item results (nulls included), so behavior stays identical; for big lists use one query with IN plus a lookup map that restores order and missing items, or eager loading (include, select_related, with)."),
    "SP-02": ("advise", "Regex with a fixed pattern compiled inside a loop",
              "Hoist it to a module-level constant. V8 and Python cache compiled patterns, so the gain is small: measure with speed.py gate before calling it a speed-up."),
    "SP-03": ("fix", "Blocking call inside request or async code stalls every other user",
              "Use the async form: fs.promises / child_process.execFile with await, asyncio.sleep, httpx.AsyncClient or aiohttp."),
    "SP-04": ("advise", "Whole-library import ships far more code than used",
              "Import only what you use (lodash-es/pick or a native method); swap moment for Intl, date-fns or dayjs."),
    "SP-05": ("advise", "JSON round trip used as a deep clone",
              "Use structuredClone(x) (keeps Dates, Maps and Sets; throws on functions, so check the data first)."),
    "SP-06": ("advise", "Linear search inside a loop is O(n*m)",
              "Build a Set or Map once before the loop and look up in O(1) (references/23)."),
    "SP-07": ("fix", "useEffect without a dependency array runs after every render",
              "Pass the dependency array: [] to run once, or [a, b] for the values it reads."),
    "SP-08": ("advise", "Image or iframe below the first one loads eagerly",
              "Add loading=\"lazy\" decoding=\"async\" (speed.py scan --fix does it; the first image stays eager for LCP)."),
    "SP-09": ("advise", "Script in <head> blocks rendering",
              "Add defer (or async for independent scripts, or type=\"module\")."),
    "SP-10": ("advise", "list.pop(0) / insert(0, x) is O(n) per call",
              "Use collections.deque with popleft() / appendleft() (references/23)."),
    "SP-11": ("advise", "Regex built from a variable inside a loop",
              "Build each distinct pattern once (cache it in a Map/dict keyed by the pattern)."),
}

LOOP_JS = re.compile(r"\b(for|while)\s*\(|\bfor\s+await\s*\(|\bdo\s*\{")
CB_JS = re.compile(r"\.(map|forEach|filter|reduce|flatMap|some|every|find|findIndex|sort)\s*\(")
IO_JS = re.compile(r"\b(fetch|axios(\.\w+)?|got|ky|ofetch|\$fetch)\s*\(|\b(prisma|db|knex|sequelize|mongoose|supabase|pool|client|model|repo|repository|collection|redis|sql|drizzle|kysely)\b[\w.]*\.(find\w*|query|get|select|insert|update|delete|upsert|execute|count|aggregate|from|raw)\s*\(")
SYNC_JS = re.compile(r"\b(readFileSync|writeFileSync|appendFileSync|readdirSync|statSync|existsSync|execSync|spawnSync|execFileSync)\s*\(")
SERVER_JS = re.compile(r"\b(app|router|server)\.(get|post|put|patch|delete|use|all|route)\s*\(|export\s+(async\s+)?function\s+(GET|POST|PUT|PATCH|DELETE)\b|\(\s*req\s*,\s*res\b|createServer\s*\(|\bfastify\b|\bnew Hono\b|\bexpress\s*\(\s*\)")
IO_PY = re.compile(r"\brequests\.(get|post|put|patch|delete|head)\s*\(|\bhttpx\.(get|post|put|patch|delete)\s*\(|\burlopen\s*\(|\.objects\.(get|filter|create|exclude|count)\s*\(|\b(session|cursor|conn|connection|db)\.(query|execute|get|scalar|scalars)\s*\(|\bawait\s+[\w.]+\.(fetch\w*|execute|get|find\w*|query)\s*\(")
IO_PHP = re.compile(r"->(query|prepare|execute)\s*\(|\bDB::|::(find|where|first|all)\s*\(|->get\(\)|\bmysqli_query\s*\(|\bfile_get_contents\s*\(\s*['\"]https?:|\bcurl_exec\s*\(")
# new RegExp("literal") or a backtick literal without ${}: the pattern never changes, so it can be hoisted.
FIXED_REGEX_JS = re.compile(r"""new RegExp\(\s*(?:(['"])(?:\\.|(?!\1).)*\1|`(?:\\.|\$(?!\{)|[^`$\\])*`)\s*[,)]""")
HEAVY_IMPORT = re.compile(r"""(from\s+['"](lodash|moment|moment-timezone)['"])|(require\(\s*['"](lodash|moment)['"]\s*\))|(import\s+\*\s+as\s+\w+\s+from\s+['"](lodash|@mui/icons-material|react-icons/\w+|lucide-react)['"])""")
# Receivers named like collections (ids, users, itemList); a string's .includes is not a linear scan of items.
LOOKUP_JS = re.compile(r"(?<![\]\)'\"`\w$.])(?:[A-Za-z_$][\w$]*\.)*[A-Za-z_$][\w$]*(?:s|List|Array|Arr|Ids|Items)\.(includes|indexOf|find|findIndex|some)\s*\(")


def strip_js(line, state):
    """Blank out strings and comments so braces and calls inside them are not counted."""
    out, i, n = [], 0, len(line)
    while i < n:
        if state["block"]:
            j = line.find("*/", i)
            if j < 0:
                return "".join(out)
            state["block"], i = False, j + 2
            continue
        c = line[i]
        if c == "/" and line[i:i + 2] == "/*":
            state["block"], i = True, i + 2
            continue
        if c == "/" and line[i:i + 2] == "//":
            break
        if c == "#" and state.get("hash"):
            break
        if c in "'\"`":
            j = i + 1
            while j < n and line[j] != c:
                j += 2 if line[j] == "\\" else 1
            out.append(c + c)
            i = j + 1
            continue
        out.append(c)
        i += 1
    return "".join(out)


def brace_ctx(lines, php=False):
    """Per line: (inside a loop body, inside a loop or iteration callback, the stripped code)."""
    stack, res, state, pending = [], [], {"block": False, "hash": php}, None
    for raw in lines:
        code = strip_js(raw, state)
        in_loop = "loop" in stack or pending == "loop"
        in_iter = in_loop or "cb" in stack or pending == "cb"
        res.append((in_loop, in_iter, code))
        kind = "loop" if LOOP_JS.search(code) else ("cb" if CB_JS.search(code) else None)
        carry, opened = pending, False
        for ch in code:
            if ch == "{":
                stack.append(kind or carry or "block")
                kind, carry, opened = None, None, True
            elif ch == "}" and stack:
                stack.pop()
        end = code.rstrip()
        if not end:
            continue  # a blank line keeps a pending header for the line after it
        # A header whose body starts on the next line: `for (...)` with no brace yet, or `.map(x =>`.
        if kind == "loop" and not opened and not end.endswith(";"):
            pending = "loop"
        elif kind == "cb" and not opened and end.endswith(("=>", "(", ",")):
            pending = "cb"
        else:
            pending = None
    return res


def py_ctx(lines):
    """Per line: (inside a loop body, inside an async def)."""
    blocks, res = [], []
    for ln in lines:
        s = ln.split("#", 1)[0]
        if not s.strip():
            res.append((any(k == "loop" for _, k in blocks), _in_async(blocks)))
            continue
        ind = len(ln) - len(ln.lstrip())
        while blocks and blocks[-1][0] >= ind:
            blocks.pop()
        res.append((any(k == "loop" for _, k in blocks), _in_async(blocks)))
        if re.match(r"\s*(async\s+)?(for|while)\b.*:\s*$", s):
            blocks.append((ind, "loop"))
        elif re.match(r"\s*async\s+def\b", s):
            blocks.append((ind, "async"))
        elif re.match(r"\s*(def|class)\b", s):
            blocks.append((ind, "def"))
    return res


def _in_async(blocks):
    for _, k in reversed(blocks):
        if k in ("async", "def"):
            return k == "async"
    return False


def effects_without_deps(text):
    """Line numbers of useEffect/useLayoutEffect calls that have no second argument."""
    hits = []
    for m in re.finditer(r"\buse(Layout)?Effect\s*\(", text):
        depth, i, commas, n = 1, m.end(), 0, len(text)
        while i < n and depth:
            c = text[i]
            if c in "'\"`":
                j = i + 1
                while j < n and text[j] != c:
                    j += 2 if text[j] == "\\" else 1
                i = j + 1
                continue
            if text.startswith("//", i):
                j = text.find("\n", i)
                i = n if j < 0 else j
                continue
            if text.startswith("/*", i):
                j = text.find("*/", i + 2)
                i = n if j < 0 else j + 2
                continue
            if c in "([{":
                depth += 1
            elif c in ")]}":
                depth -= 1
            elif c == "," and depth == 1:
                commas += 1
            i += 1
        if commas == 0:
            hits.append(text.count("\n", 0, m.start()) + 1)
    return hits


def scan_text(path, text):
    ext = os.path.splitext(path)[1].lower()
    lang = LANG.get(ext)
    if not lang:
        return []
    lines = text.split("\n")
    out = []

    def add(rule, ln):
        prev = lines[ln - 2].strip() if ln >= 2 else ""
        # The escape covers its own line, or the next line when it sits on a comment-only line.
        if OK_MARK in lines[ln - 1] or (OK_MARK in prev and prev.startswith(("//", "#", "/*", "*", "<!--", "{/*"))):
            return
        level, title, fix = RULES[rule]
        out.append({"file": path, "line": ln, "rule": rule, "level": level, "title": title, "fix": fix,
                    "code": lines[ln - 1].strip()[:160]})

    if lang in ("js", "php"):
        ctx = brace_ctx(lines, php=lang == "php")
        server = bool(SERVER_JS.search(text)) if lang == "js" else False
        for i, (in_loop, in_iter, code) in enumerate(ctx, 1):
            raw = lines[i - 1]
            hdr = LOOP_JS.search(code)
            tail = code[hdr.end():] if hdr else ""
            if lang == "js":
                if (in_loop and re.search(r"\bawait\b", code) and IO_JS.search(code)) or (hdr and re.search(r"\bawait\b", tail) and IO_JS.search(tail)):
                    add("SP-01", i)
                cb = CB_JS.search(code)
                if (in_iter or hdr or cb) and "new RegExp" in code:
                    if FIXED_REGEX_JS.search(raw):
                        add("SP-02", i)
                    else:
                        add("SP-11", i)
                if server and SYNC_JS.search(code) and raw[:1] in (" ", "\t"):
                    add("SP-03", i)
                if HEAVY_IMPORT.search(raw):
                    add("SP-04", i)
                if re.search(r"JSON\.parse\(\s*JSON\.stringify\(", code):
                    add("SP-05", i)
                if (in_iter and LOOKUP_JS.search(code) and not re.search(r"^\s*(import|export)\b", code)) or (cb and LOOKUP_JS.search(code[cb.end():])):
                    add("SP-06", i)
            else:
                if in_loop and IO_PHP.search(raw):
                    add("SP-01", i)
        if lang == "js":
            for ln in effects_without_deps(text):
                add("SP-07", ln)
    if lang == "py":
        for i, (in_loop, in_async) in enumerate(py_ctx(lines), 1):
            s = lines[i - 1].split("#", 1)[0]
            comp = re.search(r"[\[\({][^\]\)}]*\bre\.compile\(.*\bfor\b.+\bin\b", s)
            if in_loop and IO_PY.search(s):
                add("SP-01", i)
            if (in_loop or comp) and re.search(r"\bre\.compile\(", s):
                add("SP-02" if re.search(r"re\.compile\(\s*[rbuRBU]{0,2}(['\"])", s) else "SP-11", i)
            if in_async and re.search(r"\btime\.sleep\(|\brequests\.(get|post|put|patch|delete|head)\(|\burlopen\(", s):
                add("SP-03", i)
            if re.search(r"\.pop\(\s*0\s*\)|\.insert\(\s*0\s*,", s):
                add("SP-10", i)
    if ext in MARKUP:
        imgs = 0
        for m in re.finditer(r"<(img|iframe)\b[^>]*>", text, re.I):
            is_img = m.group(1).lower() == "img"
            first = is_img and imgs == 0
            imgs += is_img
            if not first and not re.search(r"\bloading\s*=", m.group(0), re.I):
                add("SP-08", text.count("\n", 0, m.start()) + 1)
        head = re.search(r"<head\b.*?</head>", text, re.I | re.S)
        if head:
            for m in re.finditer(r"<script\b[^>]*\bsrc\s*=[^>]*>", head.group(0), re.I):
                if not re.search(r"\b(defer|async)\b|type\s*=\s*['\"]module", m.group(0), re.I):
                    add("SP-09", text.count("\n", 0, head.start() + m.start()) + 1)
    return out


def fix_text(path, text):
    """Safe fixes only (no change to what the code computes): lazy-load every image but the first, and iframes."""
    if os.path.splitext(path)[1].lower() not in MARKUP:
        return text, 0
    count = {"n": 0, "img": 0}

    def sub(m):
        tag, name = m.group(0), m.group(1).lower()
        first = name == "img" and count["img"] == 0
        if name == "img":
            count["img"] += 1
        if first or re.search(r"\bloading\s*=", tag, re.I) or OK_MARK in tag:
            return tag
        count["n"] += 1
        add = ' loading="lazy"' + ("" if name != "img" or re.search(r"\bdecoding\s*=", tag, re.I) else ' decoding="async"')
        end = "/>" if tag.endswith("/>") else ">"
        return tag[: len(tag) - len(end)].rstrip() + add + (" " if end == "/>" else "") + end
    return re.sub(r"<(img|iframe)\b[^>]*>", sub, text, flags=re.I), count["n"]


def walk(paths):
    for p in paths:
        if os.path.isfile(p):
            yield p
            continue
        for root, dirs, files in os.walk(p):
            dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
            for f in sorted(files):
                if os.path.splitext(f)[1].lower() in LANG and ".min." not in f:
                    yield os.path.join(root, f)


def read(path):
    if os.path.getsize(path) > 1_000_000:
        return None
    with open(path, encoding="utf-8", errors="replace", newline="") as f:
        return f.read()


def cmd_scan(paths, do_fix=False, as_json=False):
    findings, fixed = [], 0
    for p in walk(paths):
        text = read(p)
        if text is None:
            continue
        if do_fix:
            new, n = fix_text(p, text)
            if n:
                with open(p, "w", encoding="utf-8", newline="") as f:
                    f.write(new)
                fixed += n
                text = new
        findings += scan_text(p, text)
    if as_json:
        print(json.dumps({"findings": findings, "fixed": fixed}, indent=2))
    else:
        for f in findings:
            print(f"{f['file']}:{f['line']} {f['rule']} [{f['level']}] {f['title']}\n    {f['code']}\n    fix: {f['fix']}")
        must = sum(f["level"] == "fix" for f in findings)
        print(f"{len(findings)} finding(s), {must} to fix" + (f", {fixed} safe fix(es) applied" if do_fix else ""))
    return 1 if any(f["level"] == "fix" for f in findings) else 0


# ---------------------------------------------------------------- hook
def cmd_hook(stdin_text):
    """PostToolUse: text rules for .md/.txt (context only), speed rules for code (blocks on 'fix' level)."""
    if os.environ.get("OFA_SPEED", "").lower() in ("off", "0", "false") or os.path.exists(".ofa/speed-off"):
        return 0
    try:
        data = json.loads(stdin_text or "{}")
    except ValueError:
        return 0
    ti = data.get("tool_input") or {}
    path = ti.get("file_path") or ti.get("notebook_path") or ""
    if not path or not os.path.isfile(path):
        return 0
    ext = os.path.splitext(path)[1].lower()
    context, block = [], []
    if ext in (".md", ".txt"):
        p = subprocess.run([sys.executable, "-I", os.path.join(HERE, "lint_text.py"), path], capture_output=True, text=True, timeout=30)
        lines = [ln for ln in (p.stdout + p.stderr).splitlines() if ln.strip()]
        if p.returncode and lines:
            context.append("[OFA text rules] " + "; ".join(lines[:5]))
    elif ext in LANG and not any(part in SKIP_DIRS for part in path.replace("\\", "/").split("/")):
        text = read(path)
        for f in scan_text(path, text) if text is not None else []:
            line = f"{os.path.basename(path)}:{f['line']} {f['rule']} {f['title']}. Fix: {f['fix']}"
            (block if f["level"] == "fix" else context).append(line)
    out = {}
    if block:
        out["decision"] = "block"
        out["reason"] = ("[OFA speed] Fix these slow patterns now, keeping behavior identical:\n- " + "\n- ".join(block[:8]) +
                         f"\nUse the escape comment `{OK_MARK} <reason>` (on that line or the line above) only when the slow form is required, "
                         "for example each call depends on the previous one or a rate limit forbids parallel calls.")
    if context:
        out["hookSpecificOutput"] = {"hookEventName": "PostToolUse", "additionalContext": "\n".join(context[:8])}
    if out:
        print(json.dumps(out))
    return 0


# ---------------------------------------------------------------- profile
def cmd_profile(cmd, top=15, out=ROOT):
    if not cmd:
        print("usage: speed.py profile -- node app.js | python3 script.py ...", file=sys.stderr)
        return 2
    os.makedirs(out, exist_ok=True)
    exe = os.path.basename(cmd[0]).lower()
    t0 = time.perf_counter()
    if exe.startswith("python"):
        pf = os.path.join(out, "profile.pstats")
        p = subprocess.run([cmd[0], "-m", "cProfile", "-o", pf, *cmd[1:]])
        rows, waiting, total = python_profile(pf)
    else:
        d = tempfile.mkdtemp(prefix="cpuprof-", dir=out)
        env = dict(os.environ, NODE_OPTIONS=(os.environ.get("NODE_OPTIONS", "") + f" --cpu-prof --cpu-prof-dir={d}").strip())
        try:
            p = subprocess.run(cmd, env=env)
        except OSError as e:
            print(f"error: {e}", file=sys.stderr)
            return 2
        profs = [os.path.join(d, f) for f in os.listdir(d) if f.endswith(".cpuprofile")]
        if not profs:
            print("no CPU profile was written: profile runs Node (any command that starts node) or Python commands.", file=sys.stderr)
            return 2
        rows, waiting, total = node_profile(profs)
    wall = time.perf_counter() - t0
    rows = sorted(rows, key=lambda r: -r["self_ms"])[:top]
    rep = {"command": cmd, "exit": p.returncode, "wall_s": round(wall, 3), "cpu_ms": round(total, 1), "waiting_ms": round(waiting, 1), "hot": rows}
    with open(os.path.join(out, "profile.json"), "w", encoding="utf-8") as f:
        json.dump(rep, f, indent=2)
    print(f"\nwall {wall:.2f}s, profiled {total:.0f}ms, waiting {waiting:.0f}ms (exit {p.returncode})")
    if total and waiting / (total + waiting) > 0.5:
        print("Mostly waiting (I/O, network, sleep, idle): faster code will not help much. Look at queries, round trips and caching first.")
    print(f"{'self ms':>9} {'%':>6}  function")
    for r in rows:
        print(f"{r['self_ms']:>9.1f} {r['pct']:>5.1f}%  {r['function']}  {r['where']}{'' if r['own'] else '  [library/runtime]'}")
    print(f"saved {out}/profile.json")
    return 0


def _own(path):
    p = path.replace("\\", "/")
    return bool(p) and not any(s in p for s in ("node_modules/", "site-packages/", "dist-packages/", "/lib/python", "node:")) and not p.startswith(("~", "<"))


def node_profile(paths):
    agg, waiting, total = {}, 0.0, 0.0
    for path in paths:
        prof = json.load(open(path, encoding="utf-8"))
        nodes = {n["id"]: n for n in prof["nodes"]}
        for nid, dt in zip(prof.get("samples", []), prof.get("timeDeltas", [])):
            cf = nodes[nid]["callFrame"]
            name, ms = cf.get("functionName") or "(anonymous)", max(dt, 0) / 1000
            if name in ("(idle)", "(program)", "(root)"):
                waiting += ms if name == "(idle)" else 0
                continue
            total += ms
            url = cf.get("url", "").replace("file://", "")
            key = (name, url, cf.get("lineNumber", 0) + 1)
            agg[key] = agg.get(key, 0) + ms
    rows = [{"function": k[0], "where": f"{k[1]}:{k[2]}" if k[1] else "(native)", "self_ms": round(v, 2),
             "pct": round(100 * v / total, 1) if total else 0, "own": _own(k[1])} for k, v in agg.items()]
    return rows, waiting, total


WAIT_PY = re.compile(r"sleep|select|poll|recv|read|acquire|wait|connect|accept|getaddrinfo")


def python_profile(pf):
    import pstats
    st = pstats.Stats(pf).stats
    rows, waiting, total = [], 0.0, 0.0
    for (file, line, func), (_cc, _nc, tt, _ct, _callers) in st.items():
        ms = tt * 1000
        if file == "~" and WAIT_PY.search(func):
            waiting += ms
            continue
        total += ms
        rows.append({"function": func, "where": f"{file}:{line}" if file != "~" else "(builtin)", "self_ms": round(ms, 2), "own": _own(file)})
    for r in rows:
        r["pct"] = round(100 * r["self_ms"] / total, 1) if total else 0
    return rows, waiting, total


# ---------------------------------------------------------------- behaviour recording
PY_DRIVER = r'''
import contextlib, importlib.util, io, json, math, os, sys, time
sys.dont_write_bytecode = True
a = json.loads(os.environ["OFA_SPEED_ARGS"])
sys.path.insert(0, os.path.dirname(os.path.abspath(a["file"])))
spec = importlib.util.spec_from_file_location("ofa_speed_target", a["file"])
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
fn = mod
for part in a["func"].split("."):
    fn = getattr(fn, part)
def enc(x, seen=()):
    if isinstance(x, bool) or x is None or isinstance(x, (int, str)):
        return x
    if isinstance(x, float):
        if math.isnan(x): return {"$float": "nan"}
        if math.isinf(x): return {"$float": "inf" if x > 0 else "-inf"}
        if x == 0 and math.copysign(1.0, x) < 0: return {"$float": "-0"}
        return x
    if id(x) in seen: return {"$circular": True}
    seen = seen + (id(x),)
    if isinstance(x, list): return [enc(v, seen) for v in x]
    if isinstance(x, tuple): return {"$tuple": [enc(v, seen) for v in x]}
    if isinstance(x, dict): return {"$dict": [[enc(k, seen), enc(v, seen)] for k, v in x.items()]}
    if isinstance(x, (set, frozenset)): return {"$set": sorted(json.dumps(enc(v, seen)) for v in x)}
    if isinstance(x, (bytes, bytearray)): return {"$bytes": bytes(x).hex()}
    if hasattr(x, "__dict__") and not callable(x): return {"$obj": type(x).__name__, "attrs": enc(vars(x), seen)}
    return {"$repr": repr(x)}
def call(c):
    args, kwargs = (c.get("args", []), c.get("kwargs", {})) if isinstance(c, dict) else (c, {})
    return args, kwargs
cases = [json.loads(l) for l in open(a["inputs"], encoding="utf-8") if l.strip()]
if a["mode"] == "run":
    with open(a["out"], "w", encoding="utf-8") as out:
        for c in cases:
            args, kwargs = call(c)
            buf = io.StringIO()
            try:
                with contextlib.redirect_stdout(buf):
                    r = fn(*args, **kwargs)
                rec = {"result": enc(r)}
            except Exception as e:
                rec = {"error": type(e).__name__, "message": str(e)}
            rec["args_after"] = enc([args, kwargs])
            if buf.getvalue(): rec["stdout"] = buf.getvalue()
            out.write(json.dumps(rec, ensure_ascii=False) + "\n")
else:
    raw = [l for l in open(a["inputs"], encoding="utf-8") if l.strip()]
    times, errors = [], 0
    for _ in range(a["runs"]):
        fresh = [call(json.loads(l)) for l in raw]
        sink = io.StringIO()
        t0 = time.perf_counter()
        with contextlib.redirect_stdout(sink):
            for args, kwargs in fresh:
                try: fn(*args, **kwargs)
                except Exception: errors += 1  # recorded inputs may raise; the timing still counts them
        times.append(time.perf_counter() - t0)
    json.dump({"seconds": times, "errors": errors}, open(a["out"], "w"))
'''

JS_DRIVER = r'''
const fs = require("fs"), path = require("path"), { pathToFileURL } = require("url");
const a = JSON.parse(process.env.OFA_SPEED_ARGS);
const enc = (x, seen = new Set()) => {
  if (x === undefined) return { $undefined: true };
  if (typeof x === "number") {
    if (Number.isNaN(x)) return { $num: "NaN" };
    if (!Number.isFinite(x)) return { $num: x > 0 ? "Infinity" : "-Infinity" };
    if (Object.is(x, -0)) return { $num: "-0" };
    return x;
  }
  if (typeof x === "bigint") return { $bigint: x.toString() };
  if (x === null || typeof x === "string" || typeof x === "boolean") return x;
  if (typeof x === "function") return { $function: x.name || "anonymous" };
  if (typeof x === "symbol") return { $symbol: String(x) };
  if (seen.has(x)) return { $circular: true };
  seen.add(x);
  try {
    if (Array.isArray(x)) return x.map((v) => enc(v, seen));
    if (x instanceof Date) return { $date: isNaN(x) ? "Invalid Date" : x.toISOString() };
    if (x instanceof Map) return { $map: [...x].map(([k, v]) => [enc(k, seen), enc(v, seen)]) };
    if (x instanceof Set) return { $set: [...x].map((v) => enc(v, seen)) };
    if (ArrayBuffer.isView(x)) return { $bytes: Array.from(x) };
    if (x instanceof RegExp) return { $regexp: String(x) };
    if (x instanceof Error) return { $error: x.name, message: x.message };
    const o = {};
    for (const k of Object.keys(x)) o[k] = enc(x[k], seen);
    const proto = Object.getPrototypeOf(x);
    if (proto && proto !== Object.prototype && proto.constructor) return { $obj: proto.constructor.name, props: o };
    return o;
  } finally { seen.delete(x); }
};
(async () => {
  const mod = await import(pathToFileURL(path.resolve(a.file)).href);
  let fn = mod;
  for (const part of a.func.split(".")) fn = fn == null ? undefined : (fn[part] ?? (fn === mod && mod.default ? mod.default[part] : undefined));
  if (typeof fn !== "function") throw new Error(`${a.func} is not an exported function of ${a.file}`);
  const lines = fs.readFileSync(a.inputs, "utf8").split("\n").filter((l) => l.trim());
  const argsOf = (c) => (Array.isArray(c) ? c : c.args || []);
  const realWrite = process.stdout.write.bind(process.stdout);
  if (a.mode === "run") {
    const out = [];
    for (const l of lines) {
      const args = argsOf(JSON.parse(l));
      let printed = "", rec;
      process.stdout.write = (s) => { printed += String(s); return true; };
      try {
        let r = fn(...args);
        if (r && typeof r.then === "function") r = await r;
        rec = { result: enc(r) };
      } catch (e) {
        rec = { error: (e && e.name) || typeof e, message: String(e && e.message !== undefined ? e.message : e) };
      } finally { process.stdout.write = realWrite; }
      rec.args_after = enc(args);
      if (printed) rec.stdout = printed;
      out.push(JSON.stringify(rec));
    }
    fs.writeFileSync(a.out, out.join("\n") + (out.length ? "\n" : ""));
  } else {
    const times = [];
    let errors = 0;
    for (let k = 0; k < a.runs; k++) {
      const fresh = lines.map((l) => argsOf(JSON.parse(l)));
      process.stdout.write = () => true;
      const t0 = process.hrtime.bigint();
      for (const args of fresh) {
        try { const r = fn(...args); if (r && typeof r.then === "function") await r.catch(() => { errors++; }); } catch (e) { errors++; }
      }
      times.push(Number(process.hrtime.bigint() - t0) / 1e9);
      process.stdout.write = realWrite;
    }
    fs.writeFileSync(a.out, JSON.stringify({ seconds: times, errors }));
  }
})().catch((e) => { process.stderr.write(String(e && e.stack || e) + "\n"); process.exit(3); });
'''


def driver(file, func, inputs, mode, runs=1, timeout=600):
    """Run the target function on every input in a child process; returns (records or timings, error)."""
    ext = os.path.splitext(file)[1].lower()
    fd, out = tempfile.mkstemp(suffix=".json")
    os.close(fd)
    args = {"file": os.path.abspath(file), "func": func, "inputs": os.path.abspath(inputs), "mode": mode, "runs": runs, "out": out}
    env = dict(os.environ, OFA_SPEED_ARGS=json.dumps(args), PYTHONDONTWRITEBYTECODE="1")
    if ext == ".py":
        argv = [sys.executable, "-c", PY_DRIVER]
    elif ext in (".js", ".mjs", ".cjs", ".ts", ".mts", ".cts"):
        if not shutil.which("node"):
            return None, "node is not installed"
        argv = ["node", "-e", JS_DRIVER]
    else:
        return None, f"--fn supports .py, .js, .mjs, .cjs and .ts files, not {ext}"
    try:
        p = subprocess.run(argv, env=env, capture_output=True, text=True, timeout=timeout, stdin=subprocess.DEVNULL)
        if p.returncode:
            return None, (p.stderr or p.stdout).strip()[-1500:] or f"driver exit {p.returncode}"
        with open(out, encoding="utf-8") as f:
            if mode == "run":
                return [json.loads(ln) for ln in f if ln.strip()], None
            return json.load(f)["seconds"], None
    except subprocess.TimeoutExpired:
        return None, f"timed out after {timeout}s"
    finally:
        os.remove(out)


def run_cmd_case(cmd, case, timeout=600):
    args, stdin = (case, "") if isinstance(case, list) else (case.get("args", []), case.get("stdin", ""))
    t0 = time.perf_counter()
    try:
        p = subprocess.run(cmd + [str(x) for x in args], input=stdin, capture_output=True, text=True, timeout=timeout)
        return {"stdout": p.stdout, "exit": p.returncode}, time.perf_counter() - t0
    except subprocess.TimeoutExpired:
        return {"stdout": "", "exit": "timeout"}, time.perf_counter() - t0


def sha(path):
    import hashlib
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def load_meta(name):
    d = os.path.join(ROOT, name)
    p = os.path.join(d, "meta.json")
    if not os.path.isfile(p):
        raise SystemExit(f"no recording named {name}: run speed.py record {name} ... first")
    meta = json.load(open(p, encoding="utf-8"))
    cases = [json.loads(ln) for ln in open(os.path.join(d, "cases.jsonl"), encoding="utf-8") if ln.strip()]
    return d, meta, cases


def cmd_record(name, fn=None, cmd=None, inputs=None, runs=None, timeout=600):
    if not re.match(r"^[A-Za-z0-9_.-]+$", name):
        print("NAME may hold letters, digits, dot, dash and underscore only", file=sys.stderr)
        return 2
    if bool(fn) == bool(cmd):
        print("give exactly one of --fn FILE:FUNC or --cmd \"COMMAND\"", file=sys.stderr)
        return 2
    d = os.path.join(ROOT, name)
    os.makedirs(d, exist_ok=True)
    case_path = os.path.join(d, "inputs.jsonl")
    if inputs:
        lines = [ln for ln in open(inputs, encoding="utf-8") if ln.strip()]
        for k, ln in enumerate(lines, 1):
            try:
                json.loads(ln)
            except ValueError as e:
                print(f"{inputs}:{k}: not JSON ({e})", file=sys.stderr)
                return 2
    elif fn:
        print("--fn needs --inputs CASES.jsonl (one JSON array of arguments per line)", file=sys.stderr)
        return 2
    else:
        lines = ["[]\n"]
    with open(case_path, "w", encoding="utf-8") as f:
        f.writelines(ln if ln.endswith("\n") else ln + "\n" for ln in lines)
    if fn:
        file, _, func = fn.rpartition(":")
        if not file or not os.path.isfile(file) or not func:
            print(f"--fn wants FILE:FUNC with an existing file, got {fn}", file=sys.stderr)
            return 2
        runs = runs or 5
        recs, err = driver(file, func, case_path, "run", timeout=timeout)
        if err:
            print(f"record failed: {err}", file=sys.stderr)
            return 1
        again, err = driver(file, func, case_path, "run", timeout=timeout)
        if err or again != recs:
            bad = [k + 1 for k, (x, y) in enumerate(zip(recs, again or [])) if x != y]
            print(f"record failed: the original gives different answers on a second run (cases {bad[:10]}). Make it deterministic (fixed seed, fixed clock) first.", file=sys.stderr)
            return 1
        secs, err = driver(file, func, case_path, "bench", runs=runs, timeout=timeout)
        if err:
            print(f"timing failed: {err}", file=sys.stderr)
            return 1
        ext = os.path.splitext(file)[1]
        shutil.copy2(file, os.path.join(d, "original" + ext))
        meta = {"mode": "fn", "file": os.path.abspath(file), "func": func, "ext": ext, "sha": sha(file), "runs": runs, "original_seconds": secs}
    else:
        argv = shlex.split(cmd)
        runs = runs or 3
        cases_in = [json.loads(ln) for ln in lines]
        recs, secs = [], []
        for k, c in enumerate(cases_in, 1):
            outs, times = [], []
            for _ in range(runs):
                o, t = run_cmd_case(argv, c, timeout)
                outs.append(o)
                times.append(t)
            if any(o != outs[0] for o in outs):
                print(f"record failed: case {k} prints different output on repeated runs. Make it deterministic first.", file=sys.stderr)
                return 1
            if outs[0]["exit"] == "timeout":
                print(f"record failed: case {k} timed out after {timeout}s", file=sys.stderr)
                return 1
            recs.append(outs[0])
            secs.append(times)
        meta = {"mode": "cmd", "cmd": argv, "runs": runs, "original_seconds": [sum(r) for r in zip(*secs)]}
    meta.update({"name": name, "cases": len(recs), "recorded_at": time.strftime("%Y-%m-%dT%H:%M:%S")})
    with open(os.path.join(d, "cases.jsonl"), "w", encoding="utf-8") as f:
        f.writelines(json.dumps(r, ensure_ascii=False) + "\n" for r in recs)
    with open(os.path.join(d, "meta.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, indent=2)
    errs = sum("error" in r for r in recs) if meta["mode"] == "fn" else sum(r["exit"] != 0 for r in recs)
    print(f"recorded {len(recs)} case(s) of the original ({errs} end in an error, kept as expected behavior); "
          f"median {statistics.median(meta['original_seconds']) * 1000:.2f}ms per pass. Saved {d}/")
    print(f"Now make it faster, then run: speed.py gate {name}")
    return 0


def first_diff(a, b):
    sa, sb = json.dumps(a, ensure_ascii=False), json.dumps(b, ensure_ascii=False)
    i = next((k for k, (x, y) in enumerate(zip(sa, sb)) if x != y), min(len(sa), len(sb)))
    lo = max(0, i - 40)
    return f"expected ...{sa[lo:i + 60]}... got ...{sb[lo:i + 60]}..."


def mutate(value, rng):
    """One small change to one place in a JSON value: the input a memorising rewrite has not seen."""
    if isinstance(value, bool):
        return not value
    if isinstance(value, int):
        return rng.choice([value + 1, value - 1, value * 2, 0, -value, value + 7])
    if isinstance(value, float):
        return rng.choice([value + 0.5, value * 2, 0.0, -value, value / 3])
    if isinstance(value, str):
        ops = [lambda s: s + "x", lambda s: s[:-1], lambda s: s[::-1], lambda s: s.upper(), lambda s: "", lambda s: s + " é", lambda s: s * 2]
        return rng.choice(ops)(value)
    if isinstance(value, list):
        if not value:
            return [0]
        op = rng.randrange(5)
        if op == 0:
            return value[:-1]
        if op == 1:
            return value + [value[0]]
        if op == 2:
            return list(reversed(value))
        if op == 3:
            return value[1:] + value[:1]
        k = rng.randrange(len(value))
        return value[:k] + [mutate(value[k], rng)] + value[k + 1:]
    if isinstance(value, dict) and value:
        k = rng.choice(sorted(value))
        return {**value, k: mutate(value[k], rng)}
    return value


def fresh_inputs(inputs_path, count, seed):
    raw = [json.loads(ln) for ln in open(inputs_path, encoding="utf-8") if ln.strip()]
    if not raw or count <= 0:
        return []
    rng, seen, out = random.Random(seed), {json.dumps(r, sort_keys=True) for r in raw}, []
    for _ in range(count * 5):
        if len(out) >= count:
            break
        base = rng.choice(raw)
        args = base.get("args", []) if isinstance(base, dict) else base
        if not isinstance(args, list) or not args:
            continue
        # Change one argument and keep the arity, so the call still reaches the function body.
        k = rng.randrange(len(args))
        new_args = args[:k] + [mutate(args[k], rng)] + args[k + 1:]
        new = {**base, "args": new_args} if isinstance(base, dict) else new_args
        key = json.dumps(new, sort_keys=True)
        if key not in seen:
            seen.add(key)
            out.append(new)
    return out


def check(name, fresh=200, seed=None, timeout=600):
    """Returns a dict with the verdict pieces; prints nothing."""
    d, meta, cases = load_meta(name)
    res = {"cases": len(cases), "matched": 0, "mismatches": [], "fresh": None}
    if meta["mode"] == "fn":
        if not os.path.isfile(meta["file"]):
            res["error"] = f"{meta['file']} is gone"
            return res
        now, err = driver(meta["file"], meta["func"], os.path.join(d, "inputs.jsonl"), "run", timeout=timeout)
        if err:
            res["error"] = err
            return res
        res["unchanged"] = sha(meta["file"]) == meta["sha"]
    else:
        inputs = [json.loads(ln) for ln in open(os.path.join(d, "inputs.jsonl"), encoding="utf-8") if ln.strip()]
        now = [run_cmd_case(meta["cmd"], c, timeout)[0] for c in inputs]
    for k, (want, got) in enumerate(zip(cases, now), 1):
        if want == got:
            res["matched"] += 1
        else:
            res["mismatches"].append({"case": k, "diff": first_diff(want, got)})
    if len(now) != len(cases):
        res["mismatches"].append({"case": 0, "diff": f"expected {len(cases)} answers, got {len(now)}"})
    if meta["mode"] == "fn":
        res["fresh"] = fresh_check(d, meta, fresh, seed if seed is not None else int(time.time()), timeout)
    return res


def fresh_check(d, meta, count, seed, timeout):
    if count <= 0:
        return {"status": "off"}
    gen = fresh_inputs(os.path.join(d, "inputs.jsonl"), count, seed)
    if not gen:
        return {"status": "none", "note": "no new input could be made from the recorded ones (add more varied cases)"}
    fd, path = tempfile.mkstemp(suffix=".jsonl")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.writelines(json.dumps(g) + "\n" for g in gen)
    # The original runs as a sibling file so its own relative imports still resolve.
    sib = os.path.join(os.path.dirname(meta["file"]), f".ofa-speed-orig-{meta['name']}{meta['ext']}")
    try:
        shutil.copy2(os.path.join(d, "original" + meta["ext"]), sib)
        want, err1 = driver(sib, meta["func"], path, "run", timeout=timeout)
        got, err2 = driver(meta["file"], meta["func"], path, "run", timeout=timeout)
    finally:
        os.remove(path)
        if os.path.exists(sib):
            os.remove(sib)
    if err1 or err2:
        return {"status": "error", "note": err1 or err2, "seed": seed}
    bad = [{"input": gen[k], "diff": first_diff(w, g)} for k, (w, g) in enumerate(zip(want, got)) if w != g]
    return {"status": "ran", "n": len(gen), "mismatched": len(bad), "examples": bad[:3], "seed": seed}


def bench(name, runs=None, timeout=600):
    d, meta, _ = load_meta(name)
    runs = runs or meta["runs"]
    if meta["mode"] == "fn":
        sib = os.path.join(os.path.dirname(meta["file"]), f".ofa-speed-orig-{meta['name']}{meta['ext']}")
        inputs = os.path.join(d, "inputs.jsonl")
        try:
            shutil.copy2(os.path.join(d, "original" + meta["ext"]), sib)
            # Interleave runs so machine noise hits both sides alike.
            orig, new = [], []
            for _ in range(runs):
                # Three passes per process, best one kept: the first pass pays for imports and JIT warm-up.
                o, e1 = driver(sib, meta["func"], inputs, "bench", runs=3, timeout=timeout)
                n, e2 = driver(meta["file"], meta["func"], inputs, "bench", runs=3, timeout=timeout)
                if e1 or e2:
                    return {"error": e1 or e2}
                orig.append(min(o))
                new.append(min(n))
        finally:
            if os.path.exists(sib):
                os.remove(sib)
    else:
        inputs = [json.loads(ln) for ln in open(os.path.join(d, "inputs.jsonl"), encoding="utf-8") if ln.strip()]
        orig = meta["original_seconds"]
        new = [sum(run_cmd_case(meta["cmd"], c, timeout)[1] for c in inputs) for _ in range(runs)]
    mo, mn = statistics.median(orig), statistics.median(new)
    return {"original_ms": round(mo * 1000, 3), "current_ms": round(mn * 1000, 3), "speedup": round(mo / mn, 2) if mn > 0 else float("inf"),
            "runs": runs, "same_session": meta["mode"] == "fn"}


def print_check(res):
    if res.get("error"):
        print(f"check: ERROR {res['error']}")
        return False
    ok = res["cases"] > 0 and not res["mismatches"]
    print(f"recorded cases: {res['matched']}/{res['cases']} match" + ("" if res["cases"] else " (no cases: nothing was compared, this is a fail)"))
    for m in res["mismatches"][:5]:
        print(f"  case {m['case']}: {m['diff']}")
    if res.get("unchanged"):
        print("  note: the file is unchanged since record")
    fr = res.get("fresh")
    if fr is not None:
        if fr["status"] == "off":
            print("fresh inputs: off (--fresh 0)")
        elif fr["status"] == "ran":
            print(f"fresh inputs vs the original: {fr['n'] - fr['mismatched']}/{fr['n']} match (seed {fr['seed']})")
            for ex in fr["examples"]:
                print(f"  input {json.dumps(ex['input'])[:120]}: {ex['diff']}")
            ok = ok and fr["mismatched"] == 0
        else:
            print(f"fresh inputs: NOT RUN ({fr.get('note')}); this fails the check")
            ok = False
    return ok


def cmd_gate(name, min_speedup=1.1, fresh=200, seed=None, runs=None, timeout=600):
    d, meta, _ = load_meta(name)
    res = check(name, fresh, seed, timeout)
    same = print_check(res)
    b = bench(name, runs, timeout) if same else {"error": "skipped: answers differ"}
    if "error" in b:
        print(f"bench: {b['error']}")
        fast = False
    else:
        fast = b["speedup"] >= min_speedup
        where = "same session, interleaved" if b["same_session"] else "original timed at record"
        print(f"speed: {b['original_ms']}ms -> {b['current_ms']}ms per pass, {b['speedup']}x (need {min_speedup}x; median of {b['runs']}, {where})")
    findings = []
    if meta["mode"] == "fn" and os.path.isfile(meta["file"]):
        findings = [f for f in scan_text(meta["file"], read(meta["file"]) or "") if f["level"] == "fix"]
        print(f"slow patterns left in {os.path.basename(meta['file'])}: {len(findings)}")
        for f in findings[:5]:
            print(f"  line {f['line']} {f['rule']} {f['title']}")
    passed = same and fast and not findings
    print(f"GATE {'PASS' if passed else 'FAIL'}: {name}" + ("" if passed else f" (if three rewrites fail, run: speed.py restore {name})" if meta["mode"] == "fn" else ""))
    verdict = {"name": name, "pass": passed, "check": res, "bench": b, "patterns": findings}
    with open(os.path.join(d, "gate.json"), "w", encoding="utf-8") as f:
        json.dump(verdict, f, indent=2, default=str)
    os.makedirs("reports", exist_ok=True)
    with open(os.path.join("reports", f"harden-speed-{name}.json"), "w", encoding="utf-8") as f:
        json.dump({"agent": "speed-engineer", "stage": "harden", "status": "done" if passed else "blocked",
                   "findings": [] if passed else [{"id": f"SPEED-{name}", "severity": "S3", "title": f"speed gate failed for {name}",
                                                   "evidence": f"{os.path.join(d, 'gate.json')}", "fix": "see gate.json", "status": "open", "owner": "speed-engineer"}],
                   "gates": {"G-speed": "pass" if passed else "fail"}}, f, indent=2)
    return 0 if passed else 1


def cmd_restore(name):
    d, meta, _ = load_meta(name)
    if meta["mode"] != "fn":
        print("restore works for --fn recordings; for --cmd use git (git checkout -- <files>)", file=sys.stderr)
        return 2
    src = os.path.join(d, "original" + meta["ext"])
    if os.path.isfile(meta["file"]) and sha(meta["file"]) == meta["sha"]:
        print(f"{meta['file']} already is the recorded original")
        return 0
    shutil.copy2(src, meta["file"])
    print(f"restored the recorded original to {meta['file']}")
    return 0


# ---------------------------------------------------------------- CLI
def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    cmd, rest = argv[0], argv[1:]

    def opt(flag, default=None, cast=str):
        if flag in rest:
            i = rest.index(flag)
            if i + 1 >= len(rest):
                raise SystemExit(f"{flag} needs a value")
            v = rest.pop(i + 1)
            rest.pop(i)
            return cast(v)
        return default

    def flag(f):
        if f in rest:
            rest.remove(f)
            return True
        return False

    if cmd == "hook":
        return cmd_hook(sys.stdin.read())
    if cmd == "scan":
        fix, js = flag("--fix"), flag("--json")
        return cmd_scan(rest or ["."], fix, js)
    if cmd == "profile":
        if "--" in rest:
            k = rest.index("--")
            head, tail = rest[:k], rest[k + 1:]
        else:
            head, tail = [], rest
        rest[:] = head
        top, out = opt("--top", 15, int), opt("--out", ROOT)
        return cmd_profile(tail, top, out)
    if not rest:
        print(f"usage: speed.py {cmd} NAME ...", file=sys.stderr)
        return 2
    name = rest.pop(0)
    timeout = opt("--timeout", 600, int)
    if cmd == "record":
        return cmd_record(name, opt("--fn"), opt("--cmd"), opt("--inputs"), opt("--runs", None, int), timeout)
    if cmd == "check":
        return 0 if print_check(check(name, opt("--fresh", 200, int), opt("--seed", None, int), timeout)) else 1
    if cmd == "bench":
        b = bench(name, opt("--runs", None, int), timeout)
        print(json.dumps(b, indent=2))
        return 1 if "error" in b else 0
    if cmd == "gate":
        return cmd_gate(name, opt("--min-speedup", 1.1, float), opt("--fresh", 200, int), opt("--seed", None, int), opt("--runs", None, int), timeout)
    if cmd == "restore":
        return cmd_restore(name)
    print(f"unknown command: {cmd}", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
