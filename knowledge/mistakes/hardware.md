# Curated mistakes: hardware

Seed entries from widely reported industry practice (tag REPORTED). The master brain verifies and extends them per task. Format: references/22-master-brain.md.

- title: Missing decoupling or bulk capacitance, brownouts | why:  | avoid: Follow datasheet layout notes | check: Scope power rails under load | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Pinout or footprint taken from forums | why:  | avoid: Datasheet and package drawing only | check: Footprint overlay check | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: No reverse polarity or ESD protection on external ports | why:  | avoid: Add protection parts | check: Abuse test on bench supply | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Unprotected lithium cells | why:  | avoid: Charger IC plus protection circuit | check: Review against cell datasheet | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Floating inputs and undefined boot pins | why:  | avoid: Defined states | check: Boot test across temperature and supply | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: No watchdog or safe state | why:  | avoid: Watchdog, brownout reset | check: Fault injection test | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Unsigned OTA updates | why:  | avoid: Signed images with rollback | check: Tamper test | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Parts end-of-life or out of stock | why:  | avoid: Lifecycle and stock check with alternates | check: BOM review dated | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
