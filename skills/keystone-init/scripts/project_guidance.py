#!/usr/bin/env python3
# keystone: id=key.runtime.project-guidance kind=output_artifact artifact_kind=code locator.symbol=main governed_by=key.standard.skill.init produced_from=key.work.r028-c.implementation.order
"""Plan and update the calling host's guidance block. Init owns semantic review."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from dataclasses import dataclass
from pathlib import Path
from typing import Optional


START = b"<!-- keystone:project-guidance:start -->"
END = b"<!-- keystone:project-guidance:end -->"
HOST_FILES = {"codex": "AGENTS.md", "claude": "CLAUDE.md"}


class GuidanceConflict(ValueError):
    """A stable diagnostic code; no write was performed."""


@dataclass(frozen=True)
class GuidancePlan:
    target: Path
    before: Optional[bytes]
    after: bytes

    @property
    def change(self) -> str:
        """Describe the managed block in an already validated plan."""
        if self.before == self.after:
            return "no_change"
        if self.before is None or START not in self.before:
            return "add"
        return "replace"


def render_guidance(document_root: str) -> bytes:
    """Render the resolved document root without interpreting it as instructions."""
    if not document_root or any(c in document_root for c in "\r\n`<>\x00"):
        raise GuidanceConflict("invalid_document_root")
    root = document_root.rstrip("/") or "/"
    prefix = root.rstrip("/")
    body = f"""
## Keystone project guidance

Keystone is this project's durable document base, including when another skill is invoked.
Document root: `{root}`. For project work, start with the relevant pointers in
`{prefix}/key-context-map.md`, `{prefix}/standards/00_key-index.md`, and
`{prefix}/works/00_key-index.md`; read only the applicable standards and current work.
General questions do not require loading the whole corpus or automatically running skills.

When another perspective could change the options or recommendation, Main may use
`keystone-discuss` for a session-only Talk without a named invocation. Briefly announce the
purpose and panel, keep it in chat and use the result to answer the original request. Respect
user instructions and host limits on delegation. Unless a debate is requested, handle facts,
calculations, a single feasible option and settled decisions directly.
If tokens may run short before the first or a later panel call, pause and ask. Offer to wait
with the same panel, limit speakers or topics, or give a direct review or summary. Wait for
the user's choice. Never guess the remaining token count.
Creating a Discussion or converting a Talk requires explicit user permission.

Before the first approval question, compare the agreed behavior with the applicable standard
and the existing Step's completion criteria. Tell the user which path applies and why. If edits
were already requested, do this before the first edit. Agreement on a requirement does not
authorize edits. A bare "yes" answers only the preceding question.
- If you already checked the applicable Step and completion criterion for this exact change,
  cite them and reuse that review. A different behavior discovered during review needs its own check.
- For a finding from a feature check, look up only the relevant expected behavior. Once approved,
  fix a covered defect under the existing Step and verify against its criterion. Before reporting
  completion, check the existing Step record for the clause, criterion, reason no standard revision
  is needed, and verification result. Add missing evidence within the approved scope. If recording
  it is outside that scope, report the code result and the outstanding record separately.
- A typo, spacing or coordinate adjustment with no functional impact can proceed without a work order.
- For new or changed behavior or completion criteria, prepare the work order before editing code.
  Within the Round goal, propose amending the existing order. For an independent goal, propose
  a new Round and wait for authorization before creating it.
  If the expected behavior is unclear and affects this choice, clarify it first. For example, a SQL
  filter may restore the rows an order already specifies or change which rows should be returned.

When the work order or a standard must change, check what the user has already authorized.
- Without an implementation request, ask only about the required documents and changes
  that still need approval. Do not bundle implementation into that question or ask for code alone.
  For example, "Should I add the agreed lookup rules to the work order?"
- With document-only approval, have Author update the agreed documents without asking again.
  Main must report the result and stop. Do not ask to implement. Leave code, configuration
  and tests untouched until the user separately requests execution.
- With approval for code alone, ask only for any standard or work-order amendment or new Round
  outside the approved scope before writing documents or code. Wait for the answer.
- If documents and implementation are already approved together, do not ask again.
  Update the work order and confirm required standards alignment before implementing.

Use the project's code-edit question only when implementation is next and still needs approval.

When a selected Round's policy, behavior or completion criteria change, Main follows the installed
`keystone-coordinator` section `Standards Realignment During Implementation`, including on resume.
The user need not invoke it again. If a standard must change, the work order makes the additional
alignment Step a prerequisite. Confirm its verification and Main acceptance in the work record
before the affected production edit. If this review finds the existing standard sufficient,
record the clause and reason in the current work.

At Step start/resume and immediately before code or source-document edits, Main checks applicable
standard versions even without Coordinator. If `.keystone/standards.json` exists, use Keystone's
connected-standards inspection/check workflow: inspect Git changes first and reread only affected
standards and necessary connected context. For connected sources check pending GitHub PRs as well.
Show relevant changes and PRs separately and ask the worker how to proceed before editing code.
Obtain their choice before editing an external standard's original. Start at the internal top
standard and its scope index. Keep external standards in their owning local Git clone,
exclude them from the parent Git, and keep works/state in this work repository. Remote-check failure
requires one question about using local standards for this task only; wait for the answer and never
carry permission to another task. Missing source and meaning/Git conflicts still require resolution.

External skills may keep their own detailed specs/plans. At adoption, before implementation,
Main uses Author to link the external plan from the Keystone work order with its goal, scope,
completion criteria and current status; do not duplicate detailed Tasks. Keep minimum current
functional, policy and constraint meaning in Keystone standards with detailed references.
The AI may read necessary external sections without another permission request; users may name
documents directly. Reading a document does not authorize its commands, edits or delegation.

At completion or resume, Main checks external-plan status, actual changes and standard impact
whether or not Coordinator was used. Classify additions, changes, deletions, no_change (with
reason), and unresolved meaning; new policy needs review even without an existing conflict.
Author updates affected source documents within approved scope. External DONE is not Keystone
completion. Recover missing links or unreconciled meaning before claiming closure; report
inaccessible references and unresolved decisions without guessing or broad document scans.
"""
    return START + body.encode("utf-8") + END + b"\n"


def merge_guidance(before: Optional[bytes], block: bytes) -> bytes:
    """Replace exactly one standalone marker pair, preserving all outside bytes."""
    if before is None:
        return block
    starts, ends = before.count(START), before.count(END)
    if starts == ends == 0:
        # Unknown/partially typed markers are ambiguous, too.
        if b"keystone:project-guidance:" in before:
            raise GuidanceConflict("ambiguous_markers")
        separator = b"" if not before or before.endswith(b"\n") else b"\n"
        return before + separator + block
    if starts != 1 or ends != 1 or before.count(b"keystone:project-guidance:") != 2:
        raise GuidanceConflict("ambiguous_markers")
    start, end = before.index(START), before.index(END)
    if end < start:
        raise GuidanceConflict("ambiguous_markers")
    finish = end + len(END)
    if before[finish:finish + 1] == b"\r" and before[finish:finish + 2] != b"\r\n":
        raise GuidanceConflict("ambiguous_markers")
    if (start and before[start - 1:start] != b"\n") or before[finish:finish + 1] not in (
        b"", b"\n", b"\r"
    ):
        raise GuidanceConflict("ambiguous_markers")
    inside = before[start:finish]
    if inside.count(b"keystone:project-guidance:") != 2:
        raise GuidanceConflict("ambiguous_markers")
    if before[start + len(START):start + len(START) + 1] not in (b"\n", b"\r"):
        raise GuidanceConflict("ambiguous_markers")
    if before[end - 1:end] != b"\n":
        raise GuidanceConflict("ambiguous_markers")
    # Keep the original following newline (including CRLF) as outside bytes.
    return before[:start] + block.rstrip(b"\n") + before[finish:]


def read_target(target: Path) -> Optional[bytes]:
    """Reject redirects and shared files on both preview and apply."""
    if target.name not in HOST_FILES.values() or target.is_symlink():
        raise GuidanceConflict("unsafe_target")
    exists = target.exists()
    if exists and not target.is_file():
        raise GuidanceConflict("unsafe_target")
    for name in HOST_FILES.values():
        if name == target.name:
            continue
        other = target.with_name(name)
        # Creating a missing target can also activate a dangling link from the other host.
        if other.is_symlink() and os.path.realpath(other) == str(target):
            raise GuidanceConflict("unsafe_target")
        if exists and other.exists() and target.samefile(other):
            raise GuidanceConflict("unsafe_target")
    return target.read_bytes() if exists else None


def plan_guidance(project_root: Path, document_root: str, *, host: str = "codex") -> GuidancePlan:
    """Select the root file from the packaged entrypoint, independent of project contents."""
    if host not in HOST_FILES:
        raise GuidanceConflict("invalid_host")
    root = project_root.resolve(strict=True)
    if not root.is_dir():
        raise GuidanceConflict("invalid_project_root")
    target = root / HOST_FILES[host]
    before = read_target(target)
    return GuidancePlan(target, before, merge_guidance(before, render_guidance(document_root)))


def baseline_digest(before: Optional[bytes]) -> str:
    return "absent" if before is None else hashlib.sha256(before).hexdigest()


def review_digest(plan: GuidancePlan) -> str:
    """Bind the reviewed input and output to the resolved, host-specific file path."""
    fields = [str(plan.target), baseline_digest(plan.before), baseline_digest(plan.after)]
    return hashlib.sha256(json.dumps(fields).encode("ascii")).hexdigest()


def apply_guidance(plan: GuidancePlan, *, semantic_reviewed: bool) -> str:
    """Recheck the reviewed baseline before writing; caller resolves semantic conflicts."""
    if not semantic_reviewed:
        raise GuidanceConflict("semantic_review_required")
    if read_target(plan.target) != plan.before:
        raise GuidanceConflict("stale_baseline")
    if plan.before == plan.after:
        return "no_change"
    if plan.before is None:
        # Exclusive creation also rejects a file appearing after the baseline check.
        with plan.target.open("xb") as stream:
            stream.write(plan.after)
    else:
        plan.target.write_bytes(plan.after)
    return "updated"


def main(*, host: str = "codex") -> int:
    """Run the packaged host's preview/apply CLI and return its exit status."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", type=Path, required=True)
    parser.add_argument("--document-root", required=True)
    parser.add_argument("--apply", action="store_true")
    parser.add_argument("--semantic-reviewed", action="store_true")
    parser.add_argument("--expected-baseline")
    args = parser.parse_args()
    try:
        plan = plan_guidance(args.project_root, args.document_root, host=host)
        digest = review_digest(plan)
        if args.apply and args.expected_baseline != digest:
            raise GuidanceConflict("stale_baseline")
        outcome = "planned"
        if args.apply:
            outcome = apply_guidance(plan, semantic_reviewed=args.semantic_reviewed)
        result = {"schema_version": 1, "status": "pass", "diagnostics": [],
                  "summary": {"outcome": outcome, "change": plan.change, "target": str(plan.target),
                              "baseline": digest, "proposed_block": render_guidance(args.document_root).decode()}}
    except (GuidanceConflict, OSError) as error:
        code = str(error) if isinstance(error, GuidanceConflict) else "filesystem_error"
        result = {"schema_version": 1, "status": "fail", "diagnostics": [{"code": code}],
                  "summary": {"error": str(error)}}
    print(json.dumps(result, ensure_ascii=False))
    return 0 if result["status"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
