# 24: Review pipeline: machine gates, expert jury, customer panel, fix loop

Contract: nothing is delivered on the builder's own word. After BUILD the work passes three independent reviews in order, and every finding is fixed and re-checked before DELIVER. The jury and the customer panel are simulations run by agents. They find real defects early and cheaply, but they do not replace real users. Say so in the delivery note.

## 1. The pipeline

```
BUILD -> 9 VERIFY (machine gates G1 to G16, G19) -> 10 JURY (G17) -> 11 CUSTOMER (G18) -> fix loop -> 12 DELIVER -> 13 LEARN
```

| Stage | Who | Reads | Produces |
|---|---|---|---|
| 9 VERIFY | scripts and the builder | the running product | gate table with command output |
| 10 JURY | 9 independent seats, one agent per seat, fresh context | brief, rubric, running URL or repo, gate evidence | `reports/jury-<seat>.json`, merged score |
| 11 CUSTOMER | persona runs on the device matrix | the running URL only (no source) | `reports/customer-<persona>.json`, friction log |
| Fix loop | builder, then only the failed seats and widths again | merged findings | fixes and re-run evidence |

Run JURY and CUSTOMER only after VERIFY is green. Reviewing a build that fails its own gates wastes the panel.

## 2. Jury

Nine seats. Each seat is an existing agent in review-only mode: it may read, run tools and write its report, but it never edits product files.

| Seat | Agent | Judges | Evidence it must attach | Weight |
|---|---|---|---|---|
| Design | `design-master` | concept, specificity, hierarchy, type, colour, motion, anti-slop gate (design-master:references/ui/22-direction-and-anti-slop-gate.md), iOS finish (design-master:references/ui/19-ios-finish-and-device-matrix.md) | screenshots at 320, 390, 768, 1440, 2560; anti-slop score with reasons | 18 |
| UX | `design-master` with `design-master:references/ui/craft/usability-audit/overview.md` | flows, heuristics, error recovery, findings rated 0 to 4 | task walkthrough notes, audit table | 14 |
| Devices | `qa-perf-a11y-master` | every width from 230 to 5120, touch phones, zoom, landscape | `viewport_audit.py --sweep` JSON and screenshots | 12 |
| Accessibility | `qa-perf-a11y-master` | keyboard path, focus, contrast, labels, 200 percent zoom, reduced motion | axe output, keyboard recording notes | 10 |
| Performance | `qa-perf-a11y-master` | LCP, INP, CLS on throttled mobile, bundle size, image weight | Lighthouse or RUM numbers | 8 |
| Security | `security-master` | authorization, headers, secrets, rate limits, and for AI features `security-master:references/llm/00-guide.md` | scan output, probe report | 12 |
| Architecture and code | `architecture-master` | decision log, boundaries, tests, error handling, dependency health | decision log rows, test run | 10 |
| SEO and content | `seo-playbook` | metadata, structure, schema, copy truthfulness, no placeholders | crawl or lint output | 8 |
| Legal and trust | `legal-master` | consent, policies, claims, price and tax display, dark patterns | checklist with item ids | 8 |

### Scoring
- Each seat scores 0 to 4 per criterion: 0 broken, 1 weak, 2 acceptable, 3 good, 4 excellent. Seat score = mean x 25.
- Every score below 3 and every score of 4 cites evidence (file and line, screenshot path or tool output). A score without evidence counts as 2.
- Total = weighted sum of seat scores, out of 100.
- Pass (G17): total 85 or higher, no seat below 60, zero open S1 or S2 findings.
- Vetoes that fail the jury regardless of score: an open S1 security finding, a failed money or login path, horizontal scroll at any tested width, an unusable keyboard path, invented proof (fake reviews, stats or badges).

### Independence rules
1. Seats get the brief, the rubric, the running product and the gate evidence. They do not get the builder's reasoning or chat history.
2. Seats do not see each other's reports until all are written.
3. The builder never scores itself. If only one agent is available, run the seats one after another in separate sessions and say so.
4. Cross-model option (recommended for launches): run the Design, Security and Architecture seats on a different AI than the builder (see references/28). Different models miss different things. Use the same JSON schema.

### Report schema (one file per seat)
```json
{
  "seat": "devices",
  "agent": "qa-perf-a11y-master",
  "model": "name of the model that judged",
  "score": 78,
  "criteria": [{"id": "no-overflow-230-5120", "score": 3, "evidence": ".ofa/viewports/w230.png"}],
  "findings": [{"severity": "S2", "where": "checkout at 280px", "what": "pay button clipped", "fix": "stack the button, min-w-0 on the row"}],
  "verdict": "fail"
}
```
Merge with `python3 scripts/merge_reports.py reports/jury-*.json`.

## 3. Customer panel

Simulated customers use the product like real people and report what confused them. Personas run against the live URL with no source access, so they see only what a customer sees.

| Persona | Device and conditions | Main task |
|---|---|---|
| First-time mobile buyer | 360px Android, 3x pixel density, slow 4G | find a product, add to cart, start checkout |
| iPhone regular | 390px, touch, safe areas | the same task, plus the checkout payment step |
| Older customer | 390px, text zoom 200 percent, large touch | read the offer and place an order |
| Keyboard or screen-reader user | 1280px, keyboard only | reach the main action and complete it |
| Desk power user | 1440px | compare, filter, repeat purchase or login |
| Wide-screen desk | 3440px and 3840px | see the same pages without stretched or lost content |
| Fold or split screen | 230px and 280px | read and tap every primary action |
| Local-language visitor | 390px, Hindi or other locale | understand copy, prices, tax and delivery text |

Adapt the list to the product: replace the main task with the two or three jobs the product exists for.

### Run each persona
1. Write the persona's goal, device and network in one line.
2. Do the task in a browser with the persona's viewport and touch settings. Screenshot every step.
3. Log every moment of hesitation, wrong tap, unclear label, surprise or missing trust cue in a friction log.
4. Score: task completed (yes or no), steps taken against the shortest path, friction count, trust 0 to 10, "would I buy or sign up" 0 to 10.
5. Write the three biggest problems as findings with severity S1 to S4.

### Gate G18
Every persona completes the main task, no open severity S1 or S2 friction, and no persona's trust score is below 6. A simulated 8 out of 10 is a hypothesis, not evidence of demand.

### Real customers (do this before a public launch)
Ask the owner for 5 real people from the target audience. Give them the same tasks on their own phones, watch silently (screen share or recorded session), and record where they stop. Five users find most usability problems; session recordings and heatmaps after launch find the rest. Real results override simulated scores. Add each confirmed problem to the design log.

## 4. Fix loop
1. Merge all reports. Sort findings S1 to S4. Duplicates collapse to one finding that names every seat.
2. Fix every S1 and S2. Fix S3 unless the owner defers it in writing. S4 goes to the backlog.
3. Re-run only the failed seats, the affected widths and the persona runs that hit the finding. Re-run VERIFY if code changed.
4. Maximum 3 loops. If gates still fail, stop, show the remaining findings and ask the user for a decision.

## 5. Delivery note must state
Jury total and per-seat scores, customer-panel result, devices and widths actually tested (list), what was simulated, what was not tested (real devices, real users, real payments), and open S3 and S4 items.

## 6. Mistakes this prevents
Grading your own work. Reviewing a broken build. Seats that agree because they saw the same reasoning. Scores with no evidence. Testing only 375 and 1440. Treating simulated customers as market validation. Fixing symptoms without re-running the seat that found them.
