#!/usr/bin/env node
/* one-for-all CLI: a thin Node shim over the Python tools so the suite is usable with
 * `npx one-for-all-suite`. It shells out to python3; all real logic stays in scripts/. */
import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";
import { homedir } from "node:os";

const ROOT = join(dirname(fileURLToPath(import.meta.url)), "..");
const HELP = `one-for-all <command> [args]

  install [...]   install skill, agents, commands, hooks, companions (scripts/install.py --stable)
  eval            run the routing regression eval (scripts/route_eval.py)
  bench           print the quality scorecard (scripts/quality_bench.py)
  rules "<task>"  list the language rule files a task needs (scripts/rules_pick.py)
  go "<idea>"     start the idea-to-ship pipeline (scripts/pipeline.py start)
  next | done     show or finish the current pipeline stage
  swarm <url>     200-persona test swarm on your own app (scripts/swarm.py run)
  slop [path]     AI-slop and duplicate-code scan (scripts/slop_scan.py)
  brain [cmd]     project brain: sync, ask, note, prefer (scripts/brain.py)
  seo-gap ...     keyword and competitor gap (scripts/seo_gap.py)
  update          check what in OFA is stale (scripts/self_update.py check)
  squeeze [file]  compress logs/JSON before an AI reads them (scripts/token_saver.py)
  instincts       rebuild the cross-domain instincts (scripts/instincts.py --rebuild)

Requires Python 3.8 or newer.`;
const MAP = { eval: "route_eval.py", bench: "quality_bench.py",
             rules: "rules_pick.py", instincts: "instincts.py", squeeze: "token_saver.py",
             brain: "brain.py", "seo-gap": "seo_gap.py" };
const SUB = { go: ["pipeline.py", "start"], next: ["pipeline.py", "next"], done: ["pipeline.py", "done"], swarm: ["swarm.py", "run"],
             slop: ["slop_scan.py"], update: ["self_update.py", "check"], squeeze: ["token_saver.py", "squeeze"] };

function py(script, args) {
  // Windows often has only `python` or `py`, and its `python3` can be a stub that just opens the Store, so each one is tried.
  const exe = ["python3", "python", "py", join(homedir(), ".ofa-python", "bin", "python3"), join(homedir(), ".ofa-python", "python.exe")]
    .find((p) => spawnSync(p, ["-c", "import sys; sys.exit(sys.version_info < (3, 8))"], { stdio: "ignore" }).status === 0);
  if (!exe) { console.error("error: Python 3.8 or newer not found. Install it from python.org, or use the one-line installer, which adds its own."); process.exit(127); }
  const r = spawnSync(exe, [join(ROOT, "scripts", script), ...args], { stdio: "inherit" });
  process.exit(r.status === null ? 1 : r.status);
}

const [cmd, ...rest] = process.argv.slice(2);
if (!cmd || cmd === "-h" || cmd === "--help") { console.log(HELP); process.exit(0); }
if (cmd === "install") py("install.py", ["--stable", ...rest]);
if (cmd === "instincts") py("instincts.py", ["--rebuild", ...rest]);
else if (SUB[cmd]) py(SUB[cmd][0], [...SUB[cmd].slice(1), ...(cmd === "slop" && !rest.length ? ["."] : rest)]);
else if (MAP[cmd]) py(MAP[cmd], rest);
else { console.error(`unknown command: ${cmd}\n\n${HELP}`); process.exit(2); }
