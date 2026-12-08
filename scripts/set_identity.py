#!/usr/bin/env python3
"""Set the author and repository URL in plugin.json and marketplace.json.

Default: read from `git config user.name` and `git config --get remote.origin.url`.
Override with `--author` and `--repo`.

Usage:
  python3 scripts/set_identity.py                      # auto-detect from git
  python3 scripts/set_identity.py --author alice --repo https://github.com/alice/one-for-all
  python3 scripts/set_identity.py --dry-run
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
PLUGIN = HERE / ".claude-plugin" / "plugin.json"
MARKET = HERE / ".claude-plugin" / "marketplace.json"


def _git(*cmd: str) -> str:
    try:
        out = subprocess.run(["git", *cmd], capture_output=True, text=True, check=False)
        return out.stdout.strip()
    except FileNotFoundError:
        return ""


def _author_from_remote(remote: str) -> str:
    # git@github.com:alice/repo.git  |  https://github.com/alice/repo.git
    m = re.search(r"[:/](?P<user>[^/]+)/[^/]+?(?:\.git)?$", remote)
    return m.group("user") if m else ""


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--author", default="")
    ap.add_argument("--repo", default="")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    remote = _git("config", "--get", "remote.origin.url")
    author = args.author or _author_from_remote(remote) or _git("config", "user.name")
    repo = args.repo or (f"https://github.com/{author}/one-for-all" if author else "")

    if not author:
        print("[OFA] cannot detect author; pass --author <name>", file=sys.stderr)
        return 1

    for path in (PLUGIN, MARKET):
        if not path.exists():
            print(f"[OFA] skip (missing): {path}")
            continue
        data = json.loads(path.read_text())
        before = json.dumps(data, sort_keys=True)
        # plugin.json uses flat "author", marketplace.json uses {"author": {"name": ...}}
        if "author" in data and isinstance(data["author"], dict):
            data["author"]["name"] = author
        else:
            data["author"] = author
        if "homepage" in data and repo:
            data["homepage"] = repo
        if "repository" in data:
            if isinstance(data["repository"], dict):
                data["repository"]["url"] = repo + ".git"
            else:
                data["repository"] = repo
        after = json.dumps(data, sort_keys=True)
        if before == after:
            print(f"[OFA] no change: {path}")
            continue
        if args.dry_run:
            print(f"[OFA][dry-run] would update: {path}  author={author}")
        else:
            path.write_text(json.dumps(data, indent=2) + "\n")
            print(f"[OFA] updated: {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
