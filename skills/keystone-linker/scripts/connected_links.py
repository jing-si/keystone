# keystone: id=key.runtime.connected-links kind=output_artifact artifact_kind=code locator.symbol=verify_links produced_from=key.work.r029-d.integration-verification.order governed_by=key.standard.project refs=key.standard.project.std-keystone-066
"""Verify a bounded set of known clause references in working files or pinned Git trees."""
from __future__ import annotations

import os
from pathlib import Path
import re
from typing import Any, Dict, Iterator, Optional, Tuple
from urllib.parse import unquote, urlsplit

from graph_runtime.adapters import (
    MarkdownAdapter, MarkdownMetadataBlock, markdown_heading_locations, markdown_inline_destinations,
)
from graph_runtime.metadata import parse_reference_declaration
from standards_runtime import (
    Registry, StandardsError, branch_name, bundle_by_id, digest, external_boundaries, git,
    last_path_change, load_registry, owned_source, parse_registry, repository_path, safe_path,
)


class LinkSources:
    """Keep mount resolution, base objects and file reads local to one verification."""

    def __init__(self, root: Path, bases: Optional[dict]):
        self.bases = bases
        self.repos = {"local": root.resolve()}
        self.registries = {}
        self.branches = {}
        self.contents = {}
        self.pins = {}

    def registry(self, repo: Path) -> Registry:
        if repo not in self.registries:
            self.registries[repo] = load_registry(repo)
        return self.registries[repo]

    def revision(self, identity: str, repo: Path) -> Optional[str]:
        if self.bases is None:
            return None
        if identity not in self.pins:
            observed = self.bases.get(identity)
            if not isinstance(observed, dict) or set(observed) != {"base", "revision"}:
                raise StandardsError("base_revision_required", details={"repository": identity})
            branch = branch_name(observed["base"])
            oid = observed["revision"]
            if (not isinstance(oid, str) or not re.fullmatch(r"(?:[a-f0-9]{40}|[a-f0-9]{64})", oid)
                    or self.branches.get(identity, branch) != branch):
                raise StandardsError("invalid_base_revision", details={"repository": identity})
            if identity == "local":
                top = Path(os.fsdecode(git(repo, ["rev-parse", "--show-toplevel"])).strip())
                if top.resolve() != repo:
                    raise StandardsError("repository_mismatch")
            tracking = "refs/remotes/origin/" + branch
            try:
                current = git(repo, ["rev-parse", "--verify", tracking + "^{commit}"]).decode().strip()
            except StandardsError as error:
                raise StandardsError("base_tracking_unavailable",
                                     details={"repository": identity, "base": branch}) from error
            if current != oid:
                raise StandardsError("base_revision_changed", details={"repository": identity})
            self.pins[identity] = dict(observed)
        return self.pins[identity]["revision"]

    def read(self, repo: Path, path: str, revision: Optional[str]) -> Optional[bytes]:
        key = (repo, path, revision)
        if key not in self.contents:
            if revision is None:
                target = safe_path(repo, path)
                raw = target.read_bytes() if target.is_file() else None
            else:
                entry = git(repo, ["ls-tree", "-z", revision, "--", ":(literal)" + path])
                raw = None
                if entry:
                    mode, kind, oid = entry.split(b"\t", 1)[0].split()
                    if mode not in (b"100644", b"100755") or kind != b"blob":
                        raise StandardsError("unsupported_tree_entry")
                    raw = git(repo, ["cat-file", "blob", oid.decode("ascii")])
            self.contents[key] = raw
        return self.contents[key]

    def repo(self, identity: str) -> Path:
        if identity not in self.repos:
            parent, _, name = identity.rpartition("/")
            parent = parent or "local"
            repo = self.repo(parent)
            registry = self.registry(repo)
            child = bundle_by_id(registry, name)
            if not child.remote:
                raise StandardsError("git_owner_required")
            if self.bases is not None:
                raw = self.read(repo, ".keystone/standards.json", self.revision(parent, repo))
                if raw is None or child not in parse_registry(repo, raw).bundles:
                    raise StandardsError("published_connection_mismatch",
                                         details={"repository": identity})
            self.repos[identity] = repository_path(registry, child)
            self.branches[identity] = child.branch
        return self.repos[identity]

    def document(self, spec: dict) -> Tuple[Path, Optional[str]]:
        identity, path = spec["repository"], spec["path"]
        repo = self.repo(identity)
        source = owned_source(repo, path, external_boundaries(self.registry(repo)))
        if source.suffix.lower() != ".md" or (
                identity != "local" and {"works", "state"}.intersection(Path(path).parts)):
            raise StandardsError("invalid_standard_document")
        raw = self.read(repo, path, self.revision(identity, repo))
        return source, raw.decode("utf-8-sig") if raw is not None else None


def location(value: Any, required: set, optional: set) -> dict:
    if (not isinstance(value, dict) or not required <= value.keys()
            or value.keys() - (required | optional)
            or not all(isinstance(s, str) and s for s in value.values())):
        raise StandardsError("invalid_link_request")
    return value


def declarations(text: str, identity: str) -> Iterator[Tuple[MarkdownMetadataBlock, tuple]]:
    for block in MarkdownAdapter().metadata_blocks_with_context(text):
        declaration = parse_reference_declaration(block.text)
        if declaration and declaration[0] == identity:
            yield block, declaration[1]


def owner_blocks(text: str, identity: str) -> list:
    return [block for block, _ in declarations(text, identity)]


def block_text(text: str, block: MarkdownMetadataBlock, headings: tuple) -> str:
    if block.construct == "document":
        return text
    if block.construct == "heading":
        end = next((offset for offset, level in headings
                    if offset > block.target_offset and level <= block.heading_level), len(text))
        return text[block.target_offset:end].rstrip()
    if block.construct in {"list", "table"}:
        return text[block.target_offset:].split("\n", 1)[0]
    return ""


def clause_digest(text: str, block: MarkdownMetadataBlock, fragment: str) -> Optional[str]:
    headings = markdown_heading_locations(text)
    # Resolve ordinary heading slugs. Ambiguous/unsupported labels require source review.
    matches = []
    used = set()
    for offset, level in headings:
        newline = text.find("\n", offset)
        line = text[offset:newline if newline >= 0 else len(text)].strip()
        label = re.sub(r"^#{1,6}(?:\s+|$)", "", line)
        label = re.sub(r"\s+#+$", "", label).strip()
        slug = re.sub(r"[^\w -]", "", label.lower()).replace(" ", "-")
        anchor, suffix = slug, 0
        while anchor in used:
            suffix += 1
            anchor = f"{slug}-{suffix}"
        used.add(anchor)
        if anchor == fragment and not re.search(r"[`*_\[\]<>\\&~]", label):
            matches.append(offset)
    if fragment and len(matches) != 1:
        return None
    if block.construct != "document" and (
            block.construct != "heading" or matches != [block.target_offset]):
        return None
    return digest(block_text(text, block, headings).encode())


def lost_locator(sources: LinkSources, repo: Path, path: str, revision: str,
                 identity: str, fragment: str) -> dict:
    """Report an observed present-to-absent transition, using nearby first-parent history."""
    def resolved(commit):
        raw = sources.read(repo, path, commit)
        if raw is None:
            return False
        text = raw.decode("utf-8-sig")
        blocks = owner_blocks(text, identity)
        return len(blocks) == 1 and clause_digest(text, blocks[0], fragment) is not None

    try:
        if resolved(revision):
            return {"status": "present_at_revision", "revision": revision}
        rows = git(repo, ["log", "--first-parent", "-12", "--format=%H%x09%cI%x09%P",
                          revision, "--", ":(literal)" + path])
        for line in rows.decode("ascii").splitlines():
            commit, date, parents = line.split("\t")
            if parents and not resolved(commit) and resolved(parents.split()[0]):
                return {"status": "removed", "commit": commit, "committed_at": date,
                        "last_present_parent": parents.split()[0]}
    except (OSError, ValueError):
        return {"status": "unavailable"}
    return {"status": "unresolved_in_available_history"}


def destinations(text: str, source: Path) -> set:
    found = set()
    for href in markdown_inline_destinations(text):
        parts = urlsplit(href)
        path = unquote(parts.path)
        if parts.scheme or parts.netloc or parts.query or path.startswith("/") or "\\" in path:
            continue
        resolved = Path(os.path.normpath(source.parent / path)) if path else source
        found.add((resolved, unquote(parts.fragment)))
    return found


def verify_links(root: Path, request: dict, bases: Optional[dict] = None) -> Dict[str, Any]:
    """Check every supplied consumer for one expected owner. A clean view is scoped to its inputs."""
    if (not isinstance(request, dict)
            or set(request) - {"owner", "references", "previous", "reviewed_digest"}
            or not isinstance(request.get("references"), list) or not request["references"]
            or (bases is not None and not isinstance(bases, dict))):
        raise StandardsError("invalid_link_request")
    reviewed = request.get("reviewed_digest")
    if "reviewed_digest" in request and (
            not isinstance(reviewed, str) or not re.fullmatch(r"[a-f0-9]{64}", reviewed)):
        raise StandardsError("invalid_link_request")
    owner = location(request.get("owner"), {"repository", "path", "id"}, {"fragment"})
    sources = LinkSources(root, bases)
    path, body = sources.document(owner)
    fragment = owner.get("fragment", "")
    issues = []
    history = {}

    def issue(spec, code):
        identity, name = spec["repository"], spec["path"]
        if (identity, name) not in history:
            repo = sources.repo(identity)
            rev = sources.revision(identity, repo) or "HEAD"
            history[identity, name] = last_path_change(repo, rev, name)
        issues.append(dict(repository=identity, path=name, code=code, history=history[identity, name]))

    blocks = owner_blocks(body or "", owner["id"])
    content_digest = None
    if len(blocks) != 1:
        issue(owner, "owner_ambiguous" if blocks else "owner_missing")
    else:
        content_digest = clause_digest(body, blocks[0], fragment)
        if content_digest is None:
            issue(owner, "owner_fragment_mismatch")
    if issues:
        repo = sources.repo(owner["repository"])
        revision = sources.revision(owner["repository"], repo) or git(
            repo, ["rev-parse", "HEAD"]).decode().strip()
        issues[0]["locator_history"] = lost_locator(
            sources, repo, owner["path"], revision, owner["id"], fragment)
    elif reviewed and content_digest != reviewed:
        issue(owner, "reviewed_clause_changed")

    former = None
    if "previous" in request:
        old = location(request["previous"], {"path"}, {"fragment"})
        prior_owner = dict(old, repository=owner["repository"])
        old_path, old_body = sources.document(prior_owner)
        former = (old_path, old.get("fragment", ""))
        if former == (path, fragment):
            raise StandardsError("identical_move_locators")
        if old_path != path and owner_blocks(old_body or "", owner["id"]):
            issue(prior_owner, "previous_owner_present")

    for reference in request["references"]:
        location(reference, {"repository", "path"}, {"referrer_id"})
        source, text = sources.document(reference)
        links = destinations(text or "", source)
        selected = links
        if "referrer_id" in reference:
            declared = list(declarations(text or "", reference["referrer_id"]))
            if len(declared) != 1 or owner["id"] not in declared[0][1]:
                issue(reference, "declared_reference_mismatch")
            elif declared[0][0].construct != "document":
                section = block_text(text, declared[0][0], markdown_heading_locations(text))
                selected = destinations(section, source)
        if former in links:
            issue(reference, "reference_stale")
        elif (path, fragment) not in selected:
            issue(reference, "reference_missing")

    return {"view": "worktree" if bases is None else "published", "bases": sources.pins,
            "consistent": not issues, "issues": issues, "owner_digest": content_digest}
