# keystone: id=key.artifact.r034.participants kind=output_artifact artifact_kind=code produced_from=key.work.r034.w01.order governed_by=key.standard.skill.discuss
"""Panelist Markdown records. Only the moderator's event log acknowledges a reply."""
from __future__ import annotations

import hashlib
import os
import re
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Optional


def check(condition: bool, code: str) -> None:
    if not condition:
        raise ValueError(code)


def digest(content: bytes) -> str:
    return hashlib.sha256(content).hexdigest()


def folder_name(who: str) -> str:
    check(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]*", who) is not None,
          "invalid_participant_id")
    return who.lower()


def validate_roster(roster: list[str]) -> None:
    check(len({folder_name(who) for who in roster}) == len(roster), "duplicate_participant")


def validate_fields(data: dict, required: set[str], optional: set[str]) -> None:
    check(isinstance(data, dict) and required <= data.keys() <= required | optional,
          "invalid_fields")
    check(all(isinstance(v, str) and v.strip() for v in data.values()), "invalid_text")


def publish(path: Path, text: str, *, replace: bool = False) -> None:
    """Publish a complete file. An immutable reference may never replace another file."""
    # Never expose a temporary file as a reference, even on process termination.
    staging = path.parent.parent if path.parent.name == "references" else path.parent
    with tempfile.NamedTemporaryFile(dir=staging, delete=False) as output:
        temp = Path(output.name)
    try:
        temp.write_text(text, encoding="utf-8")
        if replace:
            os.replace(temp, path)
        else:
            os.link(temp, path)
    finally:
        temp.unlink(missing_ok=True)


def read_bytes(path: Path) -> bytes:
    check(not path.is_symlink() and path.is_file(), "invalid_participant_file")
    return path.read_bytes()


def source_digest(docs: Path, ref: str, label: str, relative: str) -> str:
    """Apply identical scope and identity checks on assignment and recovery."""
    check(isinstance(relative, str) and re.fullmatch(r"[\w./-]+\.md", relative) is not None,
          "invalid_source")
    parts = relative.split("/")
    check(not {"", ".", ".."}.intersection(parts), "invalid_source")
    if re.fullmatch(r"D[0-9]{3,}", label):
        check(label != ref and re.fullmatch(
            rf"discussions/{label.lower()}-[a-z0-9-]+/key-discussion\.md", relative
        ) is not None, "invalid_source")
    elif re.fullmatch(r"기준서\(\w[\w .·-]*\)", label):
        check(parts[0] == "standards", "invalid_source")
        if label in {"기준서(전체)", "기준서(전체 정독)"}:
            check(relative == "standards/00_key-index.md", "invalid_source")
    else:
        check(parts[0] == "works", "invalid_source")
        if re.fullmatch(r"R[0-9]{3,}(?:-[A-Z]+)?(?:/[\w.-]+)?", label):
            local = label.split("/")[0]
            parent = local.split("-")[0]
            check(parts[1].split("-")[0].upper() == parent, "invalid_source")
            if local != parent:
                check(len(parts) > 3 and parts[2].upper() == local, "invalid_source")
        else:
            check(re.fullmatch(r"key\.work\.[\w.-]+", label) is not None, "invalid_source")
    path = docs
    for part in parts:
        path = path / part
        check(not path.is_symlink(), "invalid_source")
    check(path.is_file(), "invalid_source")
    raw = path.read_bytes()
    check(bool(raw.strip()), "invalid_source")
    if label.startswith(("D", "key.work.")):
        expected = f"key.discussion.{label.lower()}" if label.startswith("D") else label
        header, separator, _ = raw.decode("utf-8").replace("\r\n", "\n").partition("\n---\n")
        check(header.startswith("---\n") and bool(separator)
              and f"  id: {expected}" in header.splitlines(), "invalid_source")
    return digest(raw)


def assigned_source(docs: Path, ref: str, label: str, relative: str) -> str:
    """Pin a local entry document. Assignment does not imply the panelist has read it."""
    sha = source_digest(docs, ref, label, relative)
    return f"- 배정 [{label}](../../../../{relative}) · SHA-256 {sha}"


def profile_input(docs: Path, ref: str, data: dict) -> dict:
    """Translate structured source assignments to durable, append-only Markdown."""
    if "sources" not in data:
        return data
    fields = data.copy()
    sources = fields.pop("sources")
    check(isinstance(sources, dict) and bool(sources), "invalid_source")
    rows = [assigned_source(docs, ref, label, path) for label, path in sources.items()]
    if "knowledge" in fields:
        note = fields["knowledge"]
        check(isinstance(note, str) and bool(note.strip()), "invalid_text")
        rows.extend(("", note))
    fields["knowledge"] = "\n".join(rows)
    return fields


@dataclass(frozen=True)
class Entry:
    turn: str
    step: int
    stage: str
    note: str
    next: str
    report_sha256: str
    profile_sha256: str

    @property
    def filename(self) -> str:
        return f"{self.turn.lower()}-{self.step:04d}.md"

    def render(self, who: str, details: str, label: str = "패널") -> str:
        return (f"# {who} · {self.turn} · {self.step} · {self.stage}\n\n"
                f"- 기록 · {self.note}\n- 다음 · {self.next}\n"
                f"- [논의서](../../../key-discussion.md) SHA-256 {self.report_sha256}\n"
                f"- [{label}](../key-participant.md) SHA-256 {self.profile_sha256}\n\n"
                f"{details}\n")

    @classmethod
    def parse(cls, who: str, name: str, raw: bytes) -> Entry:
        parts = raw.decode("utf-8").split("\n\n", 2)
        check(len(parts) == 3 and bool(parts[2].strip()), "invalid_checkpoint")
        title, fields, details = parts
        match = re.fullmatch(r"# .+ · (T[0-9]{2,}) · ([0-9]+) · (started|progress|ready)", title)
        rows = fields.split("\n")
        check(match is not None and len(rows) == 4, "invalid_checkpoint")
        note, following = (row.partition(" · ")[2] for row in rows[:2])
        report, profile = (row.rpartition(" ")[2] for row in rows[2:])
        check(bool(note.strip() and following.strip())
              and all(re.fullmatch("[0-9a-f]{64}", value) for value in (report, profile)),
              "invalid_checkpoint")
        entry = cls(match[1], int(match[2]), match[3], note, following, report, profile)
        label = "화자" if rows[3].startswith("- [화자]") else "패널"
        check(entry.filename == name and entry.render(who, details[:-1], label).encode() == raw,
              "invalid_checkpoint")
        return entry

    def summary(self, sha: str) -> dict:
        return dict(turn=self.turn, step=self.step, stage=self.stage, note=self.note,
                    next=self.next, reference=f"references/{self.filename}", sha256=sha)

    def index(self, sha: str) -> str:
        return (f"\n## {self.turn} · {self.step} · {self.stage}\n\n{self.note}\n\n"
                f"다음 · {self.next}\n\n[근거](references/{self.filename}) · SHA-256 {sha}\n")


def check_stage(previous: Optional[Entry], item: Entry) -> None:
    check(item.step == (previous.step + 1 if previous else 1), "stale_step")
    if previous and item.turn == previous.turn:
        check(previous.stage != "ready", "already_ready")
        check(item.stage in {"progress", "ready"}, "invalid_stage")
        check(previous.report_sha256 == item.report_sha256, "report_mismatch")
        check(previous.profile_sha256 == item.profile_sha256, "profile_changed")
    else:
        check(item.stage == "started", "invalid_stage")
        if previous:
            check(int(item.turn[1:]) > int(previous.turn[1:]), "wrong_turn")


@dataclass(frozen=True)
class Journal:
    """An unindexed final reference is tentative until explicitly reconciled."""
    text: str
    last: Optional[Entry] = None
    last_sha: str = ""
    pending: Optional[Entry] = None
    pending_sha: str = ""

    @property
    def step(self) -> int:
        return self.last.step if self.last else 0


class Speaker:
    def __init__(self, folder: Path, who: str) -> None:
        self.who = who
        self.folder = folder
        base = folder / "participants"
        self.root = base / folder_name(who)
        self.profile = self.root / "key-participant.md"
        self.progress = self.root / "key-progress.md"
        self.refs = self.root / "references"
        for path in (base, self.root, self.refs, self.profile, self.progress):
            check(not path.is_symlink(), "redirected_participant")
        self.header = (f"# {who} · 작업 기록\n\n[패널](key-participant.md) · "
                       "[공동 논의서](../../key-discussion.md)\n")
        self.legacy_header = self.header.replace("[패널]", "[화자]")

    def profile_digest(self) -> str:
        check(self.profile.is_file(), "missing_profile")
        content = read_bytes(self.profile)
        check(content.startswith(f"# {self.who} · ".encode()), "invalid_profile")
        return digest(content)

    def source_changes(self, confirmed: dict[str, str]) -> dict:
        """Compare the latest assignment per label without rewriting historical pins."""
        docs = self.folder.parent.parent
        ref = self.folder.name.split("-")[0].upper()
        pins = {}
        for section in read_bytes(self.profile).decode().split("\n## ")[1:]:
            if not section.startswith("지식 · "):
                continue
            for line in section.splitlines():
                if not line.startswith("- 배정 ["):
                    continue
                match = re.fullmatch(r"- 배정 \[([^\]\n]+)\]\((?:\.\./){4}([^)]+)\)"
                                     r" · SHA-256 ([a-f0-9]{64})", line)
                check(match is not None, "invalid_source")
                label, relative, pinned = match.groups()
                pins[label] = (relative, pinned)
        changes = {}
        for label, (relative, pinned) in pins.items():
            try:
                actual = source_digest(docs, ref, label, relative)
            except (OSError, ValueError):
                actual = None
            if actual != confirmed.get(label, pinned):
                changes[label] = dict(pinned=pinned, current=actual)
        return changes

    def describe(self, data: dict, count: int) -> None:
        """Set the persona once. Later additions preserve all earlier assignments."""
        existing = self.profile.exists()
        required = {"previous_sha256"} if existing else {"persona"}
        optional = {"knowledge", "experience"}
        if not existing:
            optional.add("label")
        validate_fields(data, required, optional)
        if existing:
            check(len(data) > 1, "invalid_fields")
            check(self.profile_digest() == data["previous_sha256"], "profile_changed")
            check(not self.inspect().pending, "unindexed_reference")
            text = read_bytes(self.profile).decode()
        else:
            check(not self.refs.exists() or not any(self.refs.iterdir()), "existing_records")
            check(not self.progress.exists() or read_bytes(self.progress) in
                  {self.header.encode(), self.legacy_header.encode()}, "existing_records")
            title = f"# {self.who} · 패널"
            if "label" in data:
                check(re.fullmatch(r"[\w-]+", data["label"]) is not None, "invalid_panel_label")
                title += " · " + data["label"]
            text = (f"{title}\n\n[공동 논의서](../../key-discussion.md) · "
                    f"[작업 기록](key-progress.md)\n\n## 사람\n\n{data['persona']}\n")
        for field, label in (("knowledge", "지식"), ("experience", "논의 경험")):
            if field in data:
                text += f"\n## {label} · T{count + 1:02d} 전\n\n{data[field]}\n"
        self.root.mkdir(parents=True, exist_ok=True)
        self.refs.mkdir(exist_ok=True)
        if not self.progress.exists():
            publish(self.progress, self.header)
        publish(self.profile, text, replace=existing)

    def inspect(self) -> Journal:
        """Verify the ordered Markdown index against immutable panelist references."""
        check(self.refs.is_dir() and self.progress.is_file(), "missing_progress")
        raw = read_bytes(self.progress).decode()
        header = self.legacy_header if raw.startswith(self.legacy_header) else self.header
        check(raw.startswith(header), "invalid_progress")
        files = []
        for path in self.refs.iterdir():
            match = re.fullmatch(r"t[0-9]{2,}-([0-9]{4,})\.md", path.name)
            check(match is not None, "unexpected_reference")
            files.append((int(match[1]), path))
        offset = len(header)
        last, sha = None, ""
        for number, path in sorted(files):
            content = read_bytes(path)
            current_sha = digest(content)
            if offset < len(raw):
                marker = f"[근거](references/{path.name}) · SHA-256 {current_sha}\n"
                check(raw.find(marker, offset) >= 0, "reference_changed")
            entry = Entry.parse(self.who, path.name, content)
            check_stage(last, entry)
            if offset == len(raw):
                check(number == len(files), "invalid_progress")
                return Journal(raw, last, sha, entry, current_sha)
            section = entry.index(current_sha)
            check(raw.startswith(section, offset), "reference_changed")
            offset += len(section)
            last, sha = entry, current_sha
        check(offset == len(raw), "missing_reference")
        return Journal(raw, last, sha)

    def checkpoint(self, log: Journal, turn: str, step: int, report: str, data: dict) -> None:
        validate_fields(data, {"stage", "report_sha256", "note", "next", "details"}, set())
        check(data["report_sha256"] == report, "report_mismatch")
        check(not log.pending, "unindexed_reference")
        check(all(not re.search(r"[\r\n]", data[k]) for k in ("note", "next")), "invalid_text")
        item = Entry(turn, step, data["stage"], data["note"], data["next"],
                     report, self.profile_digest())
        check_stage(log.last, item)
        content = item.render(self.who, data["details"])
        publish(self.refs / item.filename, content)
        publish(self.progress, log.text + item.index(digest(content.encode())), replace=True)

    def reconcile(self, log: Journal, sha: str) -> None:
        check(log.pending is not None, "no_unindexed_reference")
        check(log.pending_sha == sha, "reference_changed")
        publish(self.progress, log.text + log.pending.index(sha), replace=True)
