#!/usr/bin/env python3
"""Linear integration: list issues, create issues, add comments via GraphQL.

Usage:
  python3 scripts/integrations/linear.py list [--team <key>]
  python3 scripts/integrations/linear.py create --team <key> --title "..." --body "..."
  python3 scripts/integrations/linear.py comment --id <issue-id> --body "..."

API key from env: LINEAR_API_KEY. Honors OFA_OFFLINE. Stdlib only.
"""
import argparse
import json
import os
import sys
import urllib.request
import urllib.error

ENDPOINT = "https://api.linear.app/graphql"


def offline_guard():
    if os.environ.get("OFA_OFFLINE") == "1":
        print("OFA_OFFLINE=1 is set; Linear operations blocked.", file=sys.stderr)
        sys.exit(2)


def api_key():
    k = os.environ.get("LINEAR_API_KEY")
    if not k:
        print("LINEAR_API_KEY env var not set. Create a Personal API key in Linear settings and export it.", file=sys.stderr)
        sys.exit(2)
    return k


def gql(query, variables=None):
    payload = {"query": query}
    if variables:
        payload["variables"] = variables
    req = urllib.request.Request(ENDPOINT, data=json.dumps(payload).encode("utf-8"),
                                 headers={"Content-Type": "application/json",
                                          "Authorization": api_key()})
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return json.loads(r.read().decode("utf-8"))
    except urllib.error.URLError as e:
        print(f"linear api failed: {e}", file=sys.stderr)
        sys.exit(2)


def cmd_list(team):
    q = """query($filter: IssueFilter) { issues(filter: $filter, first: 30) {
      nodes { identifier title state { name } team { key } assignee { name } } } }"""
    f = {"team": {"key": {"eq": team}}} if team else None
    res = gql(q, {"filter": f})
    for n in res.get("data", {}).get("issues", {}).get("nodes", []):
        print(f"{n['identifier']}  [{n['state']['name']}]  {n['title']}  ({n.get('assignee', {}).get('name', '-') if n.get('assignee') else '-'})")


def cmd_create(team, title, body):
    q_team = """query($key: String!) { teams(filter: {key: {eq: $key}}) { nodes { id } } }"""
    res = gql(q_team, {"key": team})
    teams = res.get("data", {}).get("teams", {}).get("nodes", [])
    if not teams:
        print(f"team {team} not found", file=sys.stderr); sys.exit(2)
    team_id = teams[0]["id"]
    q = """mutation($t: IssueCreateInput!) { issueCreate(input: $t) {
      success issue { identifier url } } }"""
    res = gql(q, {"t": {"teamId": team_id, "title": title, "description": body or ""}})
    out = res.get("data", {}).get("issueCreate", {})
    if out.get("success"):
        print(f"created {out['issue']['identifier']}  {out['issue']['url']}")
    else:
        print(json.dumps(res, indent=2), file=sys.stderr); sys.exit(2)


def cmd_comment(issue_id, body):
    q = """mutation($id: String!, $body: String!) { commentCreate(input: {issueId: $id, body: $body}) {
      success comment { id } } }"""
    res = gql(q, {"id": issue_id, "body": body})
    if res.get("data", {}).get("commentCreate", {}).get("success"):
        print("commented")
    else:
        print(json.dumps(res, indent=2), file=sys.stderr); sys.exit(2)


def main():
    offline_guard()
    parser = argparse.ArgumentParser(description="Linear integration.")
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("list"); p.add_argument("--team")
    p = sub.add_parser("create"); p.add_argument("--team", required=True); p.add_argument("--title", required=True); p.add_argument("--body", default="")
    p = sub.add_parser("comment"); p.add_argument("--id", required=True); p.add_argument("--body", required=True)
    args = parser.parse_args()
    if args.cmd == "list": cmd_list(args.team)
    elif args.cmd == "create": cmd_create(args.team, args.title, args.body)
    elif args.cmd == "comment": cmd_comment(args.id, args.body)


if __name__ == "__main__":
    main()
