#!/usr/bin/env python3
# keystone: id=key.r031.claude.installer kind=output_artifact artifact_kind=code produced_from=key.work.r031.compatibility.order
"""Build and publish the eleven personal Claude Code skills on macOS or Linux."""
from __future__ import annotations

import argparse
import fcntl
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HOST = Path(__file__).resolve().parent
REPO = HOST.parents[1]
REQUIRED_FILES = {
    "init": ("scripts/title_choice.py", "scripts/claude_title_setup.py",
             "scripts/project_guidance.py", "scripts/project_guidance_core.py",
             "references/management-review.md"),
    "reader": ("scripts/work_state_runtime.py", "scripts/round_selection.py",
               "scripts/discussion_selection.py",
               "scripts/claude_session_title.py", "references/management-review.md"),
    "clarify": (),
    "author": ("scripts/validate_finalization.py", "scripts/managed_work_state.py"),
    "linker": ("scripts/graph_runtime/readiness_cli.py", "scripts/validate_graph.py"),
    "coordinator": ("scripts/validate_closure.py", "references/closure-validator.md"),
    "ideas": ("scripts/ideas.py",),
    "mission": ("scripts/mission.py", "references/records.md"),
    "orchestration": ("scripts/cpm.py", "references/planning.md",
                      "references/sessions.md", "references/review.md"),
    "discuss": ("scripts/discussion.py", "scripts/participants.py",
                "references/records.md", "references/participation.md"),
    "connect": ("scripts/github_workflow.py", "references/connected-standards.md"),
}
STORE = "keystone-packages"


def build(release: Path) -> None:
    """Assemble self-contained packages before changing the active installation."""
    for role in REQUIRED_FILES:
        name = f"keystone-{role}"
        source = REPO / "skills" / name
        target = release / name
        target.mkdir()
        contract = (source / "SKILL.md").read_text(encoding="utf-8")
        start, delimiter, rest = contract.partition("\n---\n")
        if not delimiter or f"\nname: {name}\n" not in start + "\n":
            raise ValueError(f"Invalid skill frontmatter: {source}")
        entry = (HOST / "skills" / f"{name}.md").read_text(encoding="utf-8")
        instructions = (
            '\nRead the bundled contract at `${CLAUDE_SKILL_DIR}/CONTRACT.md` before acting. '
            'Resolve its scripts/ and references/ relative to `${CLAUDE_SKILL_DIR}`. '
            'A handoff names another installed Keystone skill. Use the Skill tool when available '
            'within the original authorization. Use Claude Code permission prompts for scoped '
            'operations. The contract also documents Codex integrations for that host. '
            'On Claude Code use the host instructions below for those integrations.\n\n'
        )
        (target / "SKILL.md").write_text(start + delimiter + instructions + entry, encoding="utf-8")
        (target / "CONTRACT.md").write_text(rest.lstrip("\n"), encoding="utf-8")
        for directory in ("scripts", "references"):
            if (source / directory).is_dir():
                shutil.copytree(source / directory, target / directory, ignore=shutil.ignore_patterns(
                    "__pycache__", "*.pyc", "keystone_session_title.py"
                ))
        if role == "init":
            # Keep the shared CLI path while binding this package to Claude Code.
            guidance = target / "scripts/project_guidance.py"
            guidance.rename(guidance.with_name("project_guidance_core.py"))
            shutil.copy2(HOST / "claude_project_guidance.py", guidance)
            shutil.copy2(HOST / "claude_title_setup.py", target / "scripts/claude_title_setup.py")
        if role == "reader":
            shutil.copy2(HOST / "claude_session_title.py", target / "scripts/claude_session_title.py")
        if role == "linker":
            shutil.copy2(HOST / "cache_location.py", target / "scripts/graph_runtime/cache_location.py")
        for required in REQUIRED_FILES[role]:
            if not (target / required).is_file():
                raise ValueError(f"Missing package file: {name}/{required}")
    shutil.copy2(REPO / "VERSION", release / "VERSION")


def install(config: Path) -> None:
    """Publish one release through eleven stable links and one atomic current pointer."""
    config = config.expanduser().resolve()
    codex = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex").expanduser().resolve()
    if config in (codex, (Path.home() / ".codex").resolve(), REPO):
        raise ValueError(f"Choose a dedicated Claude configuration directory: {config}")
    skills = config / "skills"
    store = config / STORE
    for directory in (skills, store):
        if directory.is_symlink():
            raise ValueError(f"Refusing redirected install directory: {directory}")
        directory.mkdir(parents=True, exist_ok=True)

    # Lock the directory inode; a killed installer needs no lock-file cleanup.
    fd = os.open(store, os.O_RDONLY)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        publish(skills, store)
    finally:
        os.close(fd)


def publish(skills: Path, store: Path) -> None:
    current = store / "current"
    previous = None
    if os.path.lexists(current):
        if not current.is_symlink():
            raise ValueError(f"Unexpected current installation: {current}")
        old = Path(os.readlink(current))
        if old.parent != Path(".") or not old.name.startswith("release-"):
            raise ValueError(f"Unexpected release link: {current}")
        previous = store / old
        if previous.is_symlink() or not (previous / ".keystone-release").is_file():
            raise ValueError(f"Unrecognized previous release: {previous}")

    missing = []
    for role in REQUIRED_FILES:
        name = f"keystone-{role}"
        path = skills / name
        target = Path("..") / STORE / "current" / name
        if not os.path.lexists(path):
            missing.append((path, target))
        elif not path.is_symlink() or os.readlink(path) != str(target):
            raise ValueError(f"Existing skill is not managed by this installer: {path}")

    release = Path(tempfile.mkdtemp(prefix="release-", dir=store))
    created = []
    try:
        build(release)
        (release / ".keystone-release").touch()
        for path, target in missing:
            path.symlink_to(target, target_is_directory=True)
            created.append(path)
        with tempfile.TemporaryDirectory(dir=store) as tmp:
            pointer = Path(tmp) / "current"
            pointer.symlink_to(release.name, target_is_directory=True)
            os.replace(pointer, current)
    finally:
        if not current.is_symlink() or os.readlink(current) != release.name:
            for path in created:
                path.unlink()
            shutil.rmtree(release)
    if previous:
        shutil.rmtree(previous)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--title-project", type=Path, help="Enable Round titles in this project")
    parser.add_argument("--document-root", default="00_docs", help="Document root within that project")
    args = parser.parse_args()
    try:
        root = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude")
        install(root)
        if args.title_project:
            helper = root.expanduser() / "skills/keystone-init/scripts/claude_title_setup.py"
            result = subprocess.run([sys.executable, "-I", "-B", str(helper), "yes",
                                     "--project", str(args.title_project),
                                     "--document-root", args.document_root])
            if result.returncode:
                sys.exit(result.returncode)
        print(f"Installed {len(REQUIRED_FILES)} Keystone skills in {root.expanduser().resolve() / 'skills'}")
    except (OSError, ValueError) as error:
        sys.exit(str(error))
