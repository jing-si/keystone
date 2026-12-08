"""Reader Round selection and source titles shared by host adapters."""

import re
import sys
from pathlib import Path
from typing import Any, Mapping, Sequence

from work_state_runtime import parse_frontmatter


def active_works(state: Mapping[str, Any]) -> Sequence[Mapping[str, Any]]:
    value = state.get("active_works")
    if not isinstance(value, list):
        return ()
    return tuple(item for item in value if isinstance(item, dict))


def _round_sort_key(round_ref: str) -> Any:
    match = re.fullmatch(r"R(\d+)(?:-([A-Z]+))?", round_ref.upper())
    if match is None:
        return (sys.maxsize, sys.maxsize)
    suffix = match.group(2)
    suffix_value = 0
    if suffix is not None:
        for character in suffix:
            suffix_value = suffix_value * 26 + ord(character) - ord("A") + 1
    return (int(match.group(1)), suffix_value)


def round_hierarchy(state: Mapping[str, Any]) -> Sequence[Mapping[str, Any]]:
    hierarchy = state.get("round_hierarchy")
    if not isinstance(hierarchy, list):
        return ()
    return tuple(item for item in hierarchy if isinstance(item, dict))


def round_entries(state: Mapping[str, Any]) -> Sequence[Mapping[str, Any]]:
    """Keep each Round's own execution separate from activity in its subtree."""
    entries = []
    activity = {}
    if state.get("mode") == "managed_state":
        for item in state.get("managed_items", ()):
            ref = item["ref"]
            if item["kind"] == "round":
                entries.append(dict(round_ref=ref, parent_round_ref=ref.split("-")[0],
                                    status=item["execution"], management="open",
                                    approval=item.get("approval"), finalization=item.get("finalization"),
                                    path=item.get("order_path")))
            if item["kind"] in {"step", "work"} and item["execution"] in {"in_progress", "blocked"}:
                activity.setdefault(ref.split("/")[0], set()).add((item["kind"], item["execution"]))
    else:
        for parent in round_hierarchy(state):
            for entry in (parent, *parent.get("child_rounds", ())):
                if isinstance(entry, dict) and isinstance(entry.get("round_ref"), str):
                    entries.append(dict(entry, parent_round_ref=parent["round_ref"]))
        for work in active_works(state):
            local = activity.setdefault(work["round_ref"], set())
            for step in work.get("active_step_candidates", ()):
                status = step.get("work_status")
                if status in {"active", "in_progress", "blocked"}:
                    local.add(("step", "blocked" if status == "blocked" else "in_progress"))
            if work.get("status") in {"active", "in_progress", "blocked"}:
                local.add(("work", "blocked" if work["status"] == "blocked" else "in_progress"))
    for entry in entries:
        entry["activity"] = activity.get(entry["round_ref"], ())
    return tuple(sorted(entries, key=lambda item: _round_sort_key(item["round_ref"])))


def selectable_rounds(state: Mapping[str, Any]) -> Sequence[Mapping[str, Any]]:
    return tuple(entry for entry in round_entries(state)
                 if entry.get("management") == "open" or
                 (entry.get("management") != "not_loaded" and isinstance(entry.get("status"), str)
                  and entry["status"] not in {"accepted", "cancelled"}))


def round_source(project_root: Path, candidate: Mapping[str, Any]) -> tuple[str, Mapping[str, Any]]:
    round_ref = candidate["round_ref"]
    path = candidate.get("path")
    if not path:
        return round_ref, {}
    try:
        source = (project_root / path).read_text(encoding="utf-8")
        metadata = parse_frontmatter(source)
    except (OSError, UnicodeError, ValueError):
        return round_ref, {}
    title = metadata.get("title")
    if isinstance(title, str) and title.strip():
        return title.strip(), metadata
    heading = re.search(r"^#\s+(.+?)\s*$", source, re.MULTILINE)
    if heading:
        value = re.sub(r"^" + re.escape(round_ref) + r"\s+", "", heading.group(1))
        value = re.sub(r"\s+(?:작업서|작업)\s*색인$", "", value)
        return value.strip() or round_ref, metadata
    return round_ref, metadata
