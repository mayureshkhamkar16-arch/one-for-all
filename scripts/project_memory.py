#!/usr/bin/env python3
"""Project memory: learn THIS repo over time. Stack detection, hot paths, risky files, wins.

Usage:
  python3 scripts/project_memory.py --init
  python3 scripts/project_memory.py --refresh
  python3 scripts/project_memory.py --read
  python3 scripts/project_memory.py --export <out.tar.gz>

Also absorbs the old pattern-library idea: stores cross-session wins and fails here under /patterns/.
Stdlib only.
"""
import argparse
import json
import re
import subprocess
import sys
from collections import Counter
from datetime import date
from pathlib import Path

ROOT = Path.cwd()
MEM = ROOT / ".ofa" / "project-memory"


def detect_stack():
    detected = []
    if (ROOT / "package.json").exists():
        try:
            pkg = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))
            deps = {**pkg.get("dependencies", {}), **pkg.get("devDependencies", {})}
            for key, label in [
                ("next", "Next.js"), ("react", "React"), ("vue", "Vue"),
                ("svelte", "Svelte"), ("@angular/core", "Angular"),
                ("tailwindcss", "Tailwind"), ("typescript", "TypeScript"),
                ("vite", "Vite"), ("express", "Express"), ("fastify", "Fastify"),
                ("nestjs", "NestJS"), ("prisma", "Prisma"),
            ]:
                if key in deps:
                    detected.append(label)
        except (OSError, ValueError):  # unreadable or invalid package.json: skip node detection
            pass
    if (ROOT / "composer.json").exists():
        detected.append("PHP (composer)")
    if (ROOT / "wp-config.php").exists() or any(ROOT.glob("wp-content")):
        detected.append("WordPress")
    if (ROOT / "go.mod").exists():
        detected.append("Go")
    if (ROOT / "Cargo.toml").exists():
        detected.append("Rust")
    if (ROOT / "requirements.txt").exists() or (ROOT / "pyproject.toml").exists():
        detected.append("Python")
    if (ROOT / "Gemfile").exists():
        detected.append("Ruby")
    if (ROOT / "pom.xml").exists() or (ROOT / "build.gradle").exists():
        detected.append("JVM (Maven/Gradle)")
    if (ROOT / "Dockerfile").exists():
        detected.append("Docker")
    if (ROOT / ".github" / "workflows").is_dir():
        detected.append("GitHub Actions")
    return detected or ["unknown"]


def hot_paths(limit=20):
    try:
        result = subprocess.run(
            ["git", "log", "--pretty=format:", "--name-only", "--since=6.months"],
            cwd=ROOT, capture_output=True, text=True, timeout=30, check=False,
        )
        files = [f for f in result.stdout.splitlines() if f and not f.startswith(".git/")]
        counts = Counter(files).most_common(limit)
        return counts
    except Exception:
        return []


def risky_files_from_receipts():
    rec = ROOT / ".ofa" / "receipts"
    if not rec.is_dir():
        return []
    risky = Counter()
    for sess in rec.iterdir():
        if not sess.is_dir():
            continue
        for r in sess.glob("*.json"):
            try:
                doc = json.loads(r.read_text(encoding="utf-8"))
            except Exception:
                continue
            for f in doc.get("findings", []):
                sev = f.get("severity", "")
                if sev in ("S1", "S2"):
                    file_ref = f.get("file", "")
                    if file_ref:
                        risky[file_ref] += 1
    return risky.most_common(15)


def write(label, lines):
    MEM.mkdir(parents=True, exist_ok=True)
    p = MEM / label
    p.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return p


def cmd_init():
    MEM.mkdir(parents=True, exist_ok=True)
    (MEM / "patterns").mkdir(exist_ok=True)
    cmd_refresh()
    print("project memory initialized at .ofa/project-memory/")
    gi = ROOT / ".gitignore"
    line = ".ofa/project-memory/"
    if gi.exists() and line not in gi.read_text(encoding="utf-8"):
        gi.write_text(gi.read_text(encoding="utf-8").rstrip() + "\n" + line + "\n", encoding="utf-8")
        print(f"added {line} to .gitignore (opt-in by removing the line)")


def cmd_refresh():
    stamp = date.today().isoformat()
    stack = detect_stack()
    write("stack.md", ["# Detected stack", f"_last-refresh: {stamp}_", ""] + [f"- {s}" for s in stack])

    hot = hot_paths()
    write("hot-paths.md", ["# Hot paths (last 6 months, git log)", f"_last-refresh: {stamp}_", ""] +
          [f"- {f}  ({n} touches)" for f, n in hot])

    risky = risky_files_from_receipts()
    write("risky-files.md", ["# Risky files (S1/S2 findings from OFA receipts)", f"_last-refresh: {stamp}_", ""] +
          ([f"- {f}  ({n} findings)" for f, n in risky] or ["- (no S1/S2 receipts yet)"]))

    for name in ("wins.md", "mistake-ledger.md", "conventions.md"):
        if not (MEM / name).exists():
            write(name, [f"# {name.replace('-', ' ').replace('.md', '').title()}",
                         f"_last-refresh: {stamp}_", "",
                         "- (empty, add entries over sessions)"])
    print(f"refreshed project memory ({len(stack)} stack entries, {len(hot)} hot paths, {len(risky)} risky files)")


def cmd_read():
    if not MEM.is_dir():
        print("no project memory. run --init first.")
        return 1
    for p in sorted(MEM.glob("*.md")):
        print(f"--- {p.name} ---")
        print(p.read_text(encoding="utf-8"))
    return 0


def cmd_export(out):
    import tarfile
    if not MEM.is_dir():
        print("no project memory to export.")
        return 1
    out_path = Path(out)
    with tarfile.open(out_path, "w:gz") as tar:
        tar.add(MEM, arcname="project-memory")
    print(f"exported to {out_path}")
    return 0


def main():
    parser = argparse.ArgumentParser(description="Project memory for OFA.")
    g = parser.add_mutually_exclusive_group(required=True)
    g.add_argument("--init", action="store_true")
    g.add_argument("--refresh", action="store_true")
    g.add_argument("--read", action="store_true")
    g.add_argument("--export", metavar="OUT")
    args = parser.parse_args()
    if args.init: cmd_init(); return 0
    if args.refresh: cmd_refresh(); return 0
    if args.read: return cmd_read()
    if args.export: return cmd_export(args.export)


if __name__ == "__main__":
    sys.exit(main())
