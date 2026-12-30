# keystone: id=key.code.reader.discussion-selection kind=output_artifact artifact_kind=code produced_from=key.work.r034.w01.order governed_by=key.standard.skill.reader refs=key.standard.skill.reader.round-session-focus
"""Read Discussion choices and optional completed history without running the moderator."""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import NamedTuple, Optional


class Discussion(NamedTuple):
    ref: str
    status: str
    title: str
    panel: list[str]

    def rows(self, number: int) -> list[str]:
        rows = [f"│  {number}. {self.ref} [{self.status}] {self.title}"]
        for index, member in enumerate(self.panel, 1):
            branch = "└─" if index == len(self.panel) else "├─"
            rows.append(f"│     {branch} {member}")
        return rows


def profile_row(who: str, ref: str, text: str) -> str:
    """Show assignments only. The current report and personal experience are not inputs."""
    title = text.partition("\n")[0]
    label = "패널"
    match = re.fullmatch(re.escape(f"# {who} · 패널 · ") + r"([\w-]+)", title)
    if match:
        label = match[1]
    elif title in {f"# {who} · 화자", f"# {who} · 패널"}:
        person = text.partition("\n## 사람\n")[2].partition("\n## ")[0].strip()
        role = re.search(r"([가-힣]+(?:자|가|관|사|교수)|교수|엔지니어)(?:이다|다)\.", person)
        if role:
            label = role[1]
    assigned = []
    for section in text.split("\n## ")[1:]:
        if not section.startswith("지식 · "):
            continue
        labels = re.findall(r"^- 배정 \[([^\]\r\n]+)\]\(\.\./\.\./\.\./\.\./[^)\n]+\)"
                            r" · SHA-256 [a-f0-9]{64}$", section, re.MULTILINE)
        if not labels and title in {f"# {who} · 화자", f"# {who} · 패널"}:
            visible = re.sub(r"\]\([^)]*\)", "]", section)
            labels = re.findall(r"(?<![a-zA-Z0-9])(?:R[0-9]{3,}(?:-[A-Z]+)?|D[0-9]{3,})"
                                r"(?![a-zA-Z0-9])|기준서\([\w .·-]+\)", visible)
        assigned.extend(item for item in labels if item != ref and item.isprintable())
    return " · ".join([f"{who} {label}", *dict.fromkeys(assigned)])


def panel_row(docs: Path, report: str, ref: str, who: str) -> str:
    if re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]*", who) is None:
        return "패널 확인 필요"
    if not re.fullmatch(rf"discussions/{ref.lower()}-[a-z0-9-]+/key-discussion\.md", report):
        return f"{who} 패널"
    profile = Path(report).parent / "participants" / who.lower() / "key-participant.md"
    path = docs
    try:
        for part in profile.parts:
            path = path / part
            if path.is_symlink():
                return f"{who} 패널"
        if path.is_file():
            return profile_row(who, ref, path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError):
        pass
    return f"{who} 패널"


def choice(docs: Path, ref: str, events: list[dict], *,
           include_completed: bool = False) -> Optional[Discussion]:
    """Project navigation labels only. Discuss owns transition and dispatch validation."""
    if (not re.fullmatch(r"D[0-9]{3,}", ref) or not isinstance(events, list) or not events
            or not all(isinstance(event, dict) for event in events)
            or events[0].get("action") != "create"):
        raise ValueError("invalid_discussion")
    order = events[0]
    report = order.get("report", "")
    roster = order["participants"]
    title = order["title"]
    if (not isinstance(title, str) or not title.strip() or not isinstance(roster, list)
            or not roster or not all(isinstance(who, str) for who in roster)):
        raise ValueError("invalid_discussion")
    mode = order.get("mode")
    paused = started = completed = False
    waiting = None
    assigned = set()
    for event in events[1:]:
        action = event["action"]
        if action == "cancel" or (action == "answer" and event["decision"] == "stop"):
            return None
        if action == "conclude":
            if not include_completed:
                return None
            if event is not events[-1]:
                raise ValueError("invalid_discussion")
            completed = True
            break
        if action in {"pause", "resume"}:
            paused = action == "pause"
        elif action == "start":
            started = True
            report = event.get("report", report)
            assigned.update(event["participants"])
        elif action == "ask":
            waiting = event["reason"]
        elif action == "finish" and mode == "each_turn":
            waiting = "checkpoint"
        elif action == "answer":
            if event["decision"] == "decline" and (
                    waiting == "checkpoint" or event.get("on_decline") == "pause"):
                paused = True
            waiting = None
        elif action not in {"reply", "finish", "set_mode", "redirect", "confirm_source"}:
            raise ValueError("invalid_action")
        mode = event.get("mode", mode)
    if len(roster) > 3 and assigned:
        roster = [who for who in roster if who in assigned]
    status = "● 진행" if started else "○ 대기"
    if completed:
        status = "✓ 완료"
    elif paused or waiting:
        status = "일시정지" if paused else "사용자 대기"
    panel = [panel_row(docs, report, ref, who) for who in roster]
    return Discussion(ref, status, " ".join(title.split()), panel)


def discussion_choices(docs: Path, *, include_completed: bool = False) -> tuple[list[Discussion], bool]:
    """Keep available navigation on a partial or unreadable discussion log."""
    choices = []
    issue = False
    path = docs / "state" / "discussions.json"
    try:
        if docs.is_symlink() or path.parent.is_symlink() or path.is_symlink():
            return [], True
        if not path.exists():
            return [], False
        state = json.loads(path.read_text(encoding="utf-8"))
        if (not isinstance(state, dict) or type(state.get("schema_version")) is not int
                or state["schema_version"] != 1 or not isinstance(state.get("discussions"), dict)):
            return [], True
        for ref, events in state["discussions"].items():
            try:
                item = choice(docs, ref, events, include_completed=include_completed)
                if item:
                    choices.append(item)
            except (KeyError, ValueError, TypeError):
                issue = True
        choices.sort(key=lambda item: int(item.ref[1:]))
    except (OSError, ValueError, RecursionError):
        issue = True
    return choices, issue


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--docs", required=True, type=Path)
    parser.add_argument("--include-completed", action="store_true")
    options = parser.parse_args()
    entries, incomplete = discussion_choices(options.docs, include_completed=options.include_completed)
    for number, entry in enumerate(entries, 1):
        print("\n".join(entry.rows(number)))
    if incomplete:
        print("Discussion 목록 확인 필요")
