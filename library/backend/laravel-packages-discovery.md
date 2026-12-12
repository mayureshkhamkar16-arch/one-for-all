---
name: laravel-packages-discovery
description: Find, vet and adopt Laravel and Composer packages safely by checking maintenance, compatibility, security and license; use before adding a dependency.
category: backend
triggers: [laravel package, composer package, choose package, packagist, laravel ecosystem, dependency vetting]
agents: [research-streams, security-master, source-verifier]
---
# Laravel package discovery and vetting

A repeatable way to decide whether a Composer package is worth adding, and to add it with pinned versions and minimal risk.

## When to use
- Looking for a package for auth, payments, media, permissions, exports or admin panels.
- Reviewing a pull request that adds a Composer dependency.
- Auditing existing packages before a Laravel major upgrade.

## Steps
1. First ask whether Laravel already covers it: queues, notifications, rate limiting, HTTP client, scheduling, encryption, Sanctum and Socialite are first-party. Prefer first-party over third-party.
2. Search Packagist (`composer search <term>`) and the official Laravel ecosystem pages; collect two or three candidates.
3. Vet each candidate:
   - Supports your PHP and Laravel versions in `composer.json` `require` constraints.
   - Recent releases and responsive issue tracker; check open security issues.
   - Tests and CI present; static analysis level if published.
   - License compatible with your product (MIT, BSD, Apache-2.0 are permissive; GPL and AGPL need legal review).
   - Download trend and dependents, as a signal not a guarantee.
4. Inspect the code you will run: service provider `boot` logic, migrations it publishes, routes it registers, and any network calls or telemetry.
5. Check transitive deps: `composer why <pkg>` and `composer depends` after a trial install on a branch.
6. Install with a caret constraint and commit the lock file: `composer require vendor/pkg:^2.3`. Never edit `vendor/`.
7. Publish only needed config (`php artisan vendor:publish --tag=<tag>`) and review published migrations before running them.
8. Wrap the package behind your own interface or action class if it is likely to be swapped, so the rest of the app does not import it directly.
9. Run `composer audit` in CI and enable automated dependency update PRs (Dependabot or Renovate).
10. Record the decision: why chosen, alternatives rejected, owner, and exit plan.

## Checks (done when)
- Package supports current PHP and Laravel versions and the next planned upgrade.
- License reviewed and recorded.
- `composer.lock` committed; `composer audit` is clean.
- Published migrations and routes were reviewed and tested.
- A short decision note exists in the repo or ticket.

## Pitfalls
- Adding a large package for a feature that is 20 lines with first-party tools.
- Abandoned packages blocking Laravel upgrades; check maintenance before adopting.
- Packages auto-registering routes you did not expect, exposing admin or debug pages.
- Using `dev-master` or `*` constraints, pulling breaking changes silently.
- Copy-pasting package code into the app and losing security updates.
