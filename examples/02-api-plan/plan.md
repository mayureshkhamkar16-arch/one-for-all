# Plan: dedupe-service REST API

## Goal
Expose a POST `/dedupe` that accepts up to 10M rows (CSV, streamed) and returns the deduplicated set with original line numbers preserved. p95 under 2 seconds for 1M rows on commodity hardware.

## Stack (detected by project-memory)
- Go 1.22 (go.mod)
- chi router
- Postgres for durable idempotency keys
- Redis for in-progress stream buffering

## Stages (from route.py)
| Stage | Specialists | Notes |
|---|---|---|
| intake | brief-diff | user picked "literal" interpretation (preserve line numbers) |
| discover | security-master, docs-master, dsa-coach | threat model, PRD, DSA pick |
| design | backend-data-master | API shape, data model |
| build | backend-data-master, prompt-forge(N/A) | implementation |
| harden | security-master, qa-perf-a11y-master, migration-safety | gates |
| ship | devops-master | CI, deploy, rollback |

## DSA pick (from dsa-coach)
- Structure: Go `map[uint64]struct{}` (hash set) keyed by `xxhash64(row-bytes)`.
- Target: O(n) time, O(n) memory. With bloom filter pre-screen for < 1% false-positive lookups.
- Memory budget: ~160 MB for 10M rows at 16 bytes/entry (map overhead included).
- Test triad: happy (10 rows), empty (0 rows), max-n (10M rows, streamed).

## Rollback
- CI deploys behind a feature flag; rollback via `fly releases rollback`.
- Migration: single-step `CREATE TABLE idempotency_keys` reviewed by migration-safety (verdict: ok, online-safe, no index contention).

## Receipts
`.ofa/receipts/example-02/*.json`.
