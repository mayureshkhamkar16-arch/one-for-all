---
name: open-source-launch
description: Prepares and launches an open source project with license, docs, release, community files and announcement; use when publishing a repo publicly.
category: growth
triggers: [open source launch, publish repo, oss launch, open source project, readme, license, github launch, launch on hacker news, release v1]
agents: [launch-jury, docs-master, security-master]
---
# Launch an open source project

Takes a project from private code to a public, well-documented, safely licensed repository and announces it to the communities that will care.

## When to use
- Releasing a library, tool or app as open source for the first time.
- Open-sourcing an internal project from a company.
- A public repo exists but gets no adoption or contributions.
- Preparing a major version announcement.

## Steps
1. Clear the rights: confirm you own the code or have permission, check every dependency license for compatibility, and for company code get written approval. Escalate license or IP questions to a lawyer.
2. Choose a license that fits your goal (permissive such as MIT or Apache-2.0, or copyleft such as GPL-3.0 or MPL-2.0) and add it as `LICENSE`. Apache-2.0 includes an explicit patent grant.
3. Remove secrets and private data from the full history, not only the latest commit. Scan with a secret scanner, rotate anything ever committed, and consider publishing from a fresh history if needed.
4. Write a README that answers in order: what it is (one sentence), why use it, a screenshot or short demo, install, a minimal working example, docs link, license, how to contribute.
5. Add community files: `CONTRIBUTING.md` (setup, tests, style, pull request process), `CODE_OF_CONDUCT.md`, `SECURITY.md` (private vulnerability reporting address), issue and pull request templates, and `CHANGELOG.md`.
6. Make the first-run path work on a clean machine: follow the README exactly in a fresh container. Every command must succeed.
7. Set up CI to run tests on pull requests, and label 5 to 10 issues `good first issue` with clear scope.
8. Publish a tagged release using semantic versioning (for example `v1.0.0`) and publish the package to its language registry, with release notes.
9. Prepare the announcement: a launch post explaining the problem, the approach, trade-offs and what is next; short versions for relevant communities, newsletters and social channels. Follow each community's self-promotion rules.
10. Launch on a weekday when the team can respond. Answer every issue and comment within 24 hours during the first week.
11. Track stars, downloads, issues opened, first-time contributors, and time to first response over 30 days.

## Checks (done when)
- A license file exists and dependency licenses are compatible.
- A secret scan over full history is clean and exposed keys are rotated.
- A new user can install and run the example from the README on a clean machine.
- Security reporting instructions are published.
- A tagged release and package exist with release notes.

## Pitfalls
- Leaking API keys or customer data from old commits; scan the whole history.
- No license means others cannot legally use the code; always include one.
- A README that starts with architecture instead of what it does and how to try it.
- Launching then going silent; slow first responses kill early contributor interest.
- Posting the same promotional message to many communities at once looks like spam.
