---
name: workspace-docs-ops
description: Creates, organizes, shares and maintains documents, sheets and slides in a cloud workspace with clean naming, permissions and version history.
category: operations
triggers: [shared drive, organize docs, share document, doc permissions, folder structure, google docs, workspace files, cleanup drive, document template]
agents: [docs-master, integrations, project-memory]
---
# Workspace Docs Operations

Team documents live in a predictable folder tree with consistent names, least-privilege sharing and owners who are still at the company.

## When to use
- A shared drive has become hard to search or full of duplicates.
- Creating a set of documents from templates for a project.
- Auditing who can see sensitive files.
- Handing over ownership when someone leaves.

## Steps
1. Agree a folder tree with at most 3 levels, for example `Team / Area / Project`. Put shared work in team-owned shared drives, not personal folders, so files survive staff changes.
2. Name files `YYYY-MM-DD Project Topic vN` for dated items and `Project Topic` for living docs. Dates in ISO format sort correctly everywhere.
3. Create new docs by copying a template, then fill a header block: owner, status (draft, in review, final), last reviewed date, link to source of truth.
4. Share with groups, not individuals, and at the lowest role that works: viewer, commenter, then editor. Avoid "anyone with the link" for internal or sensitive files.
5. Audit permissions quarterly: list files shared outside the domain, link-shared files, and files owned by inactive accounts. Fix or justify each.
6. Before changing a file you did not create via an API or connector, check whether the tool reports you can edit, move or trash it; skip and report files it cannot change.
7. Use version history instead of copies named `final2`. Name important versions (for example "Sent to client").
8. Archive rather than delete: move finished projects to an `Archive` folder with viewer access. Remember trash is recoverable for a limited period, so removing access means unsharing, not just trashing.
9. Keep one index doc per project that links to every key file.

## Checks (done when)
- No file in scope is owned by a deactivated or departed account.
- Sensitive files have no link sharing and no unexpected external viewers.
- Every active doc has an owner and status in its header.
- File names follow the convention and duplicates are merged or archived.
- A project index doc links to all current key files.

## Pitfalls
- Building deep folder trees nobody navigates; search plus a short tree beats 7 levels.
- Granting editor to everyone "to be safe"; it invites accidental overwrites.
- Copying documents to make versions, which forks the truth. Use named versions.
- Trashing a file to revoke access; people may still open it until it is permanently deleted. Unshare first.
- Ignoring data residency or retention rules for regulated content; check with your compliance owner.
