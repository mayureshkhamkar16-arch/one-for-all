#!/usr/bin/env python3
"""Self-update: find what in OFA has gone stale and what the outside world changed, then propose patches.

  self_update.py check [--root DIR] [--offline] [--json]   stale references + package drift + newer OFA release
  self_update.py upgrade                                    print the one-line reinstall for the latest OFA

Stale: each reference file's last git commit date against its class limit (security, models, pricing 30 days;
legal, SEO, design trends 90; everything else 180), plus `as_of` dates via freshness_scan.py. Drift: latest npm and
PyPI majors of the tools OFA recommends versus the majors its references mention. Release: version on the GitHub
main branch versus the installed plugin.json. Writes .ofa/self-update.md for the self-update agent, which verifies
each item with dated sources before patching (references/61). Never edits files itself. Honors OFA_OFFLINE=1.
Stdlib only. Exit: 0 nothing stale, 1 proposals written, 2 usage.
"""
import datetime as dt
import json
import os
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent
CLASSES = [(r"security|29-seven|harden|incident", 30), (r"model|25-|35-advisor|pricing|cost|finops", 30),
           (r"legal|seo|36-|37-|38-|39-|40-|design|26-live|streams", 90)]
NPM = ["next", "react", "tailwindcss", "gsap", "lenis", "three", "vite", "astro", "@playwright/test", "typescript", "svelte", "vue"]
PYPI = ["django", "fastapi", "flask", "pydantic"]
RAW_PKG = "https://raw.githubusercontent.com/mayureshkhamkar16-arch/one-for-all/main/.claude-plugin/plugin.json"


def limit_for(path):
    for rx, days in CLASSES:
        if re.search(rx, path, re.I):
            return days
    return 180


def last_commit(root, rel):
    r = subprocess.run(["git", "-C", str(root), "log", "-1", "--format=%cs", "--", rel], capture_output=True, text=True)
    out = r.stdout.strip()
    return dt.date.fromisoformat(out) if r.returncode == 0 and out else None


def stale_files(root, today):
    rows = []
    for p in sorted((root / "references").rglob("*.md")):
        rel = p.relative_to(root).as_posix()
        d = last_commit(root, rel)
        if d and (today - d).days > limit_for(rel):
            rows.append({"file": rel, "last_change": d.isoformat(), "age_days": (today - d).days, "limit_days": limit_for(rel)})
    return rows


def as_of_stale(root, today):
    sys.path.insert(0, str(ROOT / "scripts"))
    import freshness_scan  # reuse the existing scanner instead of a second regex
    return [r for r in freshness_scan.scan([str(root / "references")], today, 90) if r.get("stale")]


def get_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "ofa-self-update/3"})
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.loads(r.read().decode("utf-8"))


def mentioned_majors(root, pkg):
    name = re.escape(pkg.split("/")[-1].replace(".js", ""))
    rx = re.compile(rf"\b{name}(?:\.js)?(?:@|\s+v?)(\d{{1,3}})(?:\.\d+)*\b", re.I)
    found = set()
    for p in (root / "references").rglob("*.md"):
        found.update(int(m) for m in rx.findall(p.read_text(encoding="utf-8", errors="ignore")))
    return found


def drift(root):
    rows = []
    for pkg in NPM + PYPI:
        try:
            latest = get_json(f"https://registry.npmjs.org/{pkg}/latest")["version"] if pkg in NPM else get_json(f"https://pypi.org/pypi/{pkg}/json")["info"]["version"]
        except (OSError, ValueError, KeyError):
            continue
        major = int(re.match(r"\d+", latest).group(0))
        old = sorted(m for m in mentioned_majors(root, pkg) if m < major)
        if old:
            rows.append({"package": pkg, "latest": latest, "references_mention_majors": old})
    return rows


def release(root):
    try:
        remote = get_json(RAW_PKG).get("version")
        local = json.loads((root / ".codex-plugin" / "plugin.json").read_text(encoding="utf-8")).get("version")
    except (OSError, ValueError):
        return None
    key = lambda v: tuple(int(x) for x in re.findall(r"\d+", v or "0")[:3])
    return {"installed": local, "latest": remote, "newer": key(remote) > key(local)}


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if argv else 2
    if argv[0] == "upgrade":
        print("curl -fsSL https://raw.githubusercontent.com/mayureshkhamkar16-arch/one-for-all/main/quick-install.sh -o /tmp/ofa-install.sh && bash /tmp/ofa-install.sh")
        print("or in Claude Code: /plugin marketplace update one-for-all")
        return 0
    if argv[0] != "check":
        print(__doc__, file=sys.stderr)
        return 2
    root = Path(argv[argv.index("--root") + 1]) if "--root" in argv else ROOT
    offline = "--offline" in argv or os.environ.get("OFA_OFFLINE") == "1"
    today = dt.date.today()
    rep = {"date": today.isoformat(), "stale_files": stale_files(root, today), "stale_as_of": as_of_stale(root, today),
           "drift": [] if offline else drift(root), "release": None if offline else release(root)}
    n = len(rep["stale_files"]) + len(rep["stale_as_of"]) + len(rep["drift"]) + bool(rep["release"] and rep["release"]["newer"])
    out = Path(".ofa")
    out.mkdir(exist_ok=True)
    lines = [f"# Self-update proposals ({today})", "", "Verify each item with a dated primary source before patching. Never quote a stale fact.", ""]
    if rep["release"] and rep["release"]["newer"]:
        lines.append(f"- OFA {rep['release']['latest']} is out (installed {rep['release']['installed']}): run `python3 scripts/self_update.py upgrade`.")
    lines += [f"- Re-verify `{r['file']}`: unchanged for {r['age_days']} days (limit {r['limit_days']})." for r in rep["stale_files"]]
    lines += [f"- `as_of {r['as_of']}` is {r['age_days']} days old in references/{r['file']}." for r in rep["stale_as_of"]]
    lines += [f"- {d['package']} is at {d['latest']}; references still mention major {d['references_mention_majors']}." for d in rep["drift"]]
    (out / "self-update.md").write_text("\n".join(lines) + ("\n- nothing stale\n" if not n else "\n"), encoding="utf-8")
    print(json.dumps(rep, indent=1, default=str) if "--json" in argv else "\n".join(lines[4:]) or "nothing stale")
    return 1 if n else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
