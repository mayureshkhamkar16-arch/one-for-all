---
name: reproducible-dev-environments
description: Makes developer environments reproducible with pinned toolchains, dev containers or Nix and one bootstrap command; use when setup drift slows the team.
category: devops
triggers: [dev environment, devcontainer, nix, mise, asdf, toolchain pinning, onboarding setup, works on my machine, codespaces]
agents: [devops-master, build-error-resolver]
---
# Reproducible Developer Environments

Any developer or CI runner gets the same tool versions from one command, and a new hire runs the app on day one.

## When to use
- Onboarding takes more than an hour of manual installs.
- Bugs differ between laptops and CI due to tool versions.
- Several projects need different runtime versions on one machine.

## Steps
1. Inventory every tool the project needs (runtime, package manager, database client, linters, cloud CLIs) and the exact versions CI uses.
2. Pick one level of isolation:
   - Version manager (mise or asdf): pins runtimes per directory; light and fast.
   - Dev container (`.devcontainer/devcontainer.json`): full Linux image; works in VS Code, JetBrains and cloud workspaces.
   - Nix flakes with a dev shell: bit-for-bit reproducible, steeper learning curve.
3. Version manager example, `mise.toml` at the repo root:
```toml
[tools]
node = "22.11.0"
python = "3.12.7"
terraform = "1.9.8"
```
   Developers run `mise install`; CI uses the same file.
4. Dev container example: base image, features and post-create command in `devcontainer.json`; pin the image digest and keep the post-create command idempotent (for example `npm ci`).
5. Pin package manager versions too (for Node, the `packageManager` field in `package.json` with Corepack) and commit every lockfile.
6. Provide one bootstrap entry point (`make setup`, `just setup` or `./scripts/bootstrap`) that installs tools, copies `.env.example` to `.env` if missing, starts dependencies and seeds data.
7. Add a `doctor` script that prints tool versions and checks ports, Docker and required env vars, failing with a clear message.
8. Run CI from the same definitions (same container image or same `mise.toml`) so CI and laptops cannot drift.
9. Document supported host OSes; on Windows prefer WSL2 or a dev container.
10. Re-test onboarding each quarter on a clean machine or fresh cloud workspace.

## Checks (done when)
- A fresh machine goes from clone to running tests with the documented single command.
- Tool versions printed by the doctor script match CI logs.
- Lockfiles and version files are committed and CI fails if they are out of date.
- No setup step in the README requires copying secrets by hand from chat.

## Pitfalls
- Pinning only the runtime but not the package manager; lockfile formats drift between versions.
- Dev container images rebuilt from unpinned `latest` bases break silently; pin digests.
- Bootstrap scripts that are not idempotent fail on the second run; check before creating.
- Bind-mounted source on macOS or Windows can be slow in containers; use named volumes for dependency folders.
- Mixing global installs with managed versions; remove global copies or make the manager win on PATH.
