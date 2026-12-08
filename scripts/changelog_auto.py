#!/usr/bin/env python3
"""Generate a keep-a-changelog entry from git commits.

Usage: python3 scripts/changelog_auto.py [--since <tag>] [--to HEAD] [--version <x.y.z>] [--dry-run]

Stdlib only. Respects the OFA text-lint rules (no emojis, no em dash).
"""
import argparse
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path.cwd()

SECTION_MAP = {
    "feat": "Added",
    "feature": "Added",
    "add": "Added",
    "fix": "Fixed",
    "bugfix": "Fixed",
    "refactor": "Changed",
    "perf": "Changed",
    "chore": "Changed",
    "docs": "Changed",
    "style": "Changed",
    "test": "Changed",
    "revert": "Removed",
    "remove": "Removed",
    "drop": "Removed",
    "delete": "Removed",
    "security": "Security",
    "secure": "Security",
    "harden": "Security",
}

SECTIONS = ["Added", "Changed", "Fixed", "Removed", "Security"]


def run_git(args):
    result = subprocess.run(["git"] + args, cwd=ROOT, capture_output=True, text=True, check=False)
    return result.stdout.strip()


def latest_tag():
    out = run_git(["describe", "--tags", "--abbrev=0"])
    return out or None


def collect_commits(since, to):
    rng = f"{since}..{to}" if since else to
    log = run_git(["log", rng, "--pretty=format:%s%n%b%n---OFA---"])
    if not log:
        return []
    commits = []
    for block in log.split("---OFA---"):
        block = block.strip()
        if not block:
            continue
        lines = [l for l in block.splitlines() if l.strip()]
        if not lines:
            continue
        subject = lines[0]
        body = "\n".join(lines[1:])
        if subject.lower().startswith("merge "):
            continue
        if re.match(r"^(chore|release)\(?.*?\)?:\s*(bump|release|v?\d)", subject.lower()):
            continue
        commits.append((subject, body))
    return commits


def classify(subject, body):
    breaking = "BREAKING CHANGE" in body or subject.endswith("!:") or "!:" in subject
    conv = re.match(r"^([a-z]+)(\([^)]+\))?!?:\s*(.+)", subject)
    if conv:
        verb = conv.group(1).lower()
        text = conv.group(3)
    else:
        first = subject.split()[0].lower().rstrip(":")
        verb = first
        text = subject
    section = SECTION_MAP.get(verb, "Changed")
    if breaking:
        text = text + " (breaking)"
    return section, text.strip()


def strip_bad_chars(text):
    text = text.replace(chr(0x2014), " - ").replace(chr(0x2013), " - ")
    text = re.sub(r"[\U0001F300-\U0001FAFF\U00002600-\U000027BF]", "", text)
    return text


def build_entry(commits, version):
    buckets = {s: [] for s in SECTIONS}
    for subject, body in commits:
        section, text = classify(subject, body)
        buckets[section].append(strip_bad_chars(text))

    lines = [f"## [{version}] - {date.today().isoformat()}", ""]
    any_content = False
    for s in SECTIONS:
        items = buckets[s]
        if not items:
            continue
        any_content = True
        lines.append(f"### {s}")
        lines.append("")
        for i in items:
            lines.append(f"- {i}")
        lines.append("")

    if not any_content:
        lines.append("### Changed")
        lines.append("")
        lines.append("- Internal updates only.")
        lines.append("")

    return "\n".join(lines).rstrip() + "\n\n"


def main():
    parser = argparse.ArgumentParser(description="Auto-generate a keep-a-changelog entry from git commits.")
    parser.add_argument("--since", help="git ref to start from (default: latest tag)")
    parser.add_argument("--to", default="HEAD", help="git ref to end at (default: HEAD)")
    parser.add_argument("--version", default="UNRELEASED", help="version string")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    since = args.since or latest_tag()
    if not since and not args.dry_run:
        print("WARN: no previous tag found; using full history", file=sys.stderr)

    commits = collect_commits(since, args.to)
    if not commits:
        print("No commits to include. Nothing to do.")
        return 0

    entry = build_entry(commits, args.version)
    if args.dry_run:
        print(entry, end="")
        return 0

    path = ROOT / "CHANGELOG.md"
    if path.exists():
        prev = path.read_text(encoding="utf-8")
        if prev.startswith("# Changelog"):
            parts = prev.split("\n\n", 1)
            new_text = parts[0] + "\n\n" + entry + (parts[1] if len(parts) > 1 else "")
        else:
            new_text = entry + prev
    else:
        new_text = "# Changelog\n\n" + entry
    path.write_text(new_text, encoding="utf-8")
    print(f"Wrote {len(commits)} commit(s) into CHANGELOG.md under {args.version}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
