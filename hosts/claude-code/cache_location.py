"""Personal cache root for the installed Claude Code Linker."""
import os
from pathlib import Path


def cache_root() -> Path:
    return Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude") / "cache/keystone"
