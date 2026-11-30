#!/usr/bin/env python3
# keystone: id=key.runtime.standards-runtime.package.coordinator kind=output_artifact artifact_kind=code locator.symbol=main produced_from=key.work.r029-c.implementation.order governed_by=key.standard.project refs=key.standard.project.std-keystone-065 key.standard.project.std-keystone-066
"""Local standard bundles, independent Git ownership and task-bound freshness.

Source configuration is passive JSON. No project code or configured commands run.
"""
from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass, replace
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from typing import Any, Dict, Optional, Sequence, Tuple


SCRIPT_ROOT = Path(__file__).resolve().parent
if str(SCRIPT_ROOT) not in sys.path:
    sys.path.insert(0, str(SCRIPT_ROOT))


class StandardsError(ValueError):
    """Stable public diagnostic code, without subprocess/credential output."""

    def __init__(self, code: str, *, details: Optional[Dict[str, Any]] = None):
        super().__init__(code)
        self.details = details


def execution_error(code: str, stage: str, *, returncode: Optional[int] = None,
                    stderr: Any = "", error: Optional[BaseException] = None) -> StandardsError:
    """Keep fixed symptom labels, never raw tool output, argv, paths or environment.

    Signals are observations, not proof of sandbox denial or a definitive root cause.
    """
    kind = "command_failed"
    if isinstance(error, subprocess.TimeoutExpired):
        kind = "timed_out"
    elif isinstance(error, FileNotFoundError):
        kind = "not_found"
    elif isinstance(error, PermissionError):
        kind = "permission_denied"
    elif error is not None:
        kind = "os_error"
    message = stderr.decode("utf-8", errors="replace") if isinstance(stderr, bytes) else stderr
    message = message.lower() if isinstance(message, str) else ""
    if (error is None and stage == "tool_gcm" and returncode == 1
            and re.search(r"(?m)^git: 'credential-manager' is not a git command\.", message)):
        # Git exists but cannot resolve its GCM subcommand in this execution context.
        # Do not generalize this to other languages, keychain errors or all exit-code-1 failures.
        kind = "not_found"
    patterns = {
        "credential_store": ("keychain", "secitem", "credential store", "wincred"),
        "network": ("could not resolve", "name resolution", "connection refused",
                    "network is unreachable", "failed to connect", "no such host"),
        "tls_trust": ("certificate", "trustd", "invalid signature", "tls handshake"),
        "authentication": ("authentication failed", "http 401", "invalid credentials"),
        "authorization": ("http 403", "permission denied", "operation not permitted"),
    }
    details = {"stage": stage, "failure_kind": kind, "cause": "undetermined",
               "signals": [label for label, terms in patterns.items()
                           if any(term in message for term in terms)]}
    if type(returncode) is int:
        details["exit_code"] = returncode
    if isinstance(error, OSError) and type(error.errno) is int:
        details["os_errno"] = error.errno
    return StandardsError(code, details=details)


@dataclass(frozen=True)
class Bundle:
    id: str
    path: str
    role: str
    entrypoint: str
    remote: Optional[str] = None
    branch: Optional[str] = None


@dataclass(frozen=True)
class Registry:
    root: Path
    document_root: str
    bundles: Tuple[Bundle, ...]
    digest: str


def digest(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def decode_json(raw: Any) -> Any:
    """Reject ambiguous keys and non-JSON numeric constants at source boundaries."""
    def pairs(items: Sequence[Tuple[str, Any]]) -> Dict[str, Any]:
        result = {}
        for key, value in items:
            if key in result:
                raise StandardsError("duplicate_json_key")
            result[key] = value
        return result

    def constant(value: str) -> None:
        raise StandardsError("invalid_json_constant")

    return json.loads(raw, object_pairs_hook=pairs, parse_constant=constant)


def safe_path(root: Path, relative: str) -> Path:
    """Reject redirects, Windows drive paths and parent traversal on either OS."""
    if (not isinstance(relative, str) or not relative
            or re.search(r'[\x00-\x1f\x7f\\:*?"<>|\[\]]', relative)
            or relative.startswith("/") or ".." in relative.split("/")):
        raise StandardsError("invalid_path")
    if ".git" in relative.casefold().split("/"):
        raise StandardsError("git_metadata_path")
    if Path(relative).as_posix() != relative:
        raise StandardsError("noncanonical_path")
    target = root / relative
    for part in (target, *target.parents):
        if part == root:
            break
        if part.is_symlink():
            raise StandardsError("symlink_path")
    if root.resolve() not in (target.resolve(), *target.resolve().parents):
        raise StandardsError("path_escape")
    return target


def github_remote(value: str) -> str:
    if not isinstance(value, str) or not re.fullmatch(
        r"https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+(?:\.git)?", value
    ):
        raise StandardsError("invalid_github_remote")
    normalized = value[:-4] if value.endswith(".git") else value
    if any(part in {"", ".", ".."} for part in normalized.split("/")[3:]):
        raise StandardsError("invalid_github_remote")
    return normalized


def branch_name(value: str) -> str:
    if (not isinstance(value, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_./-]*", value)
            or ".." in value or "//" in value or value.endswith(("/", ".", ".lock"))):
        raise StandardsError("invalid_branch")
    return value


def load_registry(root: Path, document_root: Optional[str] = None) -> Registry:
    root = root.resolve(strict=True)
    config = safe_path(root, ".keystone/standards.json")
    if not config.exists():
        document_root = document_root or "00_docs"
        safe_path(root, document_root)
        return Registry(root, document_root, (), digest(b"unconfigured:" + document_root.encode()))
    return parse_registry(root, config.read_bytes(), document_root)


def parse_registry(root: Path, raw: bytes, document_root: Optional[str] = None) -> Registry:
    """Validate local or revision-pinned registry bytes without following any connection."""
    try:
        data = decode_json(raw)
    except (ValueError, UnicodeDecodeError) as error:
        raise StandardsError("invalid_registry") from error
    if (not isinstance(data, dict) or set(data) != {"schema_version", "document_root", "bundles"}
            or type(data["schema_version"]) is not int or data["schema_version"] != 1
            or not isinstance(data["bundles"], list)):
        raise StandardsError("invalid_registry")
    doc = data["document_root"]
    if document_root is not None and doc != document_root:
        raise StandardsError("document_root_mismatch")
    standards = safe_path(root, doc) / "standards"
    bundles = []
    ids, paths = set(), []
    for item in data["bundles"]:
        if (not isinstance(item, dict) or set(item) - {
                "id", "path", "role", "entrypoint", "remote", "branch"}
                or not {"id", "path", "role", "entrypoint"} <= set(item)):
            raise StandardsError("invalid_bundle")
        bundle = Bundle(**item)
        if (not isinstance(bundle.id, str) or not re.fullmatch(r"[a-z][a-z0-9-]*", bundle.id)
                or bundle.id == "local" or bundle.id in ids
                or bundle.role not in ("common", "project")):
            raise StandardsError("invalid_bundle_identity")
        path = safe_path(root, bundle.path)
        if standards not in path.parents:
            raise StandardsError("bundle_outside_standards")
        folded = path.as_posix().casefold().rstrip("/")
        if any(folded == old or folded.startswith(old + "/")
               or old.startswith(folded + "/") for old in paths):
            raise StandardsError("overlapping_bundle")
        safe_path(path, bundle.entrypoint)
        if bundle.remote is not None:
            github_remote(bundle.remote)
            branch_name(bundle.branch)
        elif bundle.branch is not None:
            raise StandardsError("internal_branch_not_supported")
        ids.add(bundle.id)
        paths.append(folded)
        bundles.append(bundle)
    return Registry(root, doc, tuple(bundles), digest(raw))


def git(root: Path, args: Sequence[str], *, env: Optional[Dict[str, str]] = None) -> bytes:
    """Run explicit argv; never expose command output on failure."""
    try:
        result = subprocess.run(
            ["git", "-C", str(root), *args], stdout=subprocess.PIPE,
            stderr=subprocess.PIPE, env=env, timeout=60, check=False,
        )
    except (OSError, subprocess.TimeoutExpired) as error:
        raise execution_error("git_unavailable", "git_command", error=error) from None
    if result.returncode:
        raise execution_error("git_failed", "git_command", returncode=result.returncode,
                              stderr=result.stderr)
    return result.stdout


def bundle_by_id(registry: Registry, identity: str) -> Bundle:
    for bundle in registry.bundles:
        if bundle.id == identity:
            return bundle
    raise StandardsError("unknown_bundle")


def repository_path(registry: Registry, bundle: Bundle) -> Path:
    path = safe_path(registry.root, bundle.path)
    if not path.is_dir():
        raise StandardsError("bundle_missing")
    top = Path(os.fsdecode(git(path, ["rev-parse", "--show-toplevel"])).strip()).resolve()
    expected = path if bundle.remote else registry.root
    if top != expected:
        raise StandardsError("repository_mismatch")
    if bundle.remote:
        remote = git(path, ["remote", "get-url", "origin"]).decode().strip()
        if github_remote(remote).casefold() != github_remote(bundle.remote).casefold():
            raise StandardsError("remote_mismatch")
    return expected


def external_boundaries(registry: Registry) -> Tuple[Path, ...]:
    return tuple(safe_path(registry.root, b.path) for b in registry.bundles if b.remote)


def owned_source(repo: Path, relative: str, boundaries: Sequence[Path]) -> Path:
    source = safe_path(repo, relative)
    if any(source == boundary or boundary in source.parents for boundary in boundaries):
        raise StandardsError("source_repository_mismatch")
    return source


def bundle_route(registry: Registry, identity: str) -> list[Tuple[Registry, Bundle]]:
    """Resolve each path component using its immediate owner's registry."""
    if not isinstance(identity, str):
        raise StandardsError("unknown_bundle")
    ancestors = root_origins(registry)
    parts = identity.split("/")
    route = []
    for index, name in enumerate(parts):
        bundle = bundle_by_id(registry, name)
        if bundle.remote:
            remote = github_remote(bundle.remote).casefold()
            if remote in ancestors:
                raise StandardsError("connection_cycle", details={"bundle": identity})
            ancestors.add(remote)
        route.append((registry, bundle))
        if index == len(parts) - 1:
            return route
        if not bundle.remote:
            raise StandardsError("external_repository_required")
        child = load_registry(repository_path(registry, bundle))
        route_digest = digest((registry.digest + "/" + name + "/" + child.digest).encode())
        registry = replace(child, digest=route_digest)
    raise StandardsError("unknown_bundle")


def resolve_bundle(registry: Registry, identity: str) -> Tuple[Registry, Bundle]:
    return bundle_route(registry, identity)[-1]


def root_origins(registry: Registry) -> set:
    """Include the consuming repository when following a connection back to it."""
    if not (registry.root / ".git").exists():
        return set()
    if b"origin" not in git(registry.root, ["remote"]).splitlines():
        return set()
    origin = os.fsdecode(git(registry.root, ["remote", "get-url", "origin"])).strip().casefold()
    for prefix in ("git@github.com:", "ssh://git@github.com/"):
        if origin.startswith(prefix):
            origin = "https://github.com/" + origin[len(prefix):]
    return {origin.removesuffix(".git")}


def resolve_git_owner(registry: Registry, identity: str) -> Tuple[Registry, Bundle]:
    """An internal scope inside A still uses A's origin when consumed through C."""
    return route_git_owner(bundle_route(registry, identity))


def route_git_owner(route: Sequence[Tuple[Registry, Bundle]]) -> Tuple[Registry, Bundle]:
    owner, bundle = route[-1]
    if bundle.remote or len(route) == 1:
        return owner, bundle
    parent, mount = route[-2]
    entrypoint = (Path(bundle.path) / bundle.entrypoint).as_posix()
    return replace(parent, digest=owner.digest), replace(mount, entrypoint=entrypoint)


def connection_tree(registry: Registry, bundles: Sequence[Bundle], *, clone: bool) -> list:
    """Keep ancestry per path so siblings can legitimately share an origin."""
    entries = []
    origins = root_origins(registry) if any(b.remote for b in bundles) else set()
    pending = [(registry, b, b.id, origins) for b in reversed(bundles)]
    while pending:
        owner, bundle, identity, ancestors = pending.pop()
        entry = asdict(bundle)
        entry["id"] = identity
        entry["path"] = (owner.root / bundle.path).relative_to(registry.root).as_posix()
        entries.append(entry)
        try:
            origin = github_remote(bundle.remote).casefold() if bundle.remote else None
            if origin in ancestors:
                raise StandardsError("connection_cycle")
            if clone and bundle.remote:
                entry["clone"] = prepare_clone(owner, bundle, approved=True,
                                               nested=owner.root != registry.root)
            repo = repository_path(owner, bundle)
            source = safe_path(safe_path(owner.root, bundle.path), bundle.entrypoint)
            entry.update(repository=str(repo), local_entrypoint=str(source),
                         status="available" if source.is_file() else "entrypoint_missing")
            if origin:
                children = load_registry(repo)
                pending.extend((children, child, identity + "/" + child.id, ancestors | {origin})
                               for child in reversed(children.bundles))
        except StandardsError as error:
            entry["status"] = str(error)
            if error.details:
                entry["details"] = error.details
        except (ValueError, OSError):
            entry["status"] = "connection_unreadable"
    return entries


def inspect(registry: Registry) -> Dict[str, Any]:
    entries = connection_tree(registry, registry.bundles, clone=False)
    return {"registry_digest": registry.digest, "document_root": registry.document_root,
            "bundles": entries, "foundation_acceptance": "requires_source_review"}


def prepare_clone(registry: Registry, bundle: Bundle, *, approved: bool, nested: bool = False) -> str:
    """Prepare only the registered destination. Failed clones remain for explicit recovery."""
    if not approved:
        raise StandardsError("approval_required")
    if bundle.remote is None:
        raise StandardsError("not_external")
    top = os.fsdecode(git(registry.root, ["rev-parse", "--show-toplevel"])).strip()
    if Path(top).resolve() != registry.root:
        raise StandardsError("repository_mismatch")
    path = safe_path(registry.root, bundle.path)
    existing = path.exists()
    if existing:
        repository_path(registry, bundle)
    if git(registry.root, ["ls-files", "-z", "--", bundle.path]):
        raise StandardsError("tracked_path_requires_migration")
    if nested:
        # Dependency checkout is local setup, not an edit to the parent standard's sources.
        git_dir = registry.root / ".git"
        if not git_dir.is_dir() or git_dir.is_symlink():
            raise StandardsError("nested_git_directory_required")
        ignore = safe_path(git_dir, "info/exclude")
        ignore.parent.mkdir(exist_ok=True)
    else:
        ignore = safe_path(registry.root, ".gitignore")
    before = ignore.read_bytes() if ignore.exists() else b""
    line = ("/" + bundle.path.rstrip("/") + "/").encode()
    if line not in before.splitlines():
        separator = b"\n" if before and not before.endswith(b"\n") else b""
        with ignore.open("ab") as stream:
            stream.write(separator + line + b"\n")
    if not existing:
        path.parent.mkdir(parents=True, exist_ok=True)
        from github_workflow import secure_environment
        env = secure_environment(interactive=False)
        git(registry.root, ["-c", "credential.helper=", "-c", "credential.helper=manager",
            "clone", "--single-branch", "--branch", bundle.branch, "--",
            bundle.remote, str(path)], env=env)
    repository_path(registry, bundle)
    if not git(registry.root, ["check-ignore", "--", bundle.path]):
        raise StandardsError("parent_ignore_failed")
    return "reused" if existing else "cloned"


def git_paths(repo: Path, args: Sequence[str]) -> set[str]:
    return {os.fsdecode(path) for path in git(repo, args).split(b"\0") if path}


def last_path_change(repo: Path, revision: str, path: str) -> Dict[str, str]:
    """Last first-parent change to this literal path in available local history."""
    try:
        raw = git(repo, ["log", "--first-parent", "-1", "--no-renames", "--name-status", "-z",
                         "--format=%H%x09%cI", revision, "--", ":(literal)" + path])
    except StandardsError:
        return {"status": "unavailable"}
    if not raw:
        return {"status": "not_found"}
    header, change, *_ = raw.split(b"\0")
    commit, date = header.decode("ascii").split("\t")
    return {"status": "observed", "commit": commit, "committed_at": date,
            "change": change.strip().decode("ascii")}


def snapshot(registry: Registry, bundle: Bundle, relevant: Sequence[str], *, task: str,
             previous: Optional[Dict[str, Any]] = None, fetch: bool = False,
             allow_local_task: Optional[str] = None, identity: Optional[str] = None,
             account: Optional[str] = None) -> Dict[str, Any]:
    """List changes before reading only selected source bytes; never pull or merge."""
    if not isinstance(task, str) or not task:
        raise StandardsError("task_required")
    repo = repository_path(registry, bundle)
    head = git(repo, ["rev-parse", "HEAD"]).decode().strip()
    branch = git(repo, ["branch", "--show-current"]).decode().strip()
    remote_head, remote_state = None, "not_checked"
    remote_diagnostic = None
    if bundle.remote and fetch:
        try:
            from github_workflow import secure_environment
            environment = secure_environment(interactive=False)
            if account is not None:
                from github_workflow import credential
                environment = credential(repo, interactive=False, account=account)
            git(repo, ["-c", "credential.helper=", "-c", "credential.helper=manager",
                       "fetch", "--no-tags", "origin", "refs/heads/" + bundle.branch],
                env=environment)
            remote_head = git(repo, ["rev-parse", "FETCH_HEAD"]).decode().strip()
            remote_state = "checked"
        except StandardsError as error:
            remote_state = "unavailable"
            remote_diagnostic = envelope(error=error)["diagnostics"][0]
    elif not bundle.remote:
        remote_state = "internal"
    same = bool(previous and previous.get("task") == task
                and previous.get("registry_digest") == registry.digest
                and previous.get("bundle") == (identity or bundle.id) and previous.get("branch") == branch
                and previous.get("repository") == str(repo))
    baseline = previous.get("head") if same else head
    if not isinstance(baseline, str) or not re.fullmatch(r"[0-9a-f]{40,64}", baseline):
        raise StandardsError("invalid_baseline")
    prefix = "" if bundle.remote else bundle.path.rstrip("/") + "/"
    def in_bundle(name: str) -> bool:
        relative = name[len(prefix):] if name.startswith(prefix) else ""
        return bool(relative) and relative.split("/")[0] not in {"works", "state", ".git"}
    diff = ["diff", "--no-renames", "--name-only", "-z"]
    local_queries = {
        "staged_paths": [*diff, "--cached", head, "--"],
        "unstaged_paths": [*diff, "--"],
        "untracked_paths": ["ls-files", "--others", "--exclude-standard", "-z"],
    }
    local_changes = {
        key: sorted(path for path in git_paths(repo, args) if in_bundle(path))
        for key, args in local_queries.items()
    }
    changed = set().union(*local_changes.values())
    if baseline != head:
        changed.update(path for path in git_paths(repo, [*diff, baseline, head, "--"])
                       if in_bundle(path))
    upstream_changes = []
    if remote_head:
        upstream_changes = sorted(path for path in git_paths(repo, [*diff, head, remote_head, "--"])
                                  if in_bundle(path))
    applied = {}
    boundaries = external_boundaries(load_registry(repo) if bundle.remote else registry)
    for relative in relevant:
        path = owned_source(repo, relative, boundaries)
        if not in_bundle(relative):
            raise StandardsError("source_outside_bundle")
        applied[relative] = digest(path.read_bytes()) if path.is_file() else None
    missing = {name for name, value in applied.items() if value is None}
    entrypoint = prefix + bundle.entrypoint
    if entrypoint not in applied and not owned_source(repo, entrypoint, boundaries).is_file():
        missing.add(entrypoint)
    old_applied = previous.get("applied", {}) if same else {}
    if not isinstance(old_applied, dict):
        raise StandardsError("invalid_baseline")
    reread = sorted(name for name, value in applied.items() if old_applied.get(name) != value)
    # Include deletions and reverted local edits captured in the previous application.
    reread = sorted(set(reread) | (set(old_applied) - set(applied)))
    blocked_remote = bundle.remote and remote_state != "checked" and allow_local_task != task
    decision = ("ask_local" if blocked_remote else "review_remote" if upstream_changes
                else "review_changes" if changed or reread or not same else "unchanged")
    if missing:
        decision = "blocked_missing_source"
    evidence = {}
    if missing:
        evidence["source_history"] = {path: last_path_change(repo, head, path)
                                      for path in sorted(missing)}
    if same and set(old_applied) == set(applied):
        observed = (previous.get("open_prs") if previous.get("pr_state") == "checked"
                    else previous.get("last_checked_open_prs"))
        if isinstance(observed, list):
            evidence["last_checked_open_prs"] = observed
    return {"schema_version": 1, "task": task, "bundle": identity or bundle.id,
            "remote_diagnostic": remote_diagnostic,
            "registry_digest": registry.digest, "repository": str(repo), "branch": branch,
            "head": head, "remote_head": remote_head, "remote_state": remote_state,
            "applied": applied, "missing_sources": sorted(missing), **local_changes, **evidence,
            "changed_paths": sorted(changed), "reread_paths": reread,
            "remote_changed_paths": sorted(upstream_changes), "decision": decision,
            "local_permission_task": task if allow_local_task == task else None}


def envelope(data: Any = None, error: Any = None) -> Dict[str, Any]:
    diagnostic = {"code": str(error), "severity": "error"} if error else None
    if isinstance(error, StandardsError) and error.details:
        diagnostic["details"] = error.details
    return {"schema_version": 1, "status": "fail" if error else "pass", "data": data,
            "diagnostics": [diagnostic] if diagnostic else [],
            "summary": {"errors": int(error is not None), "warnings": 0}}


def check_open_prs(result: Dict[str, Any], route: Sequence[Tuple[Registry, Bundle]], sources: Sequence[str],
                   account: Optional[str], previous: Optional[Dict[str, Any]]) -> None:
    """Extend a Git snapshot without conflating Git fetch with PR visibility."""
    from github_workflow import route_pr_changes
    result.update(route_pr_changes(route, Path(result["repository"]), sources, account))
    candidates = result["open_prs"]
    if result["pr_state"] == "checked":
        observed = result.pop("last_checked_open_prs", None)
        if observed is not None and observed != candidates:
            result["pr_candidates_changed"] = True
            keys = ("repository", "base", "number")
            current = {tuple(pr[key] for key in keys) for pr in candidates}
            result["departed_prs"] = [
                {key: pr[key] for key in keys} for pr in observed
                if isinstance(pr, dict) and all(isinstance(pr.get(k), (str, int)) for k in keys)
                and tuple(pr[key] for key in keys) not in current]
    if result["pr_state"] == "unavailable" and result["local_permission_task"] != result["task"]:
        result["decision"] = "ask_local"
    elif (candidates or result.get("pr_candidates_changed")) and result["decision"] != "ask_local":
        result["decision"] = "review_remote"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--document-root")
    parser.add_argument("operation", choices=("inspect", "clone", "check"))
    parser.add_argument("--bundle")
    parser.add_argument("--approved", action="store_true")
    parser.add_argument("--task")
    parser.add_argument("--source", action="append", default=[])
    parser.add_argument("--previous", type=Path)
    parser.add_argument("--fetch", action="store_true")
    parser.add_argument("--open-prs", action="store_true")
    parser.add_argument("--account")
    parser.add_argument("--allow-local-task")
    args = parser.parse_args()
    try:
        registry = load_registry(args.root, args.document_root)
        if args.operation == "inspect":
            result = inspect(registry)
        else:
            if args.operation == "clone":
                if not args.approved:
                    raise StandardsError("approval_required")
                bundle = bundle_by_id(registry, args.bundle)
                if not bundle.remote:
                    raise StandardsError("not_external")
                tree = connection_tree(registry, (bundle,), clone=True)
                # A newly created repository can be cloned before Author supplies its entrypoint.
                failures = [entry for entry in tree
                            if entry["status"] not in {"available", "entrypoint_missing"}]
                if failures:
                    failure = failures[0]
                    raise StandardsError(failure["status"], details={
                        **failure.get("details", {}), "bundle": failure["id"], "connections": tree})
                result = tree[0]["clone"] if len(tree) == 1 else {"connections": tree}
            else:
                route = bundle_route(registry, args.bundle)
                registry, bundle = route_git_owner(route)
                if args.open_prs and not args.fetch:
                    raise StandardsError("remote_check_scope_required")
                previous = decode_json(args.previous.read_text()) if args.previous else None
                if isinstance(previous, dict) and "data" in previous:
                    previous = previous["data"]
                if previous is not None and not isinstance(previous, dict):
                    raise StandardsError("invalid_baseline")
                result = snapshot(registry, bundle, args.source, task=args.task,
                                  previous=previous, fetch=args.fetch,
                                  allow_local_task=args.allow_local_task, identity=args.bundle,
                                  account=args.account)
                if result["missing_sources"]:
                    print(json.dumps(envelope(result, "required_source_missing"), ensure_ascii=False))
                    return 1
                if args.open_prs:
                    check_open_prs(result, route, args.source, args.account, previous)
        print(json.dumps(envelope(result), ensure_ascii=False))
        return 0
    except (StandardsError, OSError, ValueError) as error:
        code = error if isinstance(error, StandardsError) else "invalid_input"
        print(json.dumps(envelope(error=code)))
        return 1


if __name__ == "__main__":
    # The GitHub adapter imports this error type during CLI execution as well.
    # Keep one module identity so remote failures reach the task-local fallback path.
    import sys
    sys.modules.setdefault("standards_runtime", sys.modules[__name__])
    raise SystemExit(main())
