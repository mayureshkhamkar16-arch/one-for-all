"""Environment for tests that install into a throwaway home, so none of them can touch the developer's real one."""
import os


def fake_env(home, **extra):
    # Windows resolves the home folder from USERPROFILE, not HOME; CLAUDE_CONFIG_DIR overrides both.
    env = {k: v for k, v in os.environ.items() if k not in ("CLAUDE_CONFIG_DIR", "OFA_SKILL_DIR")}
    env.update(HOME=str(home), USERPROFILE=str(home), **extra)
    return env
