#!/usr/bin/env python3
"""Export the current OFA session for sharing: zip .ofa/ with sanitization.

Usage: python3 scripts/session_export.py [--out session.tar.gz] [--include-receipts]

Sanitizes before packing: removes files whose names match secret patterns, redacts obvious API-key strings.
Stdlib only.
"""
import argparse
import re
import sys
import tarfile
from io import BytesIO
from pathlib import Path

ROOT = Path.cwd()
SRC = ROOT / ".ofa"

SECRET_FILE_PATTERNS = [
    re.compile(r"^\.env"),
    re.compile(r"credentials", re.I),
    re.compile(r"\.pem$"),
    re.compile(r"\.key$"),
    re.compile(r"secrets", re.I),
]

SECRET_VALUE_PATTERNS = [
    (re.compile(r"(sk-[A-Za-z0-9]{20,})"), "sk-REDACTED"),
    (re.compile(r"(xoxb-[A-Za-z0-9-]{20,})"), "xoxb-REDACTED"),
    (re.compile(r"(gh[pousr]_[A-Za-z0-9]{36,})"), "gh_token_REDACTED"),
    (re.compile(r"(AIza[0-9A-Za-z-_]{35})"), "AIza-REDACTED"),
    (re.compile(r"(eyJ[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{20,})"), "jwt.REDACTED"),
]


def is_secret_file(path: Path):
    name = path.name
    for pat in SECRET_FILE_PATTERNS:
        if pat.search(name):
            return True
    return False


def sanitize_bytes(data: bytes) -> bytes:
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        return data
    for pat, repl in SECRET_VALUE_PATTERNS:
        text = pat.sub(repl, text)
    return text.encode("utf-8")


def pack(out_path: Path, include_receipts: bool):
    if not SRC.exists():
        print(f"ERROR: {SRC} not found; no session to export.", file=sys.stderr)
        return 2
    kept = 0
    skipped_secrets = 0
    with tarfile.open(out_path, "w:gz") as tar:
        for p in sorted(SRC.rglob("*")):
            if p.is_dir():
                continue
            rel = p.relative_to(ROOT)
            if is_secret_file(p):
                skipped_secrets += 1
                continue
            if not include_receipts and "receipts" in rel.parts:
                continue
            data = p.read_bytes()
            data = sanitize_bytes(data)
            info = tarfile.TarInfo(name=str(rel))
            info.size = len(data)
            tar.addfile(info, BytesIO(data))
            kept += 1
    print(f"wrote {kept} file(s) to {out_path}; skipped {skipped_secrets} secret-pattern file(s)")
    print("values matching common key formats have been redacted in-pack")
    return 0


def main():
    parser = argparse.ArgumentParser(description="Export the current OFA session (.ofa/) as a sanitized tarball.")
    parser.add_argument("--out", default="session.tar.gz")
    parser.add_argument("--include-receipts", action="store_true")
    args = parser.parse_args()
    return pack(Path(args.out), args.include_receipts)


if __name__ == "__main__":
    sys.exit(main())
