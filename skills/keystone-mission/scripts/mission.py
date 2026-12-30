#!/usr/bin/env python3
# keystone: id=key.code.mission.records kind=output_artifact artifact_kind=code locator.symbol=main produced_from=key.work.r035-b.w01.order governed_by=key.standard.skill.mission
"""Manage one readable Markdown source per Mission, without modifying Work State."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import tempfile
from contextlib import contextmanager
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Iterator, Optional, Sequence, Tuple

SLUG = r"[a-z0-9]+(?:-[a-z0-9]+)*"
DIRECTORY = re.compile(rf"(m[0-9]{{3}})-({SLUG})")
REFERENCE = re.compile(
    r"R[0-9]{3,}(?:-(?:[A-Z]+|[a-z]))?(?:/(?:[Ww][0-9]{2,}|S[0-9]{2,}(?:-[A-Z]+)?))?"
)
HEADER = re.compile(r"^## ([0-9]{4}-[0-9]{2}-[0-9]{2}) · ([a-z]+)$", re.MULTILINE)
INDEX = "00_key-index.md"
MARKER = "---\ndoc_type: mission_index\nkey:\n  id: key.mission.index\n---\n"
TRANSITIONS = {
    "create": {None: "draft"},
    "confirm": {"draft": "confirmed"},
    "review": {"confirmed": "review"},
    "accept": {"review": "accepted"},
    "return": {"review": "confirmed"},
    "revise": {s: "draft" for s in ("draft", "confirmed", "review", "accepted")},
    "links": {"draft": "draft", "confirmed": "confirmed"},
    "note": {"draft": "draft", "confirmed": "confirmed"},
}


class Invalid(ValueError):
    """A recoverable input, source or state conflict."""

    def __init__(self, code: str, detail: str) -> None:
        super().__init__(detail)
        self.code = code


def require(ok: bool, code: str, detail: str) -> None:
    if not ok:
        raise Invalid(code, detail)


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def clean(text: str, *, single: bool = False) -> str:
    value = text.strip()
    require(bool(value) and not re.search(r"[\x00-\x08\x0b-\x1f\x7f]", value),
            "invalid_text", "Provide non-empty Markdown without control characters.")
    require(not re.search(r"^#{1,2}(?:\s|$)", value, re.M),
            "reserved_heading", "Use heading level three or deeper inside an entry.")
    if single:
        require(len(value.splitlines()) == 1, "invalid_text", "Expected a single line.")
    return value


def references(items: Sequence[str]) -> Tuple[str, ...]:
    require(len(items) == len(set(items)), "duplicate_ref", "Repeated work reference.")
    for item in items:
        require(REFERENCE.fullmatch(item) is not None, "invalid_ref", item)
    return tuple(items)


@dataclass(frozen=True)
class Entry:
    day: str
    action: str
    text: str


@dataclass(frozen=True)
class Mission:
    key: str
    title: str
    folder: str
    entries: Tuple[Entry, ...]
    state: str
    refs: Tuple[str, ...]
    revision: int
    raw: bytes

    def summary(self) -> dict:
        return dict(id=self.key, title=self.title, state=self.state, revision=self.revision,
                    refs=self.refs, path=f"missions/{self.folder}/key-mission.md",
                    digest=digest(self.raw))

    def describe(self, history: bool) -> dict:
        events = []
        for entry in self.entries:
            events.append(vars(entry))
            if not history and entry.action in ("create", "revise"):
                break
        return dict(self.summary(), entries=events)


def prefix(key: str, created: str) -> str:
    return (f'---\ndoc_type: mission\ncreated_at: "{created}"\n'
            f'key:\n  id: key.mission.{key.lower()}\n---\n\n# {key} · ')


def parse(folder: str, raw: bytes) -> Mission:
    """Validate identities and replay the history from oldest entry to newest."""
    key = folder[:4].upper()
    text = raw.decode("utf-8")
    headers = list(HEADER.finditer(text))
    require(bool(headers), "malformed_record", folder)
    opening = prefix(key, headers[-1][1])
    require(text.startswith(opening), "identity_mismatch", folder)
    title = clean(text[len(opening):headers[0].start()], single=True)
    state = None
    refs = ()
    revision = 0
    entries = []
    end = len(text)
    for header in reversed(headers):
        day, action = header.groups()
        try:
            date.fromisoformat(day)
        except ValueError as exc:
            raise Invalid("invalid_date", day) from exc
        body = clean(text[header.end():end])
        end = header.start()
        choices = TRANSITIONS.get(action, {})
        require(state in choices, "invalid_transition", f"{state} -> {action}")
        state = choices[state]
        if action in ("create", "revise"):
            revision += 1
            refs = ()
        elif action == "links":
            refs = () if body == "[]" else references(body.split())
        entries.append(Entry(day, action, body))
    return Mission(key, title, folder, tuple(reversed(entries)), state, refs, revision, raw)


def update(folder: str, title: str, action: str, body: str,
           current: Optional[Mission] = None) -> Mission:
    day = date.today().isoformat()
    key = folder[:4].upper()
    if current:
        opening = prefix(key, current.entries[-1].day)
        header, history = current.raw.decode("utf-8").split("\n## ", 1)
        require(header.startswith(opening), "malformed_record", folder)
        history = "\n## " + history
    else:
        header = prefix(key, day) + clean(title, single=True) + "\n"
        history = ""
    entry = f"\n## {day} · {action}\n\n{clean(body)}\n"
    return parse(folder, (header + entry + history).encode("utf-8"))


def index_row(record: Mission) -> str:
    title = re.sub(r"([\\\[\]<>])", r"\\\1", record.title)
    return f"- [{record.key} · {title}]({record.folder}/key-mission.md)"


def index_bytes(records: Sequence[Mission]) -> bytes:
    result = [MARKER, "# Missions", ""]
    result.extend(index_row(m) for m in sorted(records, key=lambda m: m.key))
    return ("\n".join(result).rstrip() + "\n").encode("utf-8")


def safe_file(path: Path) -> Optional[bytes]:
    require(not path.is_symlink(), "unsafe_path", str(path))
    if not path.exists():
        return None
    require(path.is_file(), "unsafe_path", str(path))
    return path.read_bytes()


def read_records(root: Path, key: Optional[str] = None) -> dict[str, Mission]:
    result = {}
    if not root.exists():
        return result
    for folder in sorted(root.iterdir()):
        if key is not None and folder.name[:4].upper() != key:
            continue
        if not re.match(r"^m[0-9]", folder.name, re.I):
            continue
        require(bool(DIRECTORY.fullmatch(folder.name)) and folder.name[:4] != "m000",
                "invalid_directory", folder.name)
        require(not folder.is_symlink() and folder.is_dir(), "unsafe_path", folder.name)
        raw = safe_file(folder / "key-mission.md")
        require(raw is not None, "missing_record", folder.name)
        item = parse(folder.name, raw)
        require(item.key not in result, "duplicate_id", item.key)
        result[item.key] = item
    return result


def replace(path: Path, data: bytes, previous: Optional[bytes]) -> None:
    """Publish a full file after checking the current source against the read baseline."""
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as stream:
        tmp = Path(stream.name)
        try:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        except OSError:
            tmp.unlink(missing_ok=True)
            raise
    try:
        require(safe_file(path) == previous, "stale_source", str(path))
        if previous is None:
            os.link(tmp, path)
        else:
            tmp.chmod(path.stat().st_mode & 0o777)
            os.replace(tmp, path)
    finally:
        tmp.unlink(missing_ok=True)


@contextmanager
def writer(root: Path) -> Iterator[None]:
    root.mkdir(exist_ok=True)
    lock = root / ".mission-write"
    try:
        lock.mkdir()
    except FileExistsError as exc:
        raise Invalid("writer_busy", str(lock)) from exc
    try:
        yield
    finally:
        lock.rmdir()


def lookup(records: dict[str, Mission], key: str) -> Mission:
    require(key in records, "unknown_mission", key)
    return records[key]


def save(args: argparse.Namespace, root: Path, body: str) -> dict:
    with writer(root):
        records = read_records(root)
        index = root / INDEX
        old = safe_file(index)
        if old is not None:
            require(old.startswith(MARKER.encode()), "foreign_index", str(index))
            indexed = set(re.findall(r"^- \[(M[0-9]{3}) · ", old.decode("utf-8"), re.M))
            require(indexed <= records.keys(), "missing_record", "Reconcile missing sources.")
        if args.action == "reindex":
            replace(index, index_bytes(list(records.values())), old)
            return dict(count=len(records))
        if args.action == "create":
            number = max((int(key[1:]) for key in records), default=0) + 1
            require(number <= 999, "id_exhausted", "M999")
            folder = f"m{number:03d}-{args.slug}"
            item = update(folder, args.title, args.action, body)
            previous = None
        else:
            current = lookup(records, args.id)
            require(digest(current.raw) == args.expected, "stale_source", current.key)
            item = update(current.folder, current.title, args.action, body, current)
            previous = current.raw

        target = root / item.folder / "key-mission.md"
        if previous is None:
            target.parent.mkdir()
        try:
            replace(target, item.raw, previous)
        except (OSError, Invalid):
            if previous is None and not any(target.parent.iterdir()):
                target.parent.rmdir()
            raise
        records[item.key] = item
        new_index = index_bytes(list(records.values()))
        if new_index != old:
            try:
                replace(index, new_index, old)
            except (OSError, Invalid) as exc:
                raise Invalid("index_write_failed",
                              f"{item.key} saved at {target}. Reindex before retrying.") from exc
        return item.summary()


def execute(args: argparse.Namespace) -> dict:
    docs = Path(args.docs)
    require(docs.is_dir(), "missing_docs", str(docs))
    root = docs.resolve() / "missions"
    require(not root.is_symlink() and (not root.exists() or root.is_dir()),
            "unsafe_path", str(root))
    if args.action == "show":
        item = lookup(read_records(root, args.id), args.id)
        index = safe_file(root / INDEX) or b""
        rows = [line for line in index.splitlines() if line.startswith(f"- [{item.key} ".encode())]
        ready = index.startswith(MARKER.encode()) and rows == [index_row(item).encode()]
        return dict(item.describe(args.history), index_current=ready)
    if args.action == "list":
        records = read_records(root)
        old = safe_file(root / INDEX)
        ready = (not records and old is None) or old == index_bytes(list(records.values()))
        term = args.query.casefold()
        items = [m.summary() for m in records.values()
                 if term in f"{m.key} {m.title}".casefold()]
        return dict(missions=items, index_current=ready)
    if args.action == "create":
        require(bool(re.fullmatch(SLUG, args.slug)), "invalid_slug", args.slug)
        clean(args.title, single=True)
    if args.action in ("accept", "confirm"):
        body = clean(args.decision, single=True)
    elif args.action == "links":
        body = "[]" if args.clear else " ".join(references(args.ref))
    elif args.action == "reindex":
        body = ""
    else:
        require(not sys.stdin.isatty(), "missing_input", "Supply Markdown on stdin.")
        body = clean(sys.stdin.read())
        if args.action == "revise":
            body = f"> {clean(args.reason, single=True)}\n\n{body}"
    return save(args, root, body)


def parser() -> argparse.ArgumentParser:
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--docs", required=True, help="Resolved document root")
    sub = cli.add_subparsers(dest="action", required=True)
    sub.add_parser("list").add_argument("--query", default="")
    show = sub.add_parser("show")
    show.add_argument("id", type=str.upper)
    show.add_argument("--history", action="store_true")
    sub.add_parser("reindex")
    create = sub.add_parser("create", help="Save a draft from Markdown on stdin")
    create.add_argument("--title", required=True)
    create.add_argument("--slug", required=True)
    for action in TRANSITIONS:
        if action == "create":
            continue
        command = sub.add_parser(action)
        command.add_argument("id", type=str.upper)
        command.add_argument("--expected", required=True, help="Digest returned by show")
        if action == "links":
            group = command.add_mutually_exclusive_group(required=True)
            group.add_argument("--ref", action="append")
            group.add_argument("--clear", action="store_true")
        elif action in ("accept", "confirm"):
            command.add_argument("--decision", required=True)
        elif action == "revise":
            command.add_argument("--reason", required=True)
    return cli


def main() -> int:
    args = parser().parse_args()
    diagnostics = []
    result = {}
    try:
        result = execute(args)
    except (Invalid, OSError, UnicodeError) as exc:
        code = exc.code if isinstance(exc, Invalid) else "source_error"
        diagnostics.append(dict(code=code, message=str(exc)))
    print(json.dumps(dict(schema_version=1, status="fail" if diagnostics else "pass",
                          diagnostics=diagnostics, summary=dict(errors=len(diagnostics)),
                          result=result), ensure_ascii=False))
    return int(bool(diagnostics))


if __name__ == "__main__":
    sys.exit(main())
