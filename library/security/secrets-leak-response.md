---
name: secrets-leak-response
description: Responds to a leaked API key, password or token by revoking, rotating, checking for abuse and purging it from history, in the right order.
category: security
triggers: [leaked secret, api key leaked, committed password, rotate credentials, secret in git, exposed token, aws key leaked, remove secret from history]
agents: [security-master, devops-master, runbook-generator]
---
# Leaked secret response

A leaked credential that is dead within minutes, replaced without downtime, checked for abuse, and removed from code and history so it does not recur.

## When to use
- A secret was committed to a repository, public or private.
- A key appeared in logs, a screenshot, a ticket, a chat or a pasted error.
- A secret scanning alert fired from your host or a scanner.
- A laptop, CI runner or third party holding secrets was compromised.

## Steps
1. Assume it is compromised. Do not wait to confirm public exposure; bots scan public pushes within minutes.
2. Revoke or disable the credential at the issuer first. Rewriting git history does not invalidate a key.
3. Issue a replacement with the minimum scope needed, store it in the secret manager, and roll it out to every consumer. For keys used by many services, create the new key, deploy, then revoke the old one, but keep that window short.
4. Investigate use of the old credential from the moment of exposure: provider audit logs (for example cloud audit trails, payment dashboard API logs, database connection logs). Look for unknown IPs, new users or keys, resource creation, data exports.
5. If abuse is found, switch to incident response: contain, preserve logs, assess data accessed, and check notification duties.
6. Find other copies in history and elsewhere:
   ```bash
   gitleaks detect --source . --redact
   trufflehog git file://. --only-verified
   ```
7. Remove from history if the repository is shared, after revocation: use `git filter-repo --replace-text replacements.txt`, force-push with coordination, ask collaborators to re-clone, and request cache purge from the hosting provider if public.
8. Fix the cause: move the value to env or a secret manager, add the file pattern to `.gitignore`, enable push protection and a pre-commit secret scan.
9. Write a short record: what leaked, exposure window, revocation time, abuse found or not, follow-up actions.

## Checks (done when)
- The leaked credential returns an auth error when tested.
- All services run on the new credential with no errors.
- Audit logs for the exposure window were reviewed and the result recorded.
- No copy of the secret remains in the current tree, and history was cleaned if shared.
- Pre-commit or push-time secret scanning is active on the repository.

## Pitfalls
- Deleting the line in a new commit and calling it fixed; it remains in history and forks.
- Rewriting history before revoking, which delays the step that actually stops abuse.
- Rotating only the one place you found it, while the same key is reused in other services.
- Pasting the secret into the incident ticket or chat while investigating.
- Forgetting derived secrets: session signing keys or tokens issued with the leaked key may need invalidation too.
