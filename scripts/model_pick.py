#!/usr/bin/env python3
"""Pick a concrete model id from a task class (XL, L, M, S) and a provider.

Reads overrides from env vars:
  OFA_MODEL_XL, OFA_MODEL_L, OFA_MODEL_M, OFA_MODEL_S
  OFA_PROVIDER (anthropic | openai | google | openrouter | local | auto)

If OFA_PROVIDER is auto (default), it is read from CLAUDE_MODEL / OPENAI_MODEL
/ GEMINI_MODEL or falls back to `anthropic`.

Prints the picked model id on stdout. Exits 0 on success, 2 on an unknown
class or provider.

Usage:
  python3 scripts/model_pick.py --class XL
  python3 scripts/model_pick.py --class M --provider openai
  OFA_MODEL_XL=claude-fable-5-2 python3 scripts/model_pick.py --class XL
"""
from __future__ import annotations

import argparse
import os
import sys

CLASSES = ("XL", "L", "M", "S")

# shortcut: ids checked Dec 2026 (Gemini uses Google's -latest aliases); re-check on each release
DEFAULTS = {
    "anthropic": {
        "XL": "claude-opus-5-5",
        "L": "claude-sonnet-5-5",
        "M": "claude-haiku-5-5",
        "S": "claude-haiku-5-5",
    },
    "openai": {
        "XL": "gpt-6-astra",
        "L": "gpt-6.2-sol",
        "M": "gpt-6-luna",
        "S": "gpt-6.1-terra",
    },
    "google": {
        "XL": "gemini-pro-latest",
        "L": "gemini-flash-latest",
        "M": "gemini-flash-lite-latest",
        "S": "gemini-flash-lite-latest",
    },
    "openrouter": {
        "XL": "anthropic/claude-opus-5-5",
        "L": "anthropic/claude-sonnet-5-5",
        "M": "anthropic/claude-haiku-5-5",
        "S": "anthropic/claude-haiku-5-5",
    },
    "local": {
        "XL": "llama-3.1-70b",
        "L": "llama-3.1-70b",
        "M": "qwen2.5-14b",
        "S": "qwen2.5-7b",
    },
}


def detect_provider() -> str:
    explicit = os.environ.get("OFA_PROVIDER", "auto")
    if explicit != "auto":
        return explicit
    if os.environ.get("CLAUDE_MODEL") or os.environ.get("ANTHROPIC_API_KEY"):
        return "anthropic"
    if os.environ.get("OPENAI_API_KEY"):
        return "openai"
    if os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY"):
        return "google"
    if os.environ.get("OPENROUTER_API_KEY"):
        return "openrouter"
    return "anthropic"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--class", dest="cls", required=True, choices=CLASSES)
    ap.add_argument("--provider", default=None)
    ap.add_argument("--print-table", action="store_true")
    args = ap.parse_args()

    if args.print_table:
        for prov, table in DEFAULTS.items():
            print(f"[{prov}]")
            for k in CLASSES:
                print(f"  {k} -> {table[k]}")
        return 0

    provider = args.provider or detect_provider()
    if provider not in DEFAULTS:
        print(f"unknown provider: {provider}", file=sys.stderr)
        return 2
    override = os.environ.get(f"OFA_MODEL_{args.cls}")
    model = override or DEFAULTS[provider][args.cls]
    print(model)
    return 0


if __name__ == "__main__":
    sys.exit(main())
