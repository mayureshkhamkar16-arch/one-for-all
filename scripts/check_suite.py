#!/usr/bin/env python3
"""Consistency gate for the whole skill suite (stdlib only). Run after EVERY update (references/15 UC-05).

  check_suite.py [--skills-dir DIR] [--orchestrator one-for-all] [--json] [--allow-missing a,b]

DIR contains one folder per skill (default: parent of this skill). Checks:
CS-01 every skill folder has SKILL.md with valid frontmatter (name == folder, kebab-case, description 1..1024 chars)
CS-02 every specialist in scripts/route.py exists as a skill folder (or is listed in --allow-missing) and has agents/<id>.md
CS-03 every agents/*.md has frontmatter (name == file stem, description, tools) and an entry in agents/README.md
CS-04 every specialist is mentioned in the orchestrator SKILL.md and references/13-specialist-skills.md
CS-05 backticked relative paths in SKILL.md files and agent files resolve (against the skill, or the agent's skill)
CS-06 router fallback files exist
CS-07 no dot-file fixtures/templates inside skills (the skill sync strips dot-files)
CS-08 router self-test: canonical prompts route to the expected specialists/modes
CS-09 no stray __pycache__ / .pyc / node_modules inside skill folders (packaging hygiene)
CS-10 shared script copies are identical (responsive_lint.py in one-for-all and qa-perf-a11y-master)
Exit: 0 all pass · 1 failures · 2 usage error.
"""
import importlib.util
import json
import os
import re
import sys

sys.dont_write_bytecode = True  # never leave __pycache__ inside skill folders (CS-09)

PATH_RX = re.compile(r"`((?:references|scripts|templates|gold|agents|assets)/[A-Za-z0-9_./-]+\.[A-Za-z0-9]+)`")
KEBAB = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def frontmatter(path):
    try:
        t = open(path, encoding="utf-8").read()
    except OSError:
        return None, "unreadable"
    m = re.match(r"^---\n(.*?)\n---\n", t, re.S)
    if not m:
        return None, "no frontmatter"
    fm = {}
    for line in m.group(1).split("\n"):
        mm = re.match(r"^([A-Za-z_-]+):\s*(.*)$", line)
        if mm:
            v = mm.group(2).strip()
            if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
                v = v[1:-1]
            fm[mm.group(1)] = v
    return fm, None


def load_router(orch_dir):
    p = os.path.join(orch_dir, "scripts", "route.py")
    spec = importlib.util.spec_from_file_location("route_mod", p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


SELF_TESTS = [
    ("hacker ne site hack kar di", {"mode": "INCIDENT", "has": ["security-master", "devops-master", "legal-master"], "lacks": ["prompt-forge"], "first_stage_sec": True}),
    ("hacker se sites ko bachana hai rate limiting", {"mode": "HARDEN", "has": ["security-master", "architecture-master", "devops-master", "qa-perf-a11y-master"]}),
    ("build razorpay checkout store php", {"has": ["prompt-forge", "ecommerce-master", "architecture-master", "legal-master", "security-master"]}),
    ("make a premium landing page with gsap scrolltrigger", {"has": ["design-master", "security-master", "qa-perf-a11y-master"], "lacks": ["motion-director"]}),
    ("seo audit traffic drop sitemap", {"has": ["seo-playbook"]}),
    ("write a system prompt for chatbot", {"has": ["prompt-forge"]}),
    ("make instagram post thumbnail", {"has": ["design-master"]}),
    ("promo reel video voice-over", {"has": ["motion-director"]}),
    ("dpdp privacy policy cookie consent", {"has": ["legal-master"]}),
    ("write prd srs and erd diagram", {"has": ["docs-master"]}),
    ("write synopsis and uml diagrams for my mca project", {"has": ["docs-master", "prompt-forge"], "lacks": ["security-master"]}),
    ("solve this leetcode dynamic programming problem", {"has": ["dsa-master"], "lacks": ["security-master"]}),
]


def run(skills_dir, orch="one-for-all", allow_missing=()):
    res = []

    def ok(cid, msg):
        res.append({"id": cid, "ok": True, "msg": msg})

    def bad(cid, msg):
        res.append({"id": cid, "ok": False, "msg": msg})

    if not os.path.isdir(skills_dir):
        bad("CS-01", f"skills dir not found: {skills_dir}")
        return res
    skills = sorted(d for d in os.listdir(skills_dir) if os.path.isfile(os.path.join(skills_dir, d, "SKILL.md")))
    # CS-01
    for s in skills:
        fm, err = frontmatter(os.path.join(skills_dir, s, "SKILL.md"))
        if err:
            bad("CS-01", f"{s}: {err}")
            continue
        problems = []
        if fm.get("name") != s:
            problems.append(f"name '{fm.get('name')}' != folder")
        if not KEBAB.match(fm.get("name", "")):
            problems.append("name not kebab-case")
        d = fm.get("description", "")
        if not (1 <= len(d) <= 1024):
            problems.append(f"description length {len(d)}")
        (bad if problems else ok)("CS-01", f"{s}: " + ("; ".join(problems) or "frontmatter ok"))
    odir = os.path.join(skills_dir, orch)
    if not os.path.isfile(os.path.join(odir, "scripts", "route.py")):
        bad("CS-02", "orchestrator route.py missing")
        return res
    router = load_router(odir)
    spec_ids = list(router.SPECIALISTS)
    skill_md = open(os.path.join(odir, "SKILL.md"), encoding="utf-8").read()
    r13 = open(os.path.join(odir, "references", "13-specialist-skills.md"), encoding="utf-8").read() if os.path.isfile(os.path.join(odir, "references", "13-specialist-skills.md")) else ""
    readme = open(os.path.join(odir, "agents", "README.md"), encoding="utf-8").read() if os.path.isfile(os.path.join(odir, "agents", "README.md")) else ""
    for sid in spec_ids:
        skill_name = router.SPECIALISTS[sid][0]
        standalone = router.SPECIALISTS[sid][1]
        present = skill_name in skills
        if standalone and not present and sid not in allow_missing:
            bad("CS-02", f"{sid}: skill folder missing")
        else:
            ok("CS-02", f"{sid}: skill {'present' if present else 'allowed missing / domain-file only'}")
        ap = os.path.join(odir, "agents", f"{sid}.md")
        (ok if os.path.isfile(ap) else bad)("CS-02", f"{sid}: agents/{sid}.md {'exists' if os.path.isfile(ap) else 'MISSING'}")
        (ok if sid in skill_md else bad)("CS-04", f"{sid}: mentioned in orchestrator SKILL.md")
        (ok if sid in r13 else bad)("CS-04", f"{sid}: listed in references/13-specialist-skills.md")
    # CS-03
    adir = os.path.join(odir, "agents")
    for fn in sorted(os.listdir(adir)) if os.path.isdir(adir) else []:
        if not fn.endswith(".md") or fn == "README.md":
            continue
        stem = fn[:-3]
        fm, err = frontmatter(os.path.join(adir, fn))
        if err:
            bad("CS-03", f"{fn}: {err}")
            continue
        p = []
        if fm.get("name") != stem:
            p.append("name != file stem")
        for k in ("description", "tools"):
            if not fm.get(k):
                p.append(f"missing {k}")
        if f"{stem}.md" not in readme:
            p.append("not listed in agents/README.md")
        (bad if p else ok)("CS-03", f"agents/{fn}: " + ("; ".join(p) or "ok"))
    # CS-05
    def resolve(rel, bases):
        return any(os.path.exists(os.path.join(b, rel)) for b in bases)

    files = [(os.path.join(skills_dir, s, "SKILL.md"), [os.path.join(skills_dir, s)]) for s in skills]
    for fn in sorted(os.listdir(adir)) if os.path.isdir(adir) else []:
        if fn.endswith(".md"):
            txt = open(os.path.join(adir, fn), encoding="utf-8").read()
            m = re.search(r"\(skill: `([\w-]+)`", txt)
            bases = [odir] + ([os.path.join(skills_dir, m.group(1))] if m else [])
            files.append((os.path.join(adir, fn), bases))
    for fp, bases in files:
        txt = open(fp, encoding="utf-8").read()
        missing = sorted({p for p in PATH_RX.findall(txt) if not any(c in p for c in "<>*{}") and not resolve(p, bases)})
        rel = os.path.relpath(fp, skills_dir)
        (bad if missing else ok)("CS-05", f"{rel}: " + (("unresolved: " + ", ".join(missing[:8])) if missing else "paths resolve"))
    # CS-06
    for sid, (_, _, fb) in router.SPECIALISTS.items():
        for part in re.findall(r"references/[\w./-]+\.md", fb):
            (ok if os.path.isfile(os.path.join(odir, part)) else bad)("CS-06", f"{sid}: fallback {part}")
    # CS-07 / CS-09
    for s in skills:
        for root, dirs, files_ in os.walk(os.path.join(skills_dir, s)):
            if "node_modules" in dirs or "__pycache__" in dirs:
                bad("CS-09", f"{os.path.relpath(root, skills_dir)}: contains node_modules/__pycache__")
                dirs[:] = [d for d in dirs if d not in {"node_modules", "__pycache__"}]
            for f in files_:
                if f.startswith(".") and f not in (".gitignore", ".npmignore"):
                    bad("CS-07", f"{os.path.relpath(os.path.join(root, f), skills_dir)}: dot-file will be stripped by sync")
                if f.endswith(".pyc"):
                    bad("CS-09", f"{os.path.relpath(os.path.join(root, f), skills_dir)}: stray .pyc")
    if not any(r["id"] in ("CS-07", "CS-09") and not r["ok"] for r in res):
        ok("CS-07", "no dot-file fixtures")
        ok("CS-09", "no packaging junk")
    # CS-10
    import hashlib
    def digest(pth):
        return hashlib.sha256(open(pth, "rb").read()).hexdigest() if os.path.isfile(pth) else None
    a = digest(os.path.join(odir, "scripts", "responsive_lint.py"))
    b = digest(os.path.join(skills_dir, "qa-perf-a11y-master", "scripts", "responsive_lint.py"))
    if b is None:
        ok("CS-10", "qa-perf-a11y-master not present; copy check skipped")
    else:
        (ok if a == b else bad)("CS-10", "responsive_lint.py copies " + ("identical" if a == b else "DIFFER (re-copy from one-for-all)"))
    # CS-08
    for text, exp in SELF_TESTS:
        p = router.plan(text)
        problems = []
        if "mode" in exp and p["mode"] != exp["mode"]:
            problems.append(f"mode {p['mode']} != {exp['mode']}")
        for need in exp.get("has", []):
            if need not in p["specialists"]:
                problems.append(f"missing {need}")
        for no in exp.get("lacks", []):
            if no in p["specialists"]:
                problems.append(f"unexpected {no}")
        if exp.get("first_stage_sec"):
            stages = [s["stage"] for s in p["stages"]]
            disc = next((s for s in p["stages"] if s["stage"] == "discover"), None)
            if not disc or [i["id"] for i in disc["items"]] != ["security-master"]:
                problems.append("security-master must run alone first on incident")
        (bad if problems else ok)("CS-08", f"route '{text}': " + ("; ".join(problems) or "ok"))

    # CS-11 manifests valid JSON and the default profile resolves
    try:
        import json as _json
        mans = {n: _json.load(open(os.path.join(odir, "manifests", n), encoding="utf-8"))
                for n in ("skills.json", "profiles.json", "components.json")}
        prof = mans["profiles.json"]
        default = prof.get("default")
        (ok if default in prof.get("profiles", {}) else bad)("CS-11", f"manifests ok, default profile '{default}'")
    except Exception as e:  # noqa: BLE001
        bad("CS-11", f"manifests invalid: {e}")

    # CS-12 hooks.json valid and every referenced hook script exists
    try:
        import json as _json
        hj = _json.load(open(os.path.join(odir, "hooks", "hooks.json"), encoding="utf-8"))
        miss = []
        for entries in hj.get("hooks", {}).values():
            for e in entries:
                for h in e.get("hooks", []):
                    m = re.search(r"hooks/([A-Za-z0-9_]+\.py)", h.get("command", ""))
                    if m and not os.path.isfile(os.path.join(odir, "scripts", "hooks", m.group(1))):
                        miss.append(m.group(1))
        (bad if miss else ok)("CS-12", "hooks: " + (f"missing {miss}" if miss else "all scripts present"))
    except Exception as e:  # noqa: BLE001
        bad("CS-12", f"hooks.json invalid: {e}")

    # CS-13 rules registry valid and every file exists
    try:
        import json as _json
        reg = _json.load(open(os.path.join(odir, "rules", "registry.json"), encoding="utf-8"))
        miss = [m["file"] for m in reg["languages"].values() if not os.path.isfile(os.path.join(odir, m["file"]))]
        (bad if miss else ok)("CS-13", f"rules: {len(reg['languages'])} languages, " + (f"missing {miss}" if miss else "all files present"))
    except Exception as e:  # noqa: BLE001
        bad("CS-13", f"rules registry invalid: {e}")

    # CS-14 routing corpus meets its thresholds
    try:
        import json as _json
        corpus = _json.load(open(os.path.join(odir, "gold", "routing-corpus.json"), encoding="utf-8"))
        rows = corpus["prompts"]
        th = corpus["thresholds"]
        prim = sum(1 for r in rows if r["expect"][0] in set(router.plan(r["prompt"])["specialists"]))
        wrong = sum(1 for r in rows for f in r.get("forbid", []) if f in set(router.plan(r["prompt"])["specialists"]))
        pr = prim / len(rows)
        (ok if pr >= th["primary_recall"] and wrong <= th["wrong_loads"] else bad)(
            "CS-14", f"routing primary_recall {pr:.3f} (>= {th['primary_recall']}), wrong_loads {wrong}")
    except Exception as e:  # noqa: BLE001
        bad("CS-14", f"routing corpus check failed: {e}")

    return res


def main(argv):
    if argv and argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    d = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    orch, as_json, allow = "one-for-all", False, ()
    i = 0
    try:
        while i < len(argv):
            a = argv[i]
            if a == "--skills-dir":
                d = argv[i + 1]; i += 1
            elif a == "--orchestrator":
                orch = argv[i + 1]; i += 1
            elif a == "--allow-missing":
                allow = tuple(x.strip() for x in argv[i + 1].split(",") if x.strip()); i += 1
            elif a == "--json":
                as_json = True
            else:
                raise ValueError(f"unknown option {a}")
            i += 1
    except (IndexError, ValueError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    res = run(d, orch, allow)
    fails = [r for r in res if not r["ok"]]
    if as_json:
        print(json.dumps({"checks": len(res), "failed": len(fails), "results": res}, indent=2))
    else:
        for r in res:
            if not r["ok"]:
                print(f"FAIL {r['id']} {r['msg']}")
        print(f"{len(res) - len(fails)}/{len(res)} checks passed")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
