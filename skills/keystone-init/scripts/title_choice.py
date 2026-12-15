#!/usr/bin/env python3
"""Remember a project's explicit title opt-out for one host."""
import argparse
import json
import os
import sys
import tempfile
from pathlib import Path


def create_file(path: Path, content: bytes) -> None:
    """Publish complete bytes without overwriting a concurrent user's file."""
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as output:
        temp = Path(output.name)
    try:
        temp.write_bytes(content)
        os.link(temp, path)
    finally:
        temp.unlink(missing_ok=True)


def title_choice(project: Path, host: str, enabled: bool, action: str = "status") -> str:
    """Combine verified host configuration with the host-local decline marker."""
    if host not in ("codex", "claude") or action not in ("status", "decline", "confirm"):
        raise ValueError("Unknown title host or action")
    project = project.resolve(strict=True)
    directory = project / ("." + host)
    marker = directory / "keystone-title.declined"
    if not project.is_dir() or directory.is_symlink() or marker.is_symlink():
        raise ValueError(f"Invalid title preference location: {marker}")
    if marker.exists() and (not marker.is_file() or marker.read_bytes() != b"no\n"):
        raise ValueError(f"Unrecognized title preference: {marker}")
    if action == "confirm":
        if not enabled:
            raise ValueError("Verify the installed title setting before confirming it")
        marker.unlink(missing_ok=True)
    if action == "decline":
        if enabled:
            raise ValueError("The title hook is already configured")
        directory.mkdir(exist_ok=True)
        if not marker.exists():
            create_file(marker, b"no\n")
    if enabled:
        return "enabled"
    return "declined" if marker.exists() else "ask"


# The installed Init contract uses this minimal config for a new project.
CODEX_CONFIG = """[tui]
terminal_title = ["activity", "thread-title", "task-progress"]

[[hooks.UserPromptSubmit]]
[[hooks.UserPromptSubmit.hooks]]
type = "command"
command = '"$HOME/.codex/skills/keystone-reader/scripts/keystone_session_title.py" --hook'
"""


def codex_choice(project: Path, verified: bool, action: str) -> str:
    """Create a new config or preserve an existing one for Init's bounded TOML patch."""
    project = project.resolve(strict=True)
    path = project / ".codex/config.toml"
    if path.is_symlink() or path.parent.is_symlink():
        raise ValueError(f"Refusing redirected settings: {path}")
    present = path.exists()
    enabled = present and (verified or path.read_bytes() == CODEX_CONFIG.encode())
    choice = title_choice(project, "codex", enabled,
                          "decline" if action == "no" else "status")
    if action != "yes":
        return choice
    if present and not enabled:
        return "patch_required"
    if not present:
        path.parent.mkdir(exist_ok=True)
        create_file(path, CODEX_CONFIG.encode())
    return title_choice(project, "codex", True, "confirm")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", required=True, type=Path)
    parser.add_argument("--codex-hook-verified", action="store_true",
                        help="The caller verified both the title setting and the Keystone hook")
    parser.add_argument("action", choices=("status", "no", "yes"))
    args = parser.parse_args()
    try:
        choice = codex_choice(args.project, args.codex_hook_verified, args.action)
        print(json.dumps({"schema_version": 1, "status": "pass", "summary": {"choice": choice},
                          "diagnostics": []}))
    except (OSError, ValueError) as error:
        print(json.dumps({"schema_version": 1, "status": "fail", "summary": {},
                          "diagnostics": [{"code": "title_preference_conflict", "message": str(error)}]}))
        sys.exit(1)
