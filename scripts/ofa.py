#!/usr/bin/env python3
"""one-for-all suite CLI: plan, apply, doctor, repair, uninstall, audit (stdlib only).

  ofa.py plan [PROFILE] [--skills-dir DIR]
  ofa.py apply [PROFILE] [--skills-dir DIR] [--project DIR] [--dry-run]
  ofa.py doctor [--skills-dir DIR]
  ofa.py repair [--skills-dir DIR]
  ofa.py uninstall [--project DIR] [--yes]
  ofa.py audit [--skills-dir DIR]
  ofa.py selftest

PROFILE is minimal|core|full (default: the manifest default, core).
--skills-dir is where the field .skill packages are installed (default: the hub's parent folder).
Everything reads manifests/*.json. apply never touches your home folder unless you pass --project.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

HUB = Path(__file__).resolve().parent.parent
MAN = HUB / "manifests"


def load(name):
    return json.loads((MAN / name).read_text(encoding="utf-8"))


def arg(argv, flag, default=None):
    return argv[argv.index(flag) + 1] if flag in argv and argv.index(flag) + 1 < len(argv) else default


def skills_dir(argv):
    return Path(arg(argv, "--skills-dir", str(HUB.parent))).expanduser()


def desc_tokens(skill_md):
    """Startup cost of a SKILL.md: the YAML description length in tokens (chars/4)."""
    try:
        t = skill_md.read_text(encoding="utf-8")
    except OSError:
        return 0
    m = re.search(r"^description:\s*(.*?)(?:\n[a-z_-]+:\s|\n---)", t, re.S | re.M)
    d = (m.group(1) if m else "").strip().strip('"')
    return len(d) // 4


def skill_root(sid, sdir):
    """Resolve an installed skill folder: hub stays in place, fields sit under skills-dir."""
    if sid == "one-for-all":
        return HUB
    p = sdir / sid
    return p if (p / "SKILL.md").exists() else None


def count_files(root):
    return sum(1 for p in root.rglob("*") if p.is_file() and "__pycache__" not in p.parts)


# ---- plan ---------------------------------------------------------------

def resolve_profile(name):
    prof = load("profiles.json")
    name = name or prof["default"]
    if name not in prof["profiles"]:
        sys.exit(f"error: unknown profile {name!r}; choose from {', '.join(prof['profiles'])}")
    return name, prof["profiles"][name]


def cmd_plan(argv):
    name, p = resolve_profile(argv[0] if argv and not argv[0].startswith("-") else None)
    sdir = skills_dir(argv)
    print(f"profile: {name}  ({p['role']})")
    present, missing, tok, files = [], [], 0, 0
    for sid in ["one-for-all"] + p["skills"]:
        root = skill_root(sid, sdir)
        if root:
            present.append(sid)
            tok += desc_tokens(root / "SKILL.md")
            files += count_files(root)
        else:
            missing.append(sid)
    print(f"  skills present ({len(present)}): {', '.join(present)}")
    if missing:
        print(f"  skills MISSING ({len(missing)}): {', '.join(missing)}  -> install these .skill packages")
    print(f"  components: {', '.join(p['components'])}")
    print(f"  hooks: {', '.join(p.get('hooks', []))}")
    print(f"  startup description cost: ~{tok} tokens   files on disk: {files}")
    return 0


# ---- doctor / audit -----------------------------------------------------

def check(label, ok, detail=""):
    print(f"  [{'OK' if ok else 'FAIL'}] {label}" + (f": {detail}" if detail else ""))
    return 0 if ok else 1


def cmd_doctor(argv):
    sdir = skills_dir(argv)
    sk = load("skills.json")
    comp = load("components.json")["components"]
    bad = 0
    print("doctor:")
    # 1. skills resolve. The hub must be present; field skills are separate packages, so a
    #    missing field is reported but not a failure (install it when you need that field).
    bad += check("skill one-for-all (hub)", skill_root("one-for-all", sdir) is not None)
    for s in sk["skills"]:
        present = skill_root(s["id"], sdir) is not None
        print(f"  [{'OK' if present else '--'}] field {s['id']}" + ("" if present else ": not installed (optional, install the .skill when needed)"))
    # 2. bundled refs/agents exist in hub
    for b in sk["bundled"]:
        bad += check(f"bundled {b['id']} ref", (HUB / b["ref"]).exists(), b["ref"])
        bad += check(f"bundled {b['id']} agent", (HUB / b["agent"]).exists(), b["agent"])
    # 3. components present (optional ones, e.g. on-demand harness exports, are reported not failed)
    for cid, c in comp.items():
        src = HUB / c["source"]
        if c.get("optional") and not src.exists():
            print(f"  [--] component {cid}: not generated (optional; run {c.get('generate', 'ofa.py repair')})")
            continue
        bad += check(f"component {cid}", src.exists(), c["source"])
    # 4. hooks valid
    hj = HUB / "hooks" / "hooks.json"
    if hj.exists():
        data = json.loads(hj.read_text(encoding="utf-8"))
        for ev, entries in data.get("hooks", {}).items():
            for e in entries:
                for h in e.get("hooks", []):
                    cmd = h.get("command", "")
                    m = re.search(r"hooks/([A-Za-z0-9_]+\.py)", cmd)
                    if m:
                        bad += check(f"hook script {m.group(1)}", (HUB / "scripts" / "hooks" / m.group(1)).exists())
    else:
        bad += check("hooks/hooks.json", False)
    # 5. dist current
    rc = subprocess.run([sys.executable, str(HUB / "scripts" / "export_agents.py"), "--check"],
                        capture_output=True, text=True).returncode
    bad += check("dist exports current (export_agents --check)", rc == 0, "run: ofa.py repair" if rc else "")
    # 6. routing corpus
    bad += check("routing corpus", (HUB / "gold" / "routing-corpus.json").exists())
    # 7. rules registry
    bad += check("rules registry", (HUB / "rules" / "registry.json").exists())
    print(f"doctor: {'all green' if not bad else str(bad) + ' problem(s)'}")
    return 1 if bad else 0


def cmd_audit(argv):
    sdir = skills_dir(argv)
    sk = load("skills.json")
    prof = load("profiles.json")["profiles"]
    bad = 0
    print("audit (catalog sync):")
    field_ids = {s["id"] for s in sk["skills"]}
    bundled_ids = {b["id"] for b in sk["bundled"]}
    # every agent file maps to a known skill or bundled id
    for a in sorted((HUB / "agents").glob("*.md")):
        if a.name in ("README.md", "orchestrator.md"):
            continue
        aid = a.stem
        bad += check(f"agent {aid} has a catalog entry", aid in field_ids or aid in bundled_ids)
    # every field skill in >=1 profile
    for fid in sorted(field_ids):
        bad += check(f"skill {fid} in a profile", any(fid in p["skills"] for p in prof.values()))
    # routing corpus covers every field skill
    corpus = HUB / "gold" / "routing-corpus.json"
    if corpus.exists():
        c = json.loads(corpus.read_text(encoding="utf-8"))
        covered = {sid for row in c["prompts"] for sid in row.get("expect", [])}
        for fid in sorted(field_ids | bundled_ids):
            bad += check(f"routing corpus covers {fid}", fid in covered)
    print(f"audit: {'in sync' if not bad else str(bad) + ' drift(s)'}")
    return 1 if bad else 0


# ---- repair / apply / uninstall ----------------------------------------

def cmd_repair(argv):
    print("repair: regenerating harness exports from agents/*.md")
    rc = subprocess.run([sys.executable, str(HUB / "scripts" / "export_agents.py")]).returncode
    print("repair: done" if rc == 0 else "repair: export failed")
    return rc


def cmd_apply(argv):
    name, p = resolve_profile(argv[0] if argv and not argv[0].startswith("-") else None)
    dry = "--dry-run" in argv
    project = arg(argv, "--project")
    print(f"apply: profile {name}{' (dry-run)' if dry else ''}")
    # 1. make sure exports are current
    if not dry:
        subprocess.run([sys.executable, str(HUB / "scripts" / "export_agents.py")], check=False)
    # 2. agents + hooks + rules via install.py when a project/home target is given
    inst = HUB / "scripts" / "install.py"
    call = [sys.executable, str(inst), "--all"] + (["--project", project] if project else []) + (["--dry-run"] if dry else [])
    if "--claude" not in argv and not project:
        print("  (no --project given: preparing hub only; pass --project DIR to copy agents/hooks/rules into a repo)")
    else:
        subprocess.run(call, check=False)
    # 3. receipt
    receipt = {"profile": name, "skills": p["skills"], "components": p["components"], "hooks": p.get("hooks", [])}
    if not dry:
        (MAN / ".installed.json").write_text(json.dumps(receipt, indent=2), encoding="utf-8")
        print("  wrote manifests/.installed.json")
    print("apply: done")
    return 0


def cmd_uninstall(argv):
    receipt = MAN / ".installed.json"
    yes = "--yes" in argv
    if not receipt.exists():
        print("uninstall: no install receipt found (manifests/.installed.json); nothing recorded to remove")
        return 0
    data = json.loads(receipt.read_text(encoding="utf-8"))
    print(f"uninstall: recorded profile {data.get('profile')}; components {', '.join(data.get('components', []))}")
    print("  this removes only the install receipt; delete copied agents/hooks from your ~/.claude or repo yourself")
    if yes:
        receipt.unlink()
        print("  removed manifests/.installed.json")
    else:
        print("  pass --yes to clear the receipt")
    return 0


def cmd_selftest(argv):
    print("selftest: doctor + audit on the hub")
    d = cmd_doctor([])
    a = cmd_audit([])
    ok = d == 0 and a == 0
    print("selftest:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


CMDS = {"plan": cmd_plan, "apply": cmd_apply, "doctor": cmd_doctor, "repair": cmd_repair,
        "uninstall": cmd_uninstall, "audit": cmd_audit, "selftest": cmd_selftest}


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    cmd = argv[0]
    if cmd not in CMDS:
        sys.exit(f"error: unknown command {cmd!r}; one of {', '.join(CMDS)}")
    return CMDS[cmd](argv[1:])


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
