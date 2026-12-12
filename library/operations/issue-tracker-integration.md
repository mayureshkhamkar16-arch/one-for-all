---
name: issue-tracker-integration
description: Connects an issue tracker to code and workflows: issue templates, labels, auto-linking commits and PRs, and two-way sync without duplicates.
category: operations
triggers: [issue tracker, link pr to issue, sync issues, jira integration, github issues, issue template, labels taxonomy, ticket automation]
agents: [integrations, ticket-slicer, git-workflow]
---
# Issue Tracker Integration

Issues, branches, pull requests and deploys are linked automatically, labels mean one thing each, and any sync between trackers is idempotent.

## When to use
- Setting up a new project's tracker conventions.
- Work is lost between the tracker and the code host.
- Syncing issues between two tools (for example support desk to engineering tracker).
- Writing a bot that files or updates issues.

## Steps
1. Define a small label taxonomy with prefixes: `type:bug`, `type:feature`, `prio:p0` to `prio:p3`, `area:billing`. One label per prefix per issue.
2. Add issue templates for bug and feature with required fields: summary, steps to reproduce, expected vs actual, environment, acceptance criteria.
3. Use the tracker key in branch names and commit messages (for example `PROJ-123-fix-retry`). Most trackers auto-link on that key; on GitHub, `Fixes #123` in a PR description closes the issue on merge.
4. Create issues from scripts with the official CLI or API, reading tokens from env:

```bash
export GH_TOKEN="<GH_TOKEN>"   # placeholder, load from your secret store
gh issue create --title "Retry storm on invoice webhook" \
  --body-file bug.md --label "type:bug" --label "prio:p1"
```

5. For two-way sync, store a mapping table `(source_system, source_id) -> (target_system, target_id)`. Look up before create so retries never duplicate.
6. Sync only fields with a clear owner: title and description from source, status from the team doing the work. Avoid bidirectional edits of the same field.
7. Use webhooks, verify signatures, and process each event id once. Back off on rate-limit responses.
8. Automate status from code events: PR opened -> In review, merged -> Done, deploy -> Released (if you track it).
9. Review stale issues monthly: no activity in 90 days gets a comment, then closes as not planned if nobody replies.

## Checks (done when)
- A test commit and PR referencing an issue show up linked on the issue.
- Re-running the sync job creates zero new issues.
- Every open issue has exactly one type and one priority label.
- Bot tokens are least-privilege and stored outside the repo.
- Templates enforce the required fields.

## Pitfalls
- Label sprawl (`bug`, `Bug`, `defect`); lock the taxonomy and delete strays.
- Syncing both directions on the same field, causing edit ping-pong.
- Using a personal token for a bot; it breaks when that person leaves. Use an app or service account.
- Copying customer personal data from support into engineering issues; link to the ticket instead.
- Auto-closing on keywords in commits to the wrong branch; restrict to the default branch.
