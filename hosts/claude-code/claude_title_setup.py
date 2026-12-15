#!/usr/bin/env python3
"""Inspect and apply the current project's Claude Round-title choice."""
import argparse
import fcntl
import json
import os
from pathlib import Path
import shlex
import shutil
import sys
import tempfile
from typing import Optional

# In the installed Init package both scripts live in this directory (also with -I).
sys.path.insert(0, str(Path(__file__).resolve().parent))
from title_choice import title_choice


PREFIX = ('python3 -I -B "${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills/keystone-reader/'
          'scripts/claude_session_title.py" --document-root ')


def apply_choice(project: Path, document_root: str, action: str) -> str:
    project = project.expanduser().resolve(strict=True)
    docs = Path(document_root)
    if not project.is_dir() or docs.is_absolute() or not docs.parts or ".." in docs.parts:
        raise ValueError("Expected a project and a repository-relative document root")
    directory = project / ".claude"
    path = directory / "settings.local.json"
    if directory.is_symlink() or path.is_symlink():
        raise ValueError(f"Refusing redirected settings: {path}")
    # Lock the existing project even for a first opt-out. Status creates no directory.
    fd = os.open(project, os.O_RDONLY)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        return update_choice(project, path, docs.as_posix(), action)
    finally:
        os.close(fd)


def update_choice(project: Path, path: Path, document_root: str, action: str) -> str:
    original = path.read_bytes() if path.exists() else None
    settings = json.loads(original) if original is not None else {}
    if not isinstance(settings, dict) or not isinstance(settings.setdefault("hooks", {}), dict):
        raise ValueError(f"Invalid hooks object in {path}")
    groups = settings["hooks"].setdefault("UserPromptSubmit", [])
    if not isinstance(groups, list):
        raise ValueError(f"Invalid UserPromptSubmit hooks in {path}")
    owned = None
    for group in groups:
        if not isinstance(group, dict) or not isinstance(group.get("hooks"), list):
            raise ValueError(f"Invalid UserPromptSubmit group in {path}")
        for hook in group["hooks"]:
            if (isinstance(hook, dict) and hook.get("type") == "command"
                    and str(hook.get("command", "")).startswith(PREFIX)):
                if owned is not None:
                    raise ValueError(f"Duplicate Keystone title hook in {path}")
                owned = hook
    choice = title_choice(project, "claude", owned is not None,
                          "decline" if action == "no" else "status")
    if action != "yes":
        return choice
    command = PREFIX + shlex.quote(document_root)
    if owned is None or owned["command"] != command:
        if owned is None:
            groups.append({"hooks": [{"type": "command", "command": command}]})
        else:
            owned["command"] = command
        path.parent.mkdir(exist_ok=True)
        save_settings(path, original, settings)
    return title_choice(project, "claude", True, "confirm")


def save_settings(path: Path, original: Optional[bytes], settings: dict) -> None:
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as temp:
        target = Path(temp.name)
    try:
        target.write_text(json.dumps(settings, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        if original is not None:
            shutil.copymode(path, target)
        if (path.read_bytes() if path.exists() else None) != original:
            raise ValueError(f"Settings changed during setup: {path}")
        os.replace(target, path)
    finally:
        target.unlink(missing_ok=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("status", "yes", "no"))
    parser.add_argument("--project", type=Path, required=True)
    parser.add_argument("--document-root", default="00_docs")
    args = parser.parse_args()
    try:
        choice = apply_choice(args.project, args.document_root, args.action)
        print(json.dumps({"schema_version": 1, "status": "pass", "summary": {"choice": choice},
                          "diagnostics": []}))
    except (OSError, ValueError) as error:
        print(json.dumps({"schema_version": 1, "status": "fail", "summary": {},
                          "diagnostics": [{"code": "title_setup_failed", "message": str(error)}]}))
        sys.exit(1)
