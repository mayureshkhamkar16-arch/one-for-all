# Security Policy

## Reporting a vulnerability
Do not open a public issue for a security problem. Report it privately to the maintainers (use the repository's private security advisory, or the contact in the repo profile). Include steps to reproduce and the impact. Expect an acknowledgement within a few days.

## Scope
This suite ships instructions, scripts and hooks that run on a developer's machine. Report:
- a hook or script that can be made to leak secrets, run attacker-controlled code, or destroy data,
- a prompt-defense bypass in an agent spec,
- a supply-chain issue in the npm package or GitHub Action.

## Good to know
- Hooks fail open by design (they never wedge a session); a bypass that defeats a block is in scope.
- `scripts/hooks/secrets_block.py` is best-effort, not a guarantee. It reduces mistakes; it is not a secret scanner of record.
