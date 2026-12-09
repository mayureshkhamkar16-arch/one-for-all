#!/usr/bin/env python3
"""Build the output-quality eval tasks for the jury. Offline, no external service, no key.

  run_llm_eval.py --build     # pair each prompt with the router's plan -> tasks.json
  run_llm_eval.py --selftest

During a real run the jury and customer panel (references/24) read tasks.json and score each
output against gold/llm-eval/rubric.md, the same way they score any build. There is nothing to
call: the reviewer is the orchestrator itself, not an outside API.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import route  # noqa: E402


def load_prompts():
    return [json.loads(l) for l in (HERE / "prompts.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]


def build():
    tasks = []
    for p in load_prompts():
        plan = route.plan(p["task"])
        tasks.append({"id": p["id"], "task": p["task"], "must": p.get("must", []),
                      "router_specialists": plan["specialists"], "mode": plan["mode"],
                      "rubric": ["routing_fit", "correctness", "security", "completeness", "craft"]})
    (HERE / "tasks.json").write_text(json.dumps(tasks, indent=2), encoding="utf-8")
    print(f"built {len(tasks)} jury tasks -> gold/llm-eval/tasks.json")
    return tasks


def main(argv):
    if "--selftest" in argv:
        return 0 if len(build()) >= 5 else 1
    build()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
