"""Runs one OFA hook without a shell: run.py <hook id> <script.py> [args...].

scripts/install_hooks.py uses it on Windows when Git Bash is missing, where the sh commands in hooks.json cannot run.
"""
import os
import runpy
import sys
from pathlib import Path


def main():
    hook_id, name, *args = sys.argv[1:]
    script = Path(__file__).resolve().parent.parent / "scripts" / name
    off = os.environ.get("OFA_HOOK_PROFILE") == "off" or hook_id in os.environ.get("OFA_DISABLED_HOOKS", "").split(",")
    if off or not script.is_file():
        return
    sys.argv = [str(script), *args]
    sys.path.insert(0, str(script.parent))
    runpy.run_path(str(script), run_name="__main__")


if __name__ == "__main__":
    main()
