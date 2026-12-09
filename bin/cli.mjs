#!/usr/bin/env node
/* one-for-all CLI: a thin Node shim over the Python tools so the suite is installable with
 * `npx one-for-all-suite` / `npm i -g one-for-all-suite`. It shells out to python3; all real
 * logic stays in scripts/ (single source of truth). Node >= 18, no dependencies. */
import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";

const ROOT = join(dirname(fileURLToPath(import.meta.url)), "..");
const HELP = `one-for-all <command> [args]

  plan [profile]            show what a profile installs (minimal|core|full)
  apply [profile] [--project DIR]  install agents, hooks and rules
  doctor                    check the install is healthy
  audit                     catalog sync check
  repair                    regenerate harness exports
  uninstall [--yes]         clear the install receipt
  install [--all|--claude|--codex|--gemini|--copilot] [--project DIR]
                            copy generated agents into a tool's folder

Everything runs the Python tools in scripts/. Requires python3 on PATH.`;

function py(script, args) {
  const r = spawnSync("python3", [join(ROOT, "scripts", script), ...args], { stdio: "inherit" });
  if (r.error && r.error.code === "ENOENT") {
    console.error("error: python3 not found on PATH. Install Python 3.8+ and retry.");
    process.exit(127);
  }
  process.exit(r.status === null ? 1 : r.status);
}

const [cmd, ...rest] = process.argv.slice(2);
if (!cmd || cmd === "-h" || cmd === "--help") {
  console.log(HELP);
  process.exit(0);
}
if (cmd === "install") {
  py("install.py", rest);
} else if (["plan", "apply", "doctor", "audit", "repair", "uninstall", "selftest"].includes(cmd)) {
  py("ofa.py", [cmd, ...rest]);
} else {
  console.error(`unknown command: ${cmd}\n\n${HELP}`);
  process.exit(2);
}
