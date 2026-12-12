---
name: continuous-agent-loop
description: Runs an agent continuously on a schedule or work queue with headless invocation, locking, logging and spend caps; use for recurring triage or maintenance jobs.
category: agents
triggers: [continuous agent, scheduled agent, agent cron, headless agent, agent on a queue, recurring agent job, background agent]
agents: [orchestrator, observability-watchdog, devops-master]
---
# Run an Agent Continuously

A scheduled or queue-driven agent that picks up work, runs headless with fixed permissions, logs every run, and cannot overlap, overspend or run forever.

## When to use
- Recurring work: nightly dependency checks, issue triage, log summaries, doc refresh.
- Work arrives on a queue (tickets, webhooks) and each item is independent.
- You want the agent off developer laptops and on a server or CI runner.
- You need an audit trail of what the agent did and when.

## Steps
1. Make one invocation do one unit of work. Use the agent CLI in non-interactive mode, for example `claude -p "<task prompt>" --output-format json --max-turns 20`, or your own harness entry point.
2. Fix permissions per job: list allowed tools explicitly (for example with `--allowedTools`), run as a dedicated low-privilege user, and pass credentials from a secret store as environment variables such as `<API_KEY>`, never in the prompt.
3. Choose the trigger: cron or a CI scheduled workflow for periodic jobs, a queue consumer for event-driven jobs. Keep the interval longer than the 95th percentile run time.
4. Prevent overlap with a lock: `flock -n /var/lock/agent-triage.lock <command>` on a single host, or a lease row in a database for multiple workers.
5. Wrap each run with a hard wall-clock timeout, for example `timeout 15m <command>`, so a hung run is killed.
6. Write a run record: start, end, exit code, item ID, tokens or cost if available, and the JSON output. Ship logs to your normal log store.
7. Enforce a daily spend cap outside the agent: a counter checked before each run that skips work once exceeded and alerts.
8. Mark items processed only after success, so failures are retried next cycle, with a max attempt count to stop poison items.
9. Alert on: consecutive failures (for example 3), no successful run in 2 intervals, and spend over 80 percent of the cap.

## Checks (done when)
- Two triggers fired at once produce only one active run.
- A run exceeding the timeout is killed and recorded as failed.
- Every run leaves a record with item ID, result and duration.
- Spend cap stops runs when exceeded, verified with a low test cap.
- A poison item stops after the max attempt count and is flagged.

## Pitfalls
- Broad permissions because it "only runs on a schedule": unattended runs need the tightest scope.
- No lock: slow runs overlap and duplicate comments, commits or emails.
- Secrets inside prompts or logs: pass via environment and redact logs.
- Processing marked before success: failed items vanish silently.
- No alert on silence: a broken job that never runs looks like a quiet day.
