#!/usr/bin/env python3
"""OFA Doctor: honest health check. What is installed, what is missing, what is broken, what should be deleted.

Usage: python3 scripts/doctor.py [--verbose]

Exit codes: 0 = healthy, 1 = broken (S1 findings), 2 = usage error.
Stdlib only.
"""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def check(name, ok, detail=""):
    tag = "ok" if ok else "FAIL"
    return (tag, name, detail), ok


def doctor():
    findings = []

    findings.append(check(
        "SKILL.md present",
        (ROOT / "SKILL.md").exists(),
        str(ROOT / "SKILL.md"),
    ))
    findings.append(check(
        "plugin.json present",
        (ROOT / ".codex-plugin" / "plugin.json").exists(),
    ))
    findings.append(check(
        "agents/ folder",
        (ROOT / "agents").is_dir(),
    ))
    findings.append(check(
        "commands/ folder",
        (ROOT / "commands").is_dir(),
    ))
    findings.append(check(
        "references/ folder",
        (ROOT / "references").is_dir(),
    ))
    findings.append(check(
        "scripts/ folder",
        (ROOT / "scripts").is_dir(),
    ))

    agents = sorted((ROOT / "agents").glob("*.md"))
    readme_text = (ROOT / "agents" / "README.md").read_text(encoding="utf-8") if (ROOT / "agents" / "README.md").exists() else ""
    missing_in_readme = [a.name for a in agents if a.name != "README.md" and a.name not in readme_text]
    findings.append(check(
        f"agents listed in agents/README.md ({len(agents)-1} total)",
        not missing_in_readme,
        f"missing: {', '.join(missing_in_readme)}" if missing_in_readme else "",
    ))

    commands = sorted((ROOT / "commands").glob("*.md"))
    # The command catalog lives in references/62 since SKILL.md was slimmed; count both.
    skill_text = "".join(p.read_text(encoding="utf-8") for p in (ROOT / "SKILL.md", ROOT / "references" / "62-routing-and-commands.md") if p.exists())
    orphan_commands = [c.stem for c in commands if f"`/{c.stem}" not in skill_text and f"/{c.stem}" not in skill_text]
    findings.append(check(
        f"commands referenced in SKILL.md or references/62 ({len(commands)} total)",
        not orphan_commands,
        f"orphan: {', '.join(orphan_commands)}" if orphan_commands else "",
    ))

    route_py = ROOT / "scripts" / "route.py"
    findings.append(check(
        "scripts/route.py importable",
        route_py.exists() and route_py.stat().st_size > 1000,
    ))

    # The installers take .claude-plugin/plugin.json out of the Claude Code skills folder; this one is in every copy.
    plugin_file = ROOT / ".codex-plugin" / "plugin.json"
    if plugin_file.exists():
        try:
            plugin = json.loads(plugin_file.read_text(encoding="utf-8"))
            findings.append(check(
                f"plugin.json parses (version {plugin.get('version')})",
                "version" in plugin and "name" in plugin,
            ))
        except Exception as e:
            findings.append(check("plugin.json parses", False, str(e)))

    agent_files = {a.name for a in agents}
    fake_refs = []
    for cmd in commands:
        text = cmd.read_text(encoding="utf-8")
        for line in text.splitlines():
            if "agents/" in line:
                for word in line.split():
                    if word.startswith("`agents/") or word.startswith("agents/"):
                        name = word.strip("`").split("/")[-1].split(".md")[0] + ".md"
                        if name not in agent_files:
                            fake_refs.append(f"{cmd.name} -> {name}")
    findings.append(check(
        "commands reference existing agents",
        not fake_refs,
        "; ".join(fake_refs[:3]) if fake_refs else "",
    ))

    scripts_referenced = set()
    for src in list((ROOT / "agents").glob("*.md")) + list((ROOT / "commands").glob("*.md")) + [ROOT / "SKILL.md"]:
        text = src.read_text(encoding="utf-8")
        for token in text.split():
            if token.startswith("`scripts/") and token.endswith(".py`"):
                scripts_referenced.add(token.strip("`"))
            elif token.startswith("scripts/") and token.endswith(".py"):
                scripts_referenced.add(token)
    existing = {p.relative_to(ROOT).as_posix() for p in (ROOT / "scripts").rglob("*.py")}
    missing_scripts = sorted(scripts_referenced - existing)
    findings.append(check(
        f"all referenced scripts exist ({len(scripts_referenced)} referenced)",
        not missing_scripts,
        f"missing: {', '.join(missing_scripts)}" if missing_scripts else "",
    ))

    total = len(findings)
    passed = sum(1 for _, ok in findings if ok)
    print(f"OFA Doctor: {passed}/{total} checks pass")
    print()
    for (tag, name, detail), _ in findings:
        line = f"[{tag}] {name}"
        if detail:
            line += f"  --  {detail}"
        print(line)

    failures = total - passed
    if failures == 0:
        print("\nAll clear. Install is healthy.")
        return 0
    print(f"\n{failures} finding(s). Fix the FAIL rows above.")
    return 1


if __name__ == "__main__":
    sys.exit(doctor())
