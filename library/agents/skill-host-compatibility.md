---
name: skill-host-compatibility
description: Makes a skill portable across agent hosts by isolating host-specific tool names, paths and features behind plain steps and fallbacks; use when sharing skills.
category: agents
triggers: [portable skill, skill works in other agents, cross host skill, skill compatibility, different agent cli, skill not loading in host]
agents: [ai-engineering-master, docs-master]
---
# Make a Skill Work Across Agent Hosts

A skill that gives correct results in each target host (CLI agents, IDE agents, chat apps with file access) because it relies on plain instructions and degrades gracefully where a feature is missing.

## When to use
- One skill library is shared by people using different agent tools.
- A skill works in one host but is ignored or fails in another.
- You publish skills for others and cannot control their host.
- A host changes its tool names or loading rules.

## Steps
1. List target hosts and, for each, record: where skills or instruction files are read from, which frontmatter keys are recognized, available tools (shell, file edit, web), and size limits.
2. Use the common subset in frontmatter: a `name` and a one-sentence `description` are the most widely understood. Treat extra keys as optional metadata that some hosts ignore.
3. Describe actions, not host tool names: write "read the file `src/app.ts`" or "run `npm test`" instead of naming a specific host's internal tool.
4. Mark optional capabilities with a fallback in the same step: "If you can run shell commands, run `npm test`; otherwise ask the user to run it and paste the summary."
5. Use relative paths from the repo root and avoid OS-specific commands where a portable one exists; when unavoidable, give both (for example a POSIX and a PowerShell line).
6. Keep the file self-contained: no reliance on another skill being loaded, a specific memory file, or host-only slash commands.
7. Respect the smallest size limit among targets; move long references into separate files and say when to read them.
   ```
   | host        | loaded | steps followed | result |
   |-------------|--------|----------------|--------|
   | cli agent A | yes    | yes            | pass   |
   | ide agent B | no     | n/a            | fail   |
   ```
8. Test in each host with the same 2 or 3 prompts. Record: loaded (yes or no), steps followed, result passed. Fix the description if loading fails; fix steps if execution differs.
9. Note host-specific install instructions (where to place the file) in a separate README, not in the skill body.

## Checks (done when)
- The skill uses only widely recognized frontmatter keys as required fields.
- No step depends on a host-specific tool name without a fallback.
- Paths are relative and commands are portable or given per OS.
- A test matrix shows loading and results for every target host.

## Pitfalls
- Assuming every host runs shell commands: chat-only hosts cannot. Provide the manual path.
- Host-only syntax (special variables or commands) in the body: other hosts read it as literal text.
- Testing only in your own host: compatibility claims need a run in each target.
- Bloating the skill with per-host branches: keep the body generic and put host notes in the README.
