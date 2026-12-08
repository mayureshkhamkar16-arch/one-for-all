#!/usr/bin/env python3
"""Slack integration: post a message to a webhook URL.

Usage:
  python3 scripts/integrations/slack.py post "message text"
  python3 scripts/integrations/slack.py ship --title "v2.9.0" --body "release notes"

Webhook URL comes from env: SLACK_WEBHOOK_URL. Honors OFA_OFFLINE. Stdlib only.
"""
import argparse
import json
import os
import sys
import urllib.request
import urllib.error


def offline_guard():
    if os.environ.get("OFA_OFFLINE") == "1":
        print("OFA_OFFLINE=1 is set; Slack post blocked.", file=sys.stderr)
        sys.exit(2)


def post(payload):
    url = os.environ.get("SLACK_WEBHOOK_URL")
    if not url:
        print("SLACK_WEBHOOK_URL env var not set. Create an Incoming Webhook in Slack and export it.", file=sys.stderr)
        sys.exit(2)
    if not url.startswith("https://hooks.slack.com/"):
        print("SLACK_WEBHOOK_URL must be a hooks.slack.com URL.", file=sys.stderr)
        sys.exit(2)
    req = urllib.request.Request(url, data=json.dumps(payload).encode("utf-8"),
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            print(f"slack post: {r.status}")
    except urllib.error.URLError as e:
        print(f"slack post failed: {e}", file=sys.stderr)
        sys.exit(2)


def main():
    offline_guard()
    parser = argparse.ArgumentParser(description="Post to a Slack Incoming Webhook.")
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("post")
    p.add_argument("text")

    p = sub.add_parser("ship")
    p.add_argument("--title", required=True)
    p.add_argument("--body", default="")

    args = parser.parse_args()
    if args.cmd == "post":
        post({"text": args.text})
    elif args.cmd == "ship":
        payload = {
            "blocks": [
                {"type": "header", "text": {"type": "plain_text", "text": args.title}},
                {"type": "section", "text": {"type": "mrkdwn", "text": args.body or " "}},
            ]
        }
        post(payload)


if __name__ == "__main__":
    main()
