# Curated mistakes: payments

Seed entries from widely reported industry practice (tag REPORTED). The master brain verifies and extends them per task. Format: references/22-master-brain.md.

- title: Floating point money | why:  | avoid: Integer minor units plus ISO 4217 exponent | check: Unit tests for JPY, KWD and 2-decimal currencies | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Duplicate charges from retries without idempotency keys | why:  | avoid: Idempotency key per intent, unique constraint | check: Replay request twice, one charge | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Fulfilling on the browser redirect instead of the verified webhook | why:  | avoid: Fulfil only on signed server event | check: Close tab before redirect, order still completes once | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Oversell from race on stock | why:  | avoid: Atomic reservation with expiry | check: Concurrent checkout test | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Tax or rounding computed per UI path with different rules | why:  | avoid: One tax service, store results on the order | check: Same basket across channels yields same total | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Refund without credit note or tax adjustment | why:  | avoid: Refund workflow creates linked credit note | check: Partial refund test with tax lines | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Storing or logging card data | why:  | avoid: Hosted fields or redirect, scrub logs | check: Grep logs and DB for PAN patterns | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: No reconciliation between provider reports and orders | why:  | avoid: Daily match job with alerts | check: Seed a mismatch, expect alert | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
