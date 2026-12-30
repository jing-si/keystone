#!/usr/bin/env python3
"""Run the shared Init planner for the project-root CLAUDE.md only."""
from pathlib import Path
import sys

# Load the bundled planner even under isolated Python (-I).
sys.path.insert(0, str(Path(__file__).resolve().parent))
from project_guidance_core import main as run_guidance


def main() -> int:
    """Use Claude Code's fixed destination for both preview and apply."""
    return run_guidance(host="claude")


if __name__ == "__main__":
    raise SystemExit(main())
