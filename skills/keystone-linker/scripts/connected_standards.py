#!/usr/bin/env python3
# keystone: id=key.runtime.connected-standards kind=output_artifact artifact_kind=code locator.symbol=connected_readiness produced_from=key.work.r029-c.implementation.order governed_by=key.standard.artifact.graph refs=key.standard.artifact.graph.connected-repositories
"""Bounded repository-qualified views; existing single-repository graph wire stays v2."""
from __future__ import annotations

import argparse
from collections import defaultdict
import json
from pathlib import Path
import re
import sys
from typing import Any, Dict, Sequence

SCRIPT_ROOT = str(Path(__file__).resolve().parent)
if SCRIPT_ROOT not in sys.path:
    sys.path.insert(0, SCRIPT_ROOT)

from standards_runtime import (
    StandardsError, decode_json, digest, envelope, external_boundaries, git, github_remote,
    load_registry, owned_source, repository_path, resolve_bundle,
)
from graph_runtime.adapters import MarkdownAdapter, markdown_heading_locations
from graph_runtime.metadata import parse_reference_declaration
from graph_runtime.readiness import context_readiness
from graph_runtime.readiness_cli import readiness_response
from connected_links import block_text, verify_links


def _document_clauses(text):
    clauses = defaultdict(list)
    headings = markdown_heading_locations(text)
    for block in MarkdownAdapter().metadata_blocks_with_context(text):
        declaration = parse_reference_declaration(block.text)
        if not declaration:
            continue
        body = block_text(text, block, headings)
        if block.construct == "heading":
            # A sibling heading's immediately preceding keymeta belongs to that sibling.
            if any(pos > block.target_offset and level <= block.heading_level
                   for pos, level in headings):
                body = re.sub(r"(?:\n[ \t]*<!--\s*(?:key[.:]|keystone:)[^\n]*?-->)+$",
                              "", body).rstrip()
        comparable = body and block.construct in {"document", "heading"}
        clauses[declaration[0]].append(digest(body.encode()) if comparable else None)
    return clauses


def _clause_hashes(sources):
    """Fingerprint declared Markdown sections from the same bytes as the owner scan."""
    hashes = {}
    for source in sources:
        if Path(source.relative).suffix.lower() != ".md":
            continue
        try:
            hashes[source.relative] = _document_clauses(source.raw_bytes.decode("utf-8-sig"))
        except ValueError:
            # Malformed UTF-8 or metadata cannot establish absence of an ID.
            continue
    return hashes


def _compare_replicas(owner_id, routes, candidates, evidence, results, paths):
    rows = []
    expected_paths = {item["path"] for item in candidates}
    for route in sorted(routes):
        found = [item for item in candidates if item["repository"] == route]
        row = {"repository": route, "paths": paths[route], "status": "unverified"}
        rows.append(row)
        files = evidence.get(route, {})
        view = results[route]["view"]
        if not view["complete"] or view["status"] == "fail":
            continue
        if not found:
            if (expected_paths or set(paths[route])).issubset(files):
                row["status"] = "missing"
            continue
        if len(found) > 1:
            row["status"] = "ambiguous"
            continue
        candidate = found[0]
        row.update(path=candidate["path"], locator=candidate["locator"])
        values = files.get(candidate["path"], {}).get(owner_id, [])
        if len(values) == 1 and values[0]:
            row.update(status="found", digest=values[0])
    if all(row["status"] == "missing" for row in rows):
        status = "missing"
    elif any(row["status"] != "found" for row in rows):
        status = "incomplete"
    elif len({row["digest"] for row in rows}) == 1:
        status = "matching"
    else:
        status = "different"
    return {"status": status, "replicas": rows}


def connected_readiness(root: Path, requests: Dict[str, Sequence[str]], *,
                        owner_id: str = "") -> Dict[str, Any]:
    registry = load_registry(root)
    if not isinstance(requests, dict) or not requests:
        raise StandardsError("source_requests_required")
    results = {}
    mounts = {}
    origins = defaultdict(list)
    for identity, paths in requests.items():
        if not isinstance(paths, list) or not paths or not all(isinstance(p, str) for p in paths):
            raise StandardsError("explicit_sources_required")
        if identity != "local":
            try:
                parent, bundle = resolve_bundle(registry, identity)
            except StandardsError as error:
                raise StandardsError(str(error), details=dict(
                    error.details or {}, repository=identity, paths=paths)) from error
            mounts[identity] = (parent, bundle)
            if bundle.remote:
                origins[(github_remote(bundle.remote).casefold(), bundle.branch)].append(identity)

    groups = {origin: routes for origin, routes in origins.items() if len(routes) > 1}
    peers = {route for routes in groups.values() for route in routes}
    evidence = {}
    for identity, paths in requests.items():
        if identity == "local":
            repo, doc = registry.root, registry.document_root
            owner = registry
        else:
            parent, bundle = mounts[identity]
            try:
                repo = repository_path(parent, bundle)
            except StandardsError as error:
                if identity not in peers or str(error) != "bundle_missing":
                    raise StandardsError(str(error), details=dict(
                        error.details or {}, repository=identity, paths=paths)) from error
                results[identity] = {"repository": str(parent.root / bundle.path),
                                     "head": None, "remote_revision": None,
                                     "view": {"status": "fail", "complete": False, "owners": [],
                                              "diagnostics": [{"code": str(error)}]}}
                continue
            owner = load_registry(repo) if bundle.remote else parent
            doc = "." if bundle.remote else bundle.path
        boundaries = external_boundaries(owner)
        excludes = [boundary.relative_to(repo).as_posix() + "/**" for boundary in boundaries]
        if identity != "local":
            excludes.extend(["works/**", "state/**", "**/works/**", "**/state/**"])
        for path in paths:
            owned_source(repo, path, boundaries)
            parts = Path(path).parts
            if identity != "local" and any(p in {"works", "state"} for p in parts):
                raise StandardsError("external_work_state_excluded")
        snapshots = []
        view = readiness_response(context_readiness(
            repo, repo / ".unused-connected-cache", initiator="linker", document_root=doc,
            discovery_mode="targeted", source_paths=paths, excludes=excludes,
            follow_refs=False, max_depth=0,
            on_targeted_sources=snapshots.extend if identity in peers else None,
        ))
        if identity in peers:
            evidence[identity] = _clause_hashes(snapshots)
        results[identity] = {"repository": str(repo), "view": view,
                             "head": git(repo, ["rev-parse", "HEAD"]).decode().strip(),
                             "remote_revision": None}
    owners = {}
    for identity, item in results.items():
        for owner in item["view"]["owners"]:
            owners.setdefault(owner["id"], []).append(dict(owner, repository=identity))
    result = {
        "schema_version": 1, "registry_digest": registry.digest, "repositories": results,
        "ambiguous_unqualified_ids": sorted(key for key, values in owners.items() if len(values) > 1),
        "owners": owners, "complete": all(item["view"]["complete"] for item in results.values()),
    }
    if owner_id or groups:
        result["unverified_sources"] = [
            {"repository": route, "paths": requests[route], "status": "unverified"}
            for route, item in results.items()
            if not item["view"]["complete"] or item["view"]["status"] == "fail"
        ]
    if groups:
        comparisons = defaultdict(list)
        for (remote, branch), routes in groups.items():
            found_ids = {item["id"] for route in routes for item in results[route]["view"]["owners"]}
            if owner_id and owner_id not in owners:
                found_ids.add(owner_id)
            for key in sorted(found_ids):
                candidates = [item for item in owners.get(key, []) if item["repository"] in routes]
                check = _compare_replicas(key, routes, candidates, evidence, results, requests)
                comparisons[key].append(dict(check, remote=remote, branch=branch))
        result.update(schema_version=2, replica_checks=dict(comparisons))
        result["ambiguous_unqualified_ids"] = sorted(
            key for key in owners if lookup_owner(result, key)["status"] != "unique")
    return result


def lookup_owner(view: Dict[str, Any], identity: str, repository: str = "") -> Dict[str, Any]:
    candidates = view["owners"].get(identity, [])
    checks = view.get("replica_checks", {}).get(identity, [])
    relevant = [check for check in checks if not repository or any(
        row["repository"] == repository for row in check["replicas"])]
    if repository:
        candidates = [item for item in candidates if item["repository"] == repository]
    unknown = [row for row in view.get("unverified_sources", [])
               if not repository or row["repository"] == repository]
    replicas = [row for check in relevant for row in check["replicas"]]
    represented = {row["repository"] for row in replicas}
    remaining = [row for row in unknown if row["repository"] not in represented]
    if remaining:
        return {"status": "review_required", "candidates": candidates,
                "replicas": replicas + remaining}
    if relevant:
        if all(check["status"] == "missing" for check in relevant) and not candidates:
            return {"status": "missing", "candidates": [], "replicas": replicas}
        issues = sorted({check["status"] for check in relevant if check["status"] != "matching"})
        if issues:
            return {"status": "review_required", "candidates": candidates,
                    "replicas": replicas, "issues": issues}
        if not repository:
            aliases = {row["repository"] for check in relevant for row in check["replicas"][1:]}
            candidates = [item for item in candidates if item["repository"] not in aliases]
        return {"status": "unique" if len(candidates) == 1 else "ambiguous",
                "candidates": candidates, "replicas": replicas}
    return {"status": "unique" if len(candidates) == 1 else "ambiguous" if candidates else "missing",
            "candidates": candidates}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--request", required=True, type=Path)
    parser.add_argument("--owner", help="resolve one ID across the requested sources for editing")
    parser.add_argument("--links", action="store_true", help="verify known inbound clause links")
    parser.add_argument("--bases", type=Path, help="also verify against confirmed base commit IDs")
    args = parser.parse_args()
    try:
        request = decode_json(args.request.read_text())
        if args.owner and args.links:
            raise StandardsError("invalid_link_request")
        if args.links:
            local = verify_links(args.root, request)
            result = {"worktree": local}
            valid = local["consistent"]
            if args.bases:
                try:
                    bases = decode_json(args.bases.read_text())
                    if not isinstance(bases, dict):
                        raise StandardsError("base_revision_required")
                    published = verify_links(args.root, request, bases)
                except (OSError, ValueError) as error:
                    diagnostic = error if isinstance(error, StandardsError) else "invalid_base_evidence"
                    print(json.dumps(envelope(result, diagnostic), ensure_ascii=False))
                    return 1
                result["published"] = published
                valid = valid and published["consistent"]
                if valid and local["owner_digest"] != published["owner_digest"]:
                    print(json.dumps(envelope(result, "clause_content_differs"), ensure_ascii=False))
                    return 1
            print(json.dumps(envelope(result, None if valid else "link_review_required"),
                             ensure_ascii=False))
            return int(not valid)
        if args.bases:
            raise StandardsError("link_request_required")
        view = connected_readiness(args.root, request, owner_id=args.owner or "")
        failed = any(item["view"]["status"] == "fail" for item in view["repositories"].values())
        error = "source_errors" if failed else None
        if args.owner:
            selection = lookup_owner(view, args.owner)
            view["owner_lookup"] = selection
            if selection["status"] != "unique" and not error:
                error = "owner_review_required"
        print(json.dumps(envelope(view, error), ensure_ascii=False))
        return int(error is not None)
    except (StandardsError, OSError, ValueError) as error:
        code = error if isinstance(error, StandardsError) else "invalid_input"
        print(json.dumps(envelope(error=code)))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
