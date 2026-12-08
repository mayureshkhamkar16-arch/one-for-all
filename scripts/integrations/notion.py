#!/usr/bin/env python3
"""Notion integration: create a page, append blocks.

Usage:
  python3 scripts/integrations/notion.py create --parent <page-id-or-db-id> --title "..." [--body "..."]
  python3 scripts/integrations/notion.py append --page <page-id> --body "..."

Integration token from env: NOTION_API_KEY. Honors OFA_OFFLINE. Stdlib only.
"""
import argparse
import json
import os
import sys
import urllib.request
import urllib.error

BASE = "https://api.notion.com/v1"


def offline_guard():
    if os.environ.get("OFA_OFFLINE") == "1":
        print("OFA_OFFLINE=1 is set; Notion operations blocked.", file=sys.stderr)
        sys.exit(2)


def headers():
    k = os.environ.get("NOTION_API_KEY")
    if not k:
        print("NOTION_API_KEY env var not set. Create an internal integration at notion.so and share the page/DB with it.", file=sys.stderr)
        sys.exit(2)
    return {"Content-Type": "application/json", "Notion-Version": "2022-06-28", "Authorization": f"Bearer {k}"}


def request(method, path, data=None):
    url = BASE + path
    body = json.dumps(data).encode("utf-8") if data is not None else None
    req = urllib.request.Request(url, data=body, headers=headers(), method=method)
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        print(e.read().decode("utf-8"), file=sys.stderr); sys.exit(2)
    except urllib.error.URLError as e:
        print(f"notion failed: {e}", file=sys.stderr); sys.exit(2)


def text_block(text):
    return {"object": "block", "type": "paragraph",
            "paragraph": {"rich_text": [{"type": "text", "text": {"content": text[:1900]}}]}}


def cmd_create(parent, title, body):
    parent_obj = {"page_id": parent} if len(parent) <= 36 else {"database_id": parent}
    props = {"title": [{"type": "text", "text": {"content": title}}]}
    data = {"parent": parent_obj, "properties": {"Name" if "database_id" in parent_obj else "title": props}}
    if body:
        data["children"] = [text_block(body)]
    res = request("POST", "/pages", data)
    print(f"created {res.get('id')}")
    print(res.get("url", ""))


def cmd_append(page, body):
    data = {"children": [text_block(body)]}
    res = request("PATCH", f"/blocks/{page}/children", data)
    print("appended")


def main():
    offline_guard()
    parser = argparse.ArgumentParser(description="Notion integration.")
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("create"); p.add_argument("--parent", required=True); p.add_argument("--title", required=True); p.add_argument("--body", default="")
    p = sub.add_parser("append"); p.add_argument("--page", required=True); p.add_argument("--body", required=True)
    args = parser.parse_args()
    if args.cmd == "create": cmd_create(args.parent, args.title, args.body)
    elif args.cmd == "append": cmd_append(args.page, args.body)


if __name__ == "__main__":
    main()
