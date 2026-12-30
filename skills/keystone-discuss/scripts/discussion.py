#!/usr/bin/env python3
# keystone: id=key.artifact.r034.discussion kind=output_artifact artifact_kind=code produced_from=key.work.r034.w01.order governed_by=key.standard.skill.discuss
"""Record moderator actions and recover individual panelists without launching workers."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import tempfile
from contextlib import contextmanager
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Iterator, Optional

SCRIPT_ROOT = Path(__file__).resolve().parent
if str(SCRIPT_ROOT) not in sys.path:
    sys.path.insert(0, str(SCRIPT_ROOT))

from participants import Journal, Speaker, profile_input, validate_roster

MAX_PARTICIPANTS = 3
KINDS = {
    "opening", "information", "cross_review", "challenge", "clarification", "proposal",
    "simulation", "verification", "revision", "synthesis", "conclusion",
}
REASONS = {"scope", "criteria", "access", "budget", "tradeoff", "checkpoint", "authority"}
FIELDS = {
    "create": "title participants mandate mode limit",
    "start": "kind participants prompt",
    "reply": "turn participant result evidence",
    "confirm_source": "turn participant label source_sha256 reason",
    "finish": "turn summary",
    "ask": "reason question",
    "answer": "decision instruction",
    "pause": "instruction",
    "resume": "instruction",
    "set_mode": "mode instruction",
    "redirect": "instruction",
    "cancel": "instruction",
    "conclude": "summary",
}


def require(condition: bool, code: str) -> None:
    if not condition:
        raise ValueError(code)


def validate(event: dict) -> str:
    """Check an incoming or persisted event before interpreting its fields."""
    require(isinstance(event, dict), "invalid_event")
    action = event.get("action")
    require(isinstance(action, str) and action in FIELDS, "invalid_action")
    required = set(FIELDS[action].split()) | {"action"}
    optional = {
        "answer": {"limit", "mode", "on_decline"},
        "start": {"protocol", "report", "report_sha256"},
        "create": {"protocols", "report", "continuity"},
        "reply": {"report_sha256", "review", "reply_to"},
        "finish": {"report_sha256"},
        "conclude": {"report_sha256"},
        "ask": {"protocol"},
    }.get(action, set())
    require(required <= event.keys() <= required | optional, "invalid_fields")
    for key, value in event.items():
        if key == "continuity":
            require(type(value) is bool, "invalid_continuity")
        elif key == "limit":
            require(type(value) is int and value > 0, "invalid_limit")
        elif key == "reply_to":
            require(isinstance(value, list) and bool(value)
                    and all(isinstance(item, str) and item for item in value)
                    and len(set(value)) == len(value), "invalid_reply_to")
        elif key in {"report_sha256", "source_sha256"}:
            require(isinstance(value, str) and re.fullmatch("[0-9a-f]{64}", value) is not None,
                    "invalid_report_digest" if key == "report_sha256" else "invalid_source_digest")
        elif key in {"participants", "protocols"}:
            require(isinstance(value, list) and bool(value), "invalid_participants")
            require(all(isinstance(ref, str) and ref.strip() == ref and ref for ref in value),
                    "invalid_participants")
            require(len(set(value)) == len(value), "duplicate_participant")
        else:
            require(isinstance(value, str) and bool(value.strip()), "invalid_text")
    if "mode" in event:
        require(event["mode"] in {"guided", "each_turn"}, "invalid_mode")
    if event.get("continuity"):
        require("report" in event, "missing_report_binding")
        validate_roster(event["participants"])
    return action


@dataclass
class Turn:
    ref: str
    kind: str
    participants: list[str]
    prompt: str
    protocol: Optional[str]
    replies: dict[str, str] = field(default_factory=dict)
    confirmed_sources: dict[str, dict[str, str]] = field(default_factory=dict)


@dataclass
class Session:
    title: str
    participants: list[str]
    mandate: str
    mode: str
    limit: int
    protocols: list[str] = field(default_factory=list)
    count: int = 0
    completed: int = 0
    turn: Optional[Turn] = None
    question: Optional[dict] = None
    paused: bool = False
    terminal: Optional[str] = None
    instruction: str = ""
    report: Optional[str] = None
    report_sha256: Optional[str] = None
    continuity: bool = False

    def project(self) -> dict:
        """Return only the current agenda and outstanding work, without agent handles."""
        state = self.terminal or ("collecting" if self.turn else "ready")
        if self.paused:
            state = "paused"
        elif self.question:
            state = "waiting_user"
        missing = []
        if self.turn:
            missing = [p for p in self.turn.participants if p not in self.turn.replies]
        can_dispatch = state == "collecting" and len(self.participants) <= MAX_PARTICIPANTS
        result = dict(asdict(self), execution=state, missing=missing,
                      dispatchable=missing if can_dispatch else [])
        if self.turn and not self.turn.confirmed_sources:
            del result["turn"]["confirmed_sources"]
        return result

    def start(self, event: dict) -> None:
        require(self.turn is None, "turn_in_progress")
        require(self.count < self.limit, "turn_limit")
        require(event["kind"] in KINDS, "invalid_kind")
        require(set(event["participants"]) <= set(self.participants), "unknown_participant")
        if event["kind"] == "simulation":
            require("protocol" in event, "missing_protocol")
            require(event["protocol"] in self.protocols, "protocol_not_authorized")
        else:
            require("protocol" not in event, "unexpected_protocol")
        if "report" in event:
            require(self.report in {None, event["report"]}, "report_already_bound")
            self.report = event["report"]
        require(bool(self.report) == ("report_sha256" in event), "missing_report_binding")
        if self.report_sha256:
            require(event["report_sha256"] == self.report_sha256, "report_changed")
        self.report_sha256 = event.get("report_sha256")
        self.count += 1
        self.turn = Turn(f"T{self.count:02d}", event["kind"], event["participants"],
                         event["prompt"], event.get("protocol"))

    def collect(self, action: str, event: dict) -> None:
        turn = self.turn
        require(turn is not None and turn.ref == event["turn"], "wrong_turn")
        if action == "confirm_source":
            who = event["participant"]
            require(self.continuity, "continuity_disabled")
            require(who in turn.participants, "unknown_participant")
            turn.confirmed_sources.setdefault(who, {})[event["label"]] = event["source_sha256"]
            return
        if action == "reply":
            who = event["participant"]
            require(who in turn.participants, "unknown_participant")
            require(who not in turn.replies, "duplicate_reply")
            result = event["result"]
            require(result in {"submitted", "source_review", "failed", "unavailable"},
                    "invalid_result")
            if self.report and result == "submitted":
                require(event.get("report_sha256") == self.report_sha256, "report_mismatch")
                require(event.get("review") in {"initial", "confirmed", "correction", "uncertain"},
                        "invalid_review")
            else:
                require(not {"report_sha256", "review", "reply_to"}.intersection(event),
                        "unexpected_review")
            turn.replies[who] = result
            return
        require(set(turn.replies) == set(turn.participants), "missing_reply")
        self.publish(event)
        self.turn = None
        self.completed += 1
        if self.mode == "each_turn":
            self.question = {"reason": "checkpoint", "question": event["summary"]}

    def publish(self, event: dict) -> None:
        """Record the moderator's updated version after collection or at closure."""
        require(bool(self.report) == ("report_sha256" in event), "missing_report_binding")
        if self.report:
            require(event["report_sha256"] != self.report_sha256, "report_unchanged")
            self.report_sha256 = event["report_sha256"]

    def answer(self, event: dict) -> None:
        require(self.question is not None, "no_question")
        decision = event["decision"]
        require(decision in {"continue", "redirect", "decline", "stop"}, "invalid_decision")
        if "limit" in event or "mode" in event:
            require(decision in {"continue", "redirect"}, "unapproved_change")
            require(event.get("limit", self.limit) >= self.count, "invalid_limit")
            self.limit = event.get("limit", self.limit)
            self.mode = event.get("mode", self.mode)
        if decision == "continue" and "protocol" in self.question:
            protocol = self.question["protocol"]
            if protocol not in self.protocols:
                self.protocols.append(protocol)
        disposition = event.get("on_decline")
        if disposition is not None:
            require(decision == "decline" and disposition in {"keep", "pause"}
                    and self.question["reason"] != "checkpoint", "invalid_decline")
        if decision == "decline" and (self.question["reason"] == "checkpoint"
                                      or disposition == "pause"):
            self.paused = True
        self.question = None
        self.instruction = event["instruction"]
        if decision == "stop":
            self.terminal = "cancelled"
            self.paused = False
        # Unmarked historical declines abandoned the turn, even for optional access.
        if decision != "continue" and disposition is None:
            self.turn = None
        if decision == "redirect":
            self.report_sha256 = None

    def apply(self, action: str, event: dict) -> None:
        """Enforce interruption precedence before accepting a turn or a result."""
        require(self.terminal is None, "discussion_closed")
        if action == "cancel":
            self.terminal = "cancelled"
            self.question = self.turn = None
            self.paused = False
            self.instruction = event["instruction"]
        elif action == "pause":
            self.paused = True
            self.instruction = event["instruction"]
        elif action == "resume":
            require(self.paused, "not_paused")
            self.paused = False
            self.instruction = event["instruction"]
        elif action == "set_mode":
            self.mode = event["mode"]
            self.instruction = event["instruction"]
        elif action == "answer":
            # Resolve the question independently of the hold. Only resume releases it.
            self.answer(event)
        elif action == "redirect":
            # A correction during a hold leaves any unanswered question pending.
            require(self.paused or self.question is None, "user_input_required")
            self.turn = None
            self.report_sha256 = None
            self.instruction = event["instruction"]
        else:
            require(not self.paused, "paused")
            require(self.question is None, "user_input_required")
            if action == "ask":
                require(event["reason"] in REASONS, "invalid_reason")
                self.question = {k: v for k, v in event.items() if k != "action"}
            elif action == "start":
                self.start(event)
            elif action in {"reply", "finish", "confirm_source"}:
                self.collect(action, event)
            elif action == "conclude":
                require(self.turn is None and self.completed > 0, "not_ready")
                self.publish(event)
                self.terminal = "concluded"
            else:
                raise ValueError("already_created")


def recover(events: list[dict], *, appending: bool = False) -> Session:
    """Reconstruct a session from its ordered history or raise a validation error."""
    require(isinstance(events, list) and bool(events), "missing_history")
    first = events[0]
    require(validate(first) == "create", "missing_order")
    session = Session(first["title"], first["participants"], first["mandate"],
                      first["mode"], first["limit"], first.get("protocols", []).copy(),
                      report=first.get("report"), continuity=first.get("continuity", False))
    # A concurrent or abandoned response cannot be a reviewed peer contribution.
    published: dict[str, str] = {}
    for event in events[1:]:
        action = validate(event)
        require(all(ref in published for ref in event.get("reply_to", [])),
                "unreviewed_contribution")
        if action == "reply" and event.get("review") == "initial":
            require(event["participant"] not in published.values(), "prior_review_required")
        if action == "finish" and session.turn:
            for who, outcome in session.turn.replies.items():
                if outcome == "submitted":
                    published[f"{session.turn.ref}/{who}"] = who
        session.apply(action, event)
        if (appending and event is events[-1] and action == "reply"
                and event.get("review") and event["participant"] not in published.values()):
            require(event["review"] == "initial", "initial_review_required")
    # Earlier orders included uninvited candidates. Preserve the log and keep
    # only the representatives actually assigned, without choosing among them.
    if len(session.participants) > MAX_PARTICIPANTS:
        assigned = {p for e in events if e["action"] == "start" for p in e["participants"]}
        if assigned:
            session.participants = [p for p in session.participants if p in assigned]
    return session


def unique_fields(pairs: list[tuple]) -> dict:
    require(len(dict(pairs)) == len(pairs), "duplicate_field")
    return dict(pairs)


def load(path: Path) -> dict:
    require(not path.parent.is_symlink() and not path.is_symlink(), "redirected_state")
    if not path.exists():
        return {}
    data = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_fields)
    require(isinstance(data, dict) and set(data) == {"schema_version", "discussions"}
            and type(data["schema_version"]) is int and data["schema_version"] == 1
            and isinstance(data["discussions"], dict), "invalid_state")
    for ref, events in data["discussions"].items():
        require(re.fullmatch(r"D[0-9]{3,}", ref) is not None, "invalid_ref")
        recover(events)
    return data["discussions"]


def save(path: Path, records: dict) -> None:
    data = {"schema_version": 1, "discussions": records}
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as file:
        temp = Path(file.name)
    try:
        temp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        os.replace(temp, path)
    finally:
        temp.unlink(missing_ok=True)


def read_report(docs: Path, ref: str, relative: str) -> tuple[str, str]:
    """Read the one local report without following links out of its discussion."""
    prefix = ref.lower()
    pattern = rf"discussions/{prefix}-[a-z0-9]+(?:-[a-z0-9]+)*/key-discussion\.md"
    require(re.fullmatch(pattern, relative) is not None, "invalid_report_path")
    path = docs / relative
    root = docs / "discussions"
    require(not any(p.is_symlink() for p in (root, path.parent, path)), "redirected_report")
    require(path.is_file(), "missing_report")
    for folder in root.glob(f"{prefix}-*"):
        if folder != path.parent and not folder.is_symlink():
            require(not (folder / path.name).is_file(), "ambiguous_report")
    raw = path.read_bytes()
    content = raw.decode("utf-8").replace("\r\n", "\n")
    header, sep, body = content.partition("\n---\n")
    lines = header.splitlines()
    require(header.startswith("---\n") and bool(sep) and bool(body.strip())
            and "doc_type: discussion" in lines and "key:" in lines
            and f"  id: key.discussion.{prefix}" in lines
            and "  kind: source_document" in lines, "invalid_report")
    return hashlib.sha256(raw).hexdigest(), body


def turn_text(folder: Path, turn: str) -> str:
    target = folder / "turns" / f"{turn.lower()}.md"
    require(not target.parent.is_symlink() and not target.is_symlink()
            and target.is_file() and target.stat().st_size > 0, "missing_turn_record")
    return target.read_text(encoding="utf-8")


def check_section(text: str, who: str) -> None:
    """Require a unique attributed section outside comments and fenced examples."""
    text = re.sub(r"<!--.*?(?:-->|\Z)", "", text, flags=re.DOTALL)
    text = re.sub(r"^ {0,3}(~{3,}|\x60{3,})[^\n]*\n.*?(?:^ {0,3}\1[ \t]*$|\Z)",
                  "", text, flags=re.MULTILINE | re.DOTALL)
    parts = re.split(r"^(#{1,2})[ \t]+", text, flags=re.MULTILINE)
    matches = [(level, part.partition("\n")[2])
               for level, part in zip(parts[1::2], parts[2::2])
               if part.partition("\n")[0].strip().lower() == who.lower()]
    require(len(matches) == 1 and matches[0][0] == "##" and bool(matches[0][1].strip()),
            "invalid_evidence")


def check_evidence(folder: Path, event: dict) -> None:
    path, _, anchor = event["evidence"].partition("#")
    turn, who = event["turn"], event["participant"]
    require(path.removeprefix("./") == f"turns/{turn.lower()}.md"
            and anchor.lower() == who.lower(), "invalid_evidence")
    check_section(turn_text(folder, turn), who)


def check_turn_record(folder: Path, body: str, turn: Turn) -> None:
    """Check the moderator's link after all results have been recorded."""
    log = f"turns/{turn.ref.lower()}.md"
    require(re.search(r"\]\(" + re.escape(log) + r"(?:#[^\s)]+)?\)", body) is not None,
            "missing_turn_link")
    text = turn_text(folder, turn.ref)
    for who, outcome in turn.replies.items():
        if outcome == "submitted":
            check_section(text, who)


def bind_report(docs: Path, ref: str, session: Optional[Session], event: dict) -> None:
    """Stamp file-derived digests under the state lock. Only speakers supply reply digests."""
    action = event["action"]
    if action not in {"create", "start", "reply", "finish", "conclude", "confirm_source"}:
        return
    if action != "reply":
        require("report_sha256" not in event, "reserved_digest")
    relative = event.get("report") or (session.report if session else None)
    if not relative:  # Legacy state-only callers.
        return
    digest, body = read_report(docs, ref, relative)
    if action == "confirm_source":
        # The moderator may already have drafted the synthesis after the last reply.
        if session and session.turn and len(session.turn.replies) < len(session.turn.participants):
            require(digest == session.report_sha256, "report_changed")
    elif action == "reply":
        require(session is not None and digest == session.report_sha256, "report_changed")
    elif action != "create":
        if action == "finish" and session and session.turn:
            require(len(session.turn.replies) == len(session.turn.participants), "missing_reply")
            require(digest != session.report_sha256, "report_unchanged")
            check_turn_record((docs / relative).parent, body, session.turn)
        event["report_sha256"] = digest


def speaker_status(speaker: Speaker, log: Journal, session: Session) -> dict:
    """Separate work saved locally, a return ready for collection, and official receipt."""
    profile = speaker.profile_digest()
    turn = session.turn
    active = turn is not None and speaker.who in turn.participants
    current = log.last if active and log.last and log.last.turn == turn.ref else None
    receipt = turn.replies.get(speaker.who) if active else None
    status = "assigned" if active else "idle"
    if current:
        require(current.profile_sha256 == profile, "profile_changed")
        require(current.report_sha256 == session.report_sha256, "report_mismatch")
        status = "ready" if current.stage == "ready" else "in_progress"
    if log.pending:
        status = "unindexed"
    if receipt:
        status = "received"
    changes = {}
    if active and receipt in {None, "submitted"}:
        changes = speaker.source_changes(turn.confirmed_sources.get(speaker.who, {}))
    return dict(status=status, receipt=receipt, step=log.step, profile_sha256=profile,
                source_changes=changes,
                last=log.last.summary(log.last_sha) if log.last else None,
                pending=log.pending.summary(log.pending_sha) if log.pending else None)


def check_speaker_event(folder: Path, session: Session, event: dict) -> None:
    if event["action"] == "start":
        for who in event["participants"]:
            speaker = Speaker(folder, who)
            speaker.profile_digest()
            require(not speaker.inspect().pending, "unindexed_reference")
    elif event["action"] == "finish":
        for who, outcome in session.turn.replies.items():
            if outcome == "submitted":
                speaker = Speaker(folder, who)
                status = speaker_status(speaker, speaker.inspect(), session)
                require(not status["source_changes"], "source_changed")
    elif event["action"] == "confirm_source" or event.get("result") == "submitted":
        speaker = Speaker(folder, event["participant"])
        status = speaker_status(speaker, speaker.inspect(), session)
        if event["action"] == "confirm_source":
            change = status["source_changes"].get(event["label"])
            require(change and change["current"] == event["source_sha256"], "source_changed")
            return
        require(not status["source_changes"], "source_changed")
        require(status["status"] == "ready", "speaker_not_ready")


def view(docs: Path, ref: str, events: list[dict], *, appending: bool = False) -> dict:
    session = recover(events, appending=appending)
    result = dict(ref=ref, revision=len(events), **session.project())
    if session.report and (session.continuity or result["missing"] or session.turn is None):
        try:
            digest, _ = read_report(docs, ref, session.report)
            if session.report_sha256 and (result["missing"] or session.turn is None):
                require(digest == session.report_sha256, "report_changed")
        except (OSError, ValueError) as error:
            result["dispatchable"] = []
            result["report_issue"] = (str(error) if type(error) is ValueError
                                      else "unreadable_report")
    if (session.continuity and session.turn
            and result.get("report_issue") in {None, "report_changed"}):
        statuses = {}
        for who in session.turn.participants:
            try:
                speaker = Speaker((docs / session.report).parent, who)
                statuses[who] = speaker_status(speaker, speaker.inspect(), session)
            except (OSError, ValueError) as error:
                issue = str(error) if type(error) is ValueError else "unreadable_participant"
                statuses[who] = dict(status="blocked", issue=issue)
        result["speakers"] = statuses
        result["dispatchable"] = [p for p in result["dispatchable"]
                                  if statuses[p]["status"] in {"assigned", "in_progress"}
                                  and not statuses[p]["source_changes"]]
    return result


def brief(state: dict) -> dict:
    """Summarize a read-only selection without history or personal checkpoint text."""
    speakers = state.get("speakers", {})
    ready = [who for who, item in speakers.items() if item["status"] == "ready"]
    issues = {}
    for who, item in speakers.items():
        if item.get("source_changes"):
            issues[who] = {"source_changed": list(item["source_changes"])}
        elif item["status"] in {"blocked", "unindexed"}:
            issues[who] = item.get("issue", item["status"])
    if state["terminal"]:
        action = "closed"
    elif state["paused"]:
        action = "user_resume"
    elif state["question"]:
        action = "user_answer"
    elif state.get("report_issue"):
        action = "moderator_check_report"
    elif issues:
        action = "moderator_check_panel"
    elif not state["turn"]:
        action = "moderator_plan" if state["count"] < state["limit"] else "moderator_review_limit"
    elif ready:
        action = "moderator_collect"
    elif state["missing"]:
        action = "panel_continue" if state["dispatchable"] else "moderator_check_panel"
    else:
        action = "moderator_synthesize"
    result = {key: state[key] for key in (
        "ref", "title", "execution", "turn", "question", "count", "completed", "limit",
        "missing", "dispatchable", "report_issue", "instruction") if key in state}
    if state["turn"]:
        result["turn"] = {k: state["turn"][k] for k in ("ref", "kind", "prompt", "replies")}
    return dict(result, ready=ready, issues=issues, next_action=action)


@contextmanager
def writing(path: Path) -> Iterator[None]:
    """Serialize short publications against moderation, including pause and receipt."""
    require(not path.parent.is_symlink(), "redirected_state")
    path.parent.mkdir(exist_ok=True)
    lock = path.with_name(".discussions.lock")
    if os.name == "posix":
        # Lock a stable inode across atomic state replacements. A killed worker
        # releases this lock without leaving a stale directory behind.
        import fcntl

        fd = os.open(path.parent, os.O_RDONLY)
        try:
            try:
                fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError as error:
                raise ValueError("busy") from error
            require(not lock.exists() and not lock.is_symlink(), "busy")
            yield
        finally:
            os.close(fd)
        return
    try:
        lock.mkdir()
    except FileExistsError as error:
        raise ValueError("busy") from error
    try:
        yield
    finally:
        lock.rmdir()


def panel_setup(event: dict) -> tuple[dict, list[dict]]:
    """Accept full setup on create while preserving the v1 event and profile ownership."""
    if not isinstance(event, dict) or "panels" not in event:
        return event, []
    require(event.get("action") == "create" and event.get("continuity") is True
            and "participants" not in event, "invalid_fields")
    event = event.copy()
    panels = event.pop("panels")
    require(isinstance(panels, list) and bool(panels), "invalid_participants")
    require(len(panels) <= MAX_PARTICIPANTS, "participant_limit")
    for panel in panels:
        require(isinstance(panel, dict) and {"id", "label", "persona"} <= panel.keys()
                <= {"id", "label", "persona", "sources", "knowledge"}, "invalid_fields")
    event["participants"] = [panel["id"] for panel in panels]
    return event, panels


def save_setup(path: Path, ref: str, records: dict, panels: list[dict]) -> None:
    """Stage the entire roster under the moderator lock before publishing the order."""
    docs = path.parent.parent
    folder = (docs / records[ref][0]["report"]).parent
    target = folder / "participants"
    require(not target.is_symlink() and not target.exists(), "existing_records")
    with tempfile.TemporaryDirectory(dir=folder) as temporary:
        stage = Path(temporary)
        for panel in panels:
            fields = panel.copy()
            member = Speaker(stage, fields.pop("id"))
            member.describe(profile_input(docs, ref, fields), 0)
        staged = stage / "participants"
        staged.rename(target)
        try:
            save(path, records)
        except OSError:
            target.rename(staged)
            raise


def update(path: Path, ref: str, revision: int, event: dict) -> dict:
    require(re.fullmatch(r"D[0-9]{3,}", ref) is not None, "invalid_ref")
    event, panels = panel_setup(event)
    action = validate(event)
    require(len(event.get("participants", [])) <= MAX_PARTICIPANTS, "participant_limit")
    with writing(path):
        records = load(path)
        previous = records.get(ref, [])
        require(revision == len(previous), "stale_revision")
        session = recover(previous) if previous else None
        if session and action in {"start", "reply"}:
            roster = session.participants
            require(len(roster) <= MAX_PARTICIPANTS, "participant_limit")
            require(set(event.get("participants", [])) <= set(roster), "unknown_participant")
        event = event.copy()
        # Stamp only fresh answers. Replaying the same v1 log must never reinterpret T01.
        if (action == "answer" and event["decision"] == "decline"
                and session and session.question and session.turn
                and session.question["reason"] != "checkpoint"
                and (session.paused or session.question["reason"] == "access"
                     or "protocol" in session.question)):
            event.setdefault("on_decline", "keep")
        bind_report(path.parent.parent, ref, session, event)
        records[ref] = previous + [event]
        result = view(path.parent.parent, ref, records[ref], appending=True)
        if session and session.report:
            folder = (path.parent.parent / session.report).parent
            if session.continuity and action in {"start", "reply", "confirm_source", "finish"}:
                check_speaker_event(folder, session, event)
            if action == "reply" and event["result"] == "submitted":
                check_evidence(folder, event)
        if panels:
            save_setup(path, ref, records, panels)
        else:
            save(path, records)
        return result


def check_pending(log: Journal, speaker: Speaker, events: list[dict]) -> None:
    """An unindexed file must belong to this speaker's original assignment."""
    require(log.pending is not None, "no_unindexed_reference")
    turns = [e for e in events if e["action"] == "start"]
    number = int(log.pending.turn[1:])
    require(1 <= number <= len(turns) and log.pending.turn == f"T{number:02d}", "wrong_turn")
    prior = turns[number - 1]
    require(speaker.who in prior["participants"], "unknown_participant")
    require(log.pending.report_sha256 == prior["report_sha256"], "report_mismatch")
    require(log.pending.profile_sha256 == speaker.profile_digest(), "profile_changed")


def speaker_command(args: argparse.Namespace, events: list[dict],
                    data: Optional[dict] = None) -> dict:
    session = recover(events)
    require(session.continuity, "continuity_disabled")
    require(args.who in session.participants, "unknown_participant")
    digest, _ = read_report(args.docs, args.ref, session.report)
    speaker = Speaker((args.docs / session.report).parent, args.who)
    if args.command != "handoff":
        require(not session.terminal, "discussion_closed")
        require(not session.paused, "paused")
        require(not session.question, "user_input_required")
        require(not session.report_sha256 or digest == session.report_sha256, "report_changed")
    if args.command == "profile":
        require(not session.turn, "turn_in_progress")
        require(isinstance(data, dict), "invalid_fields")
        speaker.describe(profile_input(args.docs, args.ref, data), session.count)
    log = speaker.inspect()
    if args.command == "checkpoint":
        turn = session.turn
        require(turn is not None and args.turn == turn.ref, "wrong_turn")
        require(args.who in turn.participants, "unknown_participant")
        require(args.who not in turn.replies, "duplicate_reply")
        require(isinstance(data, dict), "invalid_fields")
        require(not speaker.source_changes(turn.confirmed_sources.get(args.who, {})),
                "source_changed")
        speaker.checkpoint(log, turn.ref, args.step, digest, data)
        log = speaker.inspect()
    if args.command == "reconcile":
        check_pending(log, speaker, events)
        speaker.reconcile(log, args.sha256)
        log = speaker.inspect()
    status = speaker_status(speaker, log, session)
    state = session.project()
    if state["missing"] and digest != session.report_sha256:
        status.update(status="blocked", issue="report_changed")
    last_receipt = next(({k: e[k] for k in ("turn", "result", "evidence")}
                         for e in reversed(events)
                         if e["action"] == "reply" and e["participant"] == args.who), None)
    return dict(status, ref=args.ref, participant=args.who, execution=state["execution"],
                last_receipt=last_receipt,
                turn=session.turn.ref if session.turn else None,
                folder=speaker.root.relative_to(args.docs).as_posix(),
                can_work=(args.who in state["dispatchable"]
                          and not status["source_changes"]
                          and status["status"] in {"assigned", "in_progress"}))


def run(args: argparse.Namespace) -> dict:
    path = args.docs / "state" / "discussions.json"
    if args.command == "apply":
        event = json.load(sys.stdin, object_pairs_hook=unique_fields)
        return update(path, args.ref, args.revision, event)
    if args.command in {"profile", "checkpoint", "reconcile"}:
        require(path.is_file(), "unknown_discussion")
        data = (json.load(sys.stdin, object_pairs_hook=unique_fields)
                if args.command != "reconcile" else None)
        with writing(path):
            records = load(path)
            require(args.ref in records, "unknown_discussion")
            return speaker_command(args, records[args.ref], data)
    records = load(path)
    if args.command == "list":
        return {"discussions": [view(args.docs, ref, events) for ref, events in records.items()]}
    require(args.ref in records, "unknown_discussion")
    events = records[args.ref]
    if args.command == "handoff":
        return speaker_command(args, events)
    state = view(args.docs, args.ref, events)
    return brief(state) if args.brief else dict(state, history=events)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--docs", type=Path, required=True, help="Resolved document root")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list")
    show = sub.add_parser("show")
    show.add_argument("ref")
    show.add_argument("--brief", action="store_true", help="Summarize outstanding work")
    for command in ("profile", "checkpoint", "handoff", "reconcile"):
        speaker = sub.add_parser(command)
        speaker.add_argument("ref")
        speaker.add_argument("who")
        if command == "checkpoint":
            speaker.add_argument("turn")
            speaker.add_argument("--step", required=True, type=int)
        if command == "reconcile":
            speaker.add_argument("--sha256", required=True)
    write = sub.add_parser("apply", help="Read a single moderator event from stdin")
    write.add_argument("ref")
    write.add_argument("--revision", required=True, type=int)
    args = parser.parse_args()
    diagnostics = []
    try:
        result = run(args)
    except (OSError, ValueError, RecursionError) as error:
        result = {}
        code = str(error) if type(error) is ValueError else "unreadable_input_or_state"
        diagnostics.append({"severity": "error", "code": code})
    print(json.dumps({"schema_version": 1, "status": "fail" if diagnostics else "pass",
                      "diagnostics": diagnostics, "summary": {"errors": len(diagnostics),
                      "warnings": 0}, "result": result}, ensure_ascii=False))
    return int(bool(diagnostics))


if __name__ == "__main__":
    sys.exit(main())
