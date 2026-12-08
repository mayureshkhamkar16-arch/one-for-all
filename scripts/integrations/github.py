#!/usr/bin/env python3
"""GitHub integration for OFA. Uses the pre-installed `gh` CLI (auth is theirs, not ours).

Usage:
  python3 scripts/integrations/github.py pr list [--state open|closed|all]
  python3 scripts/integrations/github.py pr view <number>
  python3 scripts/integrations/github.py issue list
  python3 scripts/integrations/github.py issue open <title> --body <body>
  python3 scripts/integrations/github.py comment <pr-number> <text>
  python3 scripts/integrations/github.py ci status [--ref <sha-or-branch>]

Honors OFA_OFFLINE: refuses when set. Stdlib only.
"""
import argparse
import json
import os
import subprocess
import sys


def offline_guard():
    if os.environ.get("OFA_OFFLINE") == "1":
        print("OFA_OFFLINE=1 is set; GitHub operations blocked. Unset to run.", file=sys.stderr)
        sys.exit(2)


def run_gh(args):
    try:
        r = subprocess.run(["gh"] + args, capture_output=True, text=True, timeout=60, check=False)
    except FileNotFoundError:
        print("`gh` CLI not found. Install from https://cli.github.com/ and run `gh auth login` once.", file=sys.stderr)
        sys.exit(2)
    if r.returncode != 0:
        print(r.stderr.strip() or "gh failed", file=sys.stderr)
        sys.exit(r.returncode)
    return r.stdout


def cmd_pr_list(state):
    print(run_gh(["pr", "list", "--state", state, "--limit", "30"]))


def cmd_pr_view(number):
    print(run_gh(["pr", "view", str(number)]))


def cmd_issue_list():
    print(run_gh(["issue", "list", "--limit", "30"]))


def cmd_issue_open(title, body):
    print(run_gh(["issue", "create", "--title", title, "--body", body or ""]))


def cmd_comment(pr, text):
    print(run_gh(["pr", "comment", str(pr), "--body", text]))


def cmd_ci_status(ref):
    args = ["run", "list", "--limit", "10"]
    if ref:
        args += ["--branch", ref]
    print(run_gh(args))


def main():
    offline_guard()
    parser = argparse.ArgumentParser(description="OFA GitHub integration.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("pr")
    s.add_argument("action", choices=["list", "view"])
    s.add_argument("number", nargs="?")
    s.add_argument("--state", default="open", choices=["open", "closed", "merged", "all"])

    s = sub.add_parser("issue")
    s.add_argument("action", choices=["list", "open"])
    s.add_argument("title", nargs="?")
    s.add_argument("--body", default="")

    s = sub.add_parser("comment")
    s.add_argument("pr")
    s.add_argument("text")

    s = sub.add_parser("ci")
    s.add_argument("action", choices=["status"])
    s.add_argument("--ref")

    args = parser.parse_args()
    if args.cmd == "pr":
        if args.action == "list": cmd_pr_list(args.state)
        else: cmd_pr_view(args.number or "")
    elif args.cmd == "issue":
        if args.action == "list": cmd_issue_list()
        else: cmd_issue_open(args.title or "", args.body)
    elif args.cmd == "comment":
        cmd_comment(args.pr, args.text)
    elif args.cmd == "ci":
        cmd_ci_status(args.ref)


if __name__ == "__main__":
    main()
