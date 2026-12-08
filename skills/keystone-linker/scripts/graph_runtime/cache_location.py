"""Personal cache root for the Codex Linker."""
import os
from pathlib import Path


def cache_root() -> Path:
    return Path(os.environ.get("CODEX_HOME", str(Path.home() / ".codex"))) / "cache/keystone"
