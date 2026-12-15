"""Reader Round selection and source titles shared by host adapters."""

import argparse
import re
import sys
from pathlib import Path
from typing import Any, Mapping, Sequence

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))

from work_state_runtime import evaluate_repository, parse_frontmatter
from managed_work_state import EVENT, ROUND, StateStore, decode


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


ROUND_LABELS = {
    "Planned": "계획", "In Progress": "진행", "Blocked": "차단", "Review": "검수",
    "Done": "완료", "Rejected": "반려", "Skipped": "스킵", "Cancelled": "취소",
    "Superseded": "대체", "Unknown": "미상",
}

STATUS_SYMBOLS = {"Planned": "○", "In Progress": "●", "Review": "△", "Done": "✓"}


def _round_status(execution, approval):
    if execution in {"cancelled", "superseded", "skipped"}:
        return execution.capitalize()
    if approval == "rejected":
        return "Rejected"
    if execution == "complete":
        return {"accepted": "Done", "pending": "Review"}.get(approval, "Unknown")
    return {"planned": "Planned", "active": "In Progress", "in_progress": "In Progress",
            "blocked": "Blocked", "accepted": "Done"}.get(execution, "Unknown")


def _display_state(candidate: Mapping[str, Any], metadata: Mapping[str, Any]) -> tuple[str, Any]:
    source = candidate if candidate.get("management") in {"open", "closed"} else metadata

    def value(key: str) -> Any:
        field = source.get(key)
        return field.get("state") if isinstance(field, dict) else field

    return _round_status(candidate.get("status"), value("approval")), value("finalization")


def _is_completed(project_root: Path, entry: Mapping[str, Any]) -> bool:
    if entry.get("status") not in {"complete", "accepted"}:
        return False
    metadata = {} if entry.get("management") else round_source(project_root, entry)[1]
    return _display_state(entry, metadata)[0] == "Done"


def _prior_indexes(store: StateStore, works: Path, managed: set[str]) -> tuple[list[dict], bool]:
    """Read pre-migration history only where no managed identity has superseded it."""
    entries = []
    issue = False
    for pattern in ("r*/00_key-index.md", "r*/r*/00_key-index.md"):
        for path in sorted(works.glob(pattern)):
            relative = path.relative_to(store.root).as_posix()
            try:
                raw = store.read(relative)
                metadata = parse_frontmatter(raw.decode("utf-8")) if raw else {}
                if not metadata or metadata.get("doc_type") != "work_round":
                    continue
                ref = metadata.get("round_ref")
                if not isinstance(ref, str) or not ROUND.fullmatch(ref) or ref in managed:
                    continue
                if _display_state({"status": metadata.get("round_status")}, metadata)[0] == "Done":
                    entries.append(dict(round_ref=ref, parent_round_ref=ref.split("-")[0],
                                        status="accepted", path=relative, prior_index=True))
            except (OSError, ValueError, TypeError):
                issue = True
    return entries, issue


def _completed_history(project_root: Path, document_root: str,
                       current: set[str]) -> tuple[list[dict], bool]:
    """Discover candidate locators only on opt-in. Verify closure against the current facade."""
    store = StateStore(project_root, document_root)
    completed = {}
    managed = current.copy()
    issue = False
    works = store.path(document_root + "/works")
    for path in sorted(works.rglob("key-work-*.md")):
        relative = path.relative_to(store.root).as_posix()
        try:
            raw = store.read(relative)
            if raw is None:
                issue = True
                continue
            refs = set()
            for match in EVENT.finditer(raw.decode("utf-8")):
                event = decode(match[1].encode("utf-8"))
                if (isinstance(event, dict) and isinstance(event.get("ref"), str)
                        and ROUND.fullmatch(event["ref"])):
                    refs.add(event["ref"])
            for ref in refs - current:
                history = store.inspect(ref, relative)
                last = history["last_event"]
                if last is None:  # Fenced examples are not management records.
                    continue
                if ref in managed:
                    completed.pop(ref, None)
                    issue = True
                    continue
                managed.add(ref)
                if history["status"] != "closed" or last["reason"] != "complete":
                    continue
                if last["result"]["order_path"] != relative:
                    issue = True
                    continue
                completed[ref] = dict(round_ref=ref, parent_round_ref=ref.split("-")[0],
                                      path=relative, status="accepted", management="closed")
        except (OSError, ValueError, RecursionError):
            issue = True
    older, older_issue = _prior_indexes(store, works, managed)
    return [*completed.values(), *older], issue or older_issue


def listed_rounds(project_root: Path, state: Mapping[str, Any], *,
                  include_completed: bool = False) -> tuple[list[Mapping[str, Any]], bool]:
    """Filter display only. Historical entries never join the execution candidate set."""
    current = list(selectable_rounds(state))
    if not include_completed:
        return [item for item in current if not _is_completed(project_root, item)], False
    issue = False
    if state.get("mode") == "managed_state":
        closed, issue = _completed_history(project_root, state.get("document_root", "00_docs"),
                                           {item["round_ref"] for item in current})
        current.extend(closed)
    else:
        current.extend(item for item in round_entries(state)
                       if item.get("status") == "accepted" and not item.get("management"))
    return sorted(current, key=lambda item: _round_sort_key(item["round_ref"])), issue


def round_row(project_root: Path, candidate: Mapping[str, Any], lang: str = "ko") -> str:
    title, metadata = round_source(project_root, candidate)
    status, finalization = _display_state(candidate, metadata)
    label = ROUND_LABELS[status] if lang == "ko" else status
    if status in STATUS_SYMBOLS:
        label = f"{STATUS_SYMBOLS[status]} {label}"
    row = "{} [{}]".format(candidate["round_ref"], label)
    if title != candidate["round_ref"]:
        row += " " + title
    if candidate.get("prior_index"):
        row += " · 전환 전 기록" if lang == "ko" else " · Pre-migration record"
    if finalization == "pending":
        row += " · 정리 대기" if lang == "ko" else " · Pending finalization"
    elif finalization == "in_progress":
        row += " · 정리 중" if lang == "ko" else " · Finalizing"
    for execution, summary in (("blocked", "Blocked"), ("in_progress", "In Progress")):
        if status == summary:
            continue
        for kind in ("step", "work"):
            if (kind, execution) in candidate.get("activity", ()):
                name = kind.capitalize()
                if lang == "ko":
                    row += " · 하위 " + name + (" 차단" if execution == "blocked" else " 진행 중")
                else:
                    row += " · " + name + (" blocked" if execution == "blocked" else " in progress")
                break
    return row


def numbered_rounds(candidates: Sequence[Mapping[str, Any]]) -> list[str]:
    visible = {item["round_ref"] for item in candidates}
    return [item["round_ref"] for item in candidates
            if item.get("parent_round_ref") == item["round_ref"]
            or item.get("parent_round_ref") not in visible]


def round_groups(project_root: Path, candidates: Sequence[Mapping[str, Any]]) -> list[list[str]]:
    numbered = set(numbered_rounds(candidates))
    groups = []
    parent_groups = {}
    group_number = 0
    for candidate in candidates:
        round_ref = candidate["round_ref"]
        parent_ref = candidate.get("parent_round_ref", round_ref)
        row = round_row(project_root, candidate)
        if round_ref in numbered:
            group_number += 1
            group = ["│  {}. {}".format(group_number, row)]
            groups.append(group)
            parent_groups[round_ref] = group
        else:
            parent_groups[parent_ref].append("│     └─ " + row)
    return groups


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--document-root", default="00_docs")
    parser.add_argument("--include-completed", action="store_true")
    args = parser.parse_args()
    try:
        result = evaluate_repository(args.root, args.document_root)
        if result.get("status") != "pass":
            raise ValueError("Work State 확인 필요")
        entries, issue = listed_rounds(args.root, result["state"],
                                      include_completed=args.include_completed)
        for index, group in enumerate(round_groups(args.root, entries)):
            if index:
                print("│")
            print("\n".join(group))
        if issue:
            print("일부 Round 완료 이력 확인 필요")
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
