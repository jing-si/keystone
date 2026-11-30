#!/usr/bin/env python3
# keystone: id=key.runtime.connected-standards kind=output_artifact artifact_kind=code locator.symbol=connected_readiness produced_from=key.work.r029-c.implementation.order governed_by=key.standard.artifact.graph refs=key.standard.artifact.graph.connected-repositories
"""Bounded repository-qualified views; existing single-repository graph wire stays v2."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
from typing import Any, Dict, Sequence

SCRIPT_ROOT = str(Path(__file__).resolve().parent)
if SCRIPT_ROOT not in sys.path:
    sys.path.insert(0, SCRIPT_ROOT)

from standards_runtime import (
    StandardsError, decode_json, envelope, external_boundaries, git, load_registry, owned_source,
    repository_path, resolve_bundle,
)
from graph_runtime.readiness import context_readiness
from graph_runtime.readiness_cli import readiness_response
from connected_links import verify_links


def connected_readiness(root: Path, requests: Dict[str, Sequence[str]]) -> Dict[str, Any]:
    registry = load_registry(root)
    if not isinstance(requests, dict) or not requests:
        raise StandardsError("source_requests_required")
    results = {}
    for identity, paths in requests.items():
        if not isinstance(paths, list) or not paths or not all(isinstance(p, str) for p in paths):
            raise StandardsError("explicit_sources_required")
        if identity == "local":
            repo, doc = registry.root, registry.document_root
            owner = registry
        else:
            parent, bundle = resolve_bundle(registry, identity)
            repo = repository_path(parent, bundle)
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
        view = readiness_response(context_readiness(
            repo, repo / ".unused-connected-cache", initiator="linker", document_root=doc,
            discovery_mode="targeted", source_paths=paths, excludes=excludes,
            follow_refs=False, max_depth=0,
        ))
        results[identity] = {"repository": str(repo), "view": view,
                             "head": git(repo, ["rev-parse", "HEAD"]).decode().strip(),
                             "remote_revision": None}
    owners = {}
    for identity, item in results.items():
        for owner in item["view"]["owners"]:
            owners.setdefault(owner["id"], []).append(dict(owner, repository=identity))
    return {"schema_version": 1, "registry_digest": registry.digest,
            "repositories": results,
            "ambiguous_unqualified_ids": sorted(key for key, values in owners.items()
                                                if len(values) > 1),
            "owners": owners,
            "complete": all(item["view"]["complete"] for item in results.values())}


def lookup_owner(view: Dict[str, Any], identity: str, repository: str = "") -> Dict[str, Any]:
    candidates = view["owners"].get(identity, [])
    if repository:
        candidates = [item for item in candidates if item["repository"] == repository]
    return {"status": "unique" if len(candidates) == 1 else "ambiguous" if candidates else "missing",
            "candidates": candidates}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--request", required=True, type=Path)
    parser.add_argument("--links", action="store_true", help="verify known inbound clause links")
    parser.add_argument("--bases", type=Path, help="also verify against confirmed base commit IDs")
    args = parser.parse_args()
    try:
        request = decode_json(args.request.read_text())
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
        view = connected_readiness(args.root, request)
        failed = any(item["view"]["status"] == "fail" for item in view["repositories"].values())
        print(json.dumps(envelope(view, "source_errors" if failed else None), ensure_ascii=False))
        return int(failed)
    except (StandardsError, OSError, ValueError) as error:
        code = error if isinstance(error, StandardsError) else "invalid_input"
        print(json.dumps(envelope(error=code)))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
