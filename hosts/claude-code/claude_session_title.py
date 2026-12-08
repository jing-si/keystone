"""Name a Claude Code session when its user assigns one selectable Keystone Round."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import sys
from typing import Any, Optional

# Claude runs the installed script with isolated Python. Import only packaged modules.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from round_selection import round_source, selectable_rounds
from work_state_runtime import evaluate_repository


READER = re.compile(r"^/keystone-reader(?:\s+|$)", re.I)
REF = re.compile(r"(?<![\w/-])R[0-9]{3,}(?:-[A-Z]+)?(?![a-zA-Z0-9_/-])", re.I | re.ASCII)
# Match a commitment, leaving questions, negations and quoted examples untouched.
KO_ACTION = re.compile(
    r"(?:진행|시작|계속|재개|착수|전환|수행)"
    r"(?:하죠|하시죠|합시다|하자|하겠습니다|할게요|해\s*줘요?|해\s*주세요|하세요|합니다)?[.!]?\s*$"
)
EN_ACTION = re.compile(r"^(?:please\s+)?(?:start|resume|continue|switch to|work on|proceed with)\s+", re.I)


def topic_label(text: str) -> str:
    """Keep whole words within the five-character budget where possible."""
    words = re.findall(r"[^\W_]+", text, re.UNICODE)
    label = ""
    for word in words:
        if len(label + word) > 5:
            return label or word[:5]
        label += word
    return label


def assignment(prompt: str, waiting: bool) -> Optional[tuple[str, str]]:
    prompt = READER.sub("", prompt, count=1).strip()
    refs = list(REF.finditer(prompt))
    if len(refs) != 1 or "\n" in prompt or "?" in prompt or "？" in prompt:
        return None
    match = refs[0]
    ref = match.group().upper()
    before = prompt[:match.start()].strip()
    after = prompt[match.end():].strip()
    if waiting and not before and not after:
        return ref, ""
    if EN_ACTION.fullmatch(before + " "):
        topic = re.sub(r"^(?:on|for)\s+", "", after, flags=re.I)
        return ref, topic
    action = KO_ACTION.search(after)
    if action and re.fullmatch(r"(?:(?:그럼|그러면|이제|좋아요)[,.!]?\s*)*", before):
        topic = re.sub(r"^(?:으로|에서|부터|을|를|로)(?:\s+|$)", "", after[:action.start()]).strip()
        topic = re.sub(r"(?:^|\s+)(?:라운드|작업)(?:을|를|으로|부터)?\s*$", "", topic)
        if re.search(r"말고|제외|대신|[“”`\"]", topic):
            return None
        if re.search(r"(?:검토|조회|확인|조사|비교|상태|진행\s*상황)(?:을|를|만)?$", topic):
            return None
        return ref, topic
    return None


def handle(payload: dict, document_root: str) -> dict:
    if payload.get("hook_event_name") != "UserPromptSubmit":
        return {}
    prompt, session, cwd = (payload.get(key) for key in ("prompt", "session_id", "cwd"))
    if not all(isinstance(value, str) and value.strip() for value in (prompt, session, cwd)):
        return {}
    prompt = prompt.strip()
    # Keep the one-turn Reader choice separate across sessions and projects.
    cwd = Path(cwd).resolve()
    root = next((p for p in (cwd, *cwd.parents) if (p / document_root / "works").is_dir()), None)
    if root is None:
        return {}
    config = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude")
    key = hashlib.sha256((str(root) + "\0" + session).encode()).hexdigest()
    pending = config / "cache/keystone/round-selection" / key
    waiting = pending.is_file()
    if prompt.lower() == "/keystone-reader":
        pending.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        pending.touch(mode=0o600)
        return {}
    if waiting:
        pending.unlink(missing_ok=True)
    if payload.get("session_title"):
        return {}
    choice = assignment(prompt, waiting)
    if choice is None:
        return {}
    ref, topic = choice
    result = evaluate_repository(root, document_root)
    if result["status"] != "pass":
        return {}
    for entry in selectable_rounds(result["state"]):
        if entry["round_ref"].upper() == ref:
            if not topic:
                topic = round_source(root, entry)[0]
            label = topic_label(topic)
            if label and topic != entry["round_ref"]:
                return {"hookSpecificOutput": {"hookEventName": "UserPromptSubmit",
                                               "sessionTitle": f"{entry['round_ref']}:{label}"}}
    return {}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--document-root", default="00_docs")
    args = parser.parse_args()
    try:
        payload: Any = json.load(sys.stdin)
        result = handle(payload, args.document_root) if isinstance(payload, dict) else {}
    except (OSError, ValueError):
        result = {}
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
