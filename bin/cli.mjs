#!/usr/bin/env node
/* one-for-all CLI: a thin Node shim over the Python tools so the suite is usable with
 * `npx one-for-all-suite`. It shells out to python3; all real logic stays in scripts/. */
import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";

const ROOT = join(dirname(fileURLToPath(import.meta.url)), "..");
const HELP = `one-for-all <command> [args]

  install [...]   install agents/commands/hooks (scripts/install.py passthrough)
  eval            run the routing regression eval (scripts/route_eval.py)
  bench           print the quality scorecard (scripts/quality_bench.py)
  rules "<task>"  list the language rule files a task needs (scripts/rules_pick.py)
  squeeze [file]  compress logs/JSON before an AI reads them (scripts/token_saver.py)
  instincts       rebuild the cross-domain instincts (scripts/instincts.py --rebuild)

Requires python3 on PATH.`;
const MAP = { install: "install.py", eval: "route_eval.py", bench: "quality_bench.py",
             rules: "rules_pick.py", instincts: "instincts.py", squeeze: "token_saver.py" };

function py(script, args) {
  const r = spawnSync("python3", [join(ROOT, "scripts", script), ...args], { stdio: "inherit" });
  if (r.error && r.error.code === "ENOENT") { console.error("error: python3 not found on PATH."); process.exit(127); }
  process.exit(r.status === null ? 1 : r.status);
}

const [cmd, ...rest] = process.argv.slice(2);
if (!cmd || cmd === "-h" || cmd === "--help") { console.log(HELP); process.exit(0); }
if (cmd === "instincts") py("instincts.py", ["--rebuild", ...rest]);
else if (cmd === "squeeze") py("token_saver.py", ["squeeze", ...rest]);
else if (MAP[cmd]) py(MAP[cmd], rest);
else { console.error(`unknown command: ${cmd}\n\n${HELP}`); process.exit(2); }
