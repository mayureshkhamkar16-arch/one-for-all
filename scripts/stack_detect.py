#!/usr/bin/env python3
"""Detect the project's stacks from marker files.

Scans the working directory (or a given path) and reports which languages
and frameworks are present. Output is JSON on stdout for other scripts to
consume, or a readable table with --pretty.

Usage:
  python3 scripts/stack_detect.py
  python3 scripts/stack_detect.py --pretty
  python3 scripts/stack_detect.py --path apps/web
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

MARKERS = [
    # (stack, marker, extra heuristic)
    ("python", "pyproject.toml", None),
    ("python", "requirements.txt", None),
    ("python", "setup.py", None),
    ("python", "Pipfile", None),
    ("python", "uv.lock", None),
    ("python", "poetry.lock", None),
    ("node", "package.json", None),
    ("typescript", "tsconfig.json", None),
    ("typescript", "package.json", "typescript"),
    ("react", "package.json", "react"),
    ("next", "package.json", "next"),
    ("vue", "package.json", "vue"),
    ("svelte", "package.json", "svelte"),
    ("go", "go.mod", None),
    ("rust", "Cargo.toml", None),
    ("java", "pom.xml", None),
    ("java", "build.gradle", None),
    ("java", "build.gradle.kts", None),
    ("kotlin", "build.gradle.kts", None),
    ("swift", "Package.swift", None),
    ("swift", "Project.xcodeproj", None),
    ("dart", "pubspec.yaml", None),
    ("flutter", "pubspec.yaml", "flutter"),
    ("ruby", "Gemfile", None),
    ("rails", "Gemfile", "rails"),
    ("php", "composer.json", None),
    ("laravel", "composer.json", "laravel"),
    ("csharp", "*.csproj", None),
    ("cpp", "CMakeLists.txt", None),
    ("sql", "alembic.ini", None),
    ("sql", "prisma/schema.prisma", None),
    ("django", "manage.py", None),
    ("fastapi", "pyproject.toml", "fastapi"),
    ("docker", "Dockerfile", None),
    ("terraform", "main.tf", None),
    ("kubernetes", "kustomization.yaml", None),
    ("kubernetes", "*.k8s.yaml", None),
]


def _contains(path: Path, needle: str) -> bool:
    try:
        return needle.lower() in path.read_text(encoding="utf-8", errors="ignore").lower()
    except OSError:
        return False


def detect(root: Path):
    found = []
    for stack, marker, needle in MARKERS:
        if "*" in marker:
            matches = list(root.rglob(marker))
            if not matches:
                continue
            path = matches[0]
        else:
            path = root / marker
            if not path.exists():
                continue
        if needle and not _contains(path, needle):
            continue
        found.append({"stack": stack, "entry": str(path.relative_to(root))})
    # dedupe by stack keeping first occurrence
    seen: set[str] = set()
    out: list[dict] = []
    for entry in found:
        if entry["stack"] in seen:
            continue
        seen.add(entry["stack"])
        out.append(entry)
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--path", type=Path, default=Path.cwd())
    ap.add_argument("--pretty", action="store_true")
    args = ap.parse_args()
    result = detect(args.path.resolve())
    if args.pretty:
        if not result:
            print("no known stacks detected")
            return 0
        for entry in result:
            print(f"  {entry['stack']:14s}  {entry['entry']}")
        return 0
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
