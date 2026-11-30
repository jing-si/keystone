#!/usr/bin/env python3
# keystone: id=key.runtime.github-workflow.package.coordinator kind=output_artifact artifact_kind=code locator.symbol=main produced_from=key.work.r029-c.implementation.order governed_by=key.standard.project refs=key.standard.project.std-keystone-067
"""Task-scoped GitHub operations using GCM's OS store, without global setup."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from typing import Any, Dict, Optional, Sequence, Tuple
from urllib.parse import urlencode

SCRIPT_ROOT = Path(__file__).resolve().parent
if str(SCRIPT_ROOT) not in sys.path:
    sys.path.insert(0, str(SCRIPT_ROOT))

from standards_runtime import (
    Bundle, Registry, StandardsError, branch_name, decode_json, envelope, git, github_remote,
    load_registry, parse_registry, repository_path, execution_error, resolve_git_owner, safe_path,
)

REGISTRY_FILE = ".keystone/standards.json"


def secure_environment(*, interactive: bool, platform: Optional[str] = None) -> Dict[str, str]:
    """Pin a secure store; unsupported platforms fail rather than falling back."""
    platform = platform or sys.platform
    store = {"darwin": "keychain", "win32": "wincredman"}.get(platform)
    if store is None:
        raise StandardsError("secure_store_platform_unsupported")
    environment = {key: value for key, value in os.environ.items()
                   if not key.startswith(("GCM_", "GIT_TRACE", "GIT_CONFIG_", "GH_"))
                   and key not in {"GITHUB_TOKEN", "GITHUB_ENTERPRISE_TOKEN"}}
    environment.update(GCM_CREDENTIAL_STORE=store, GCM_PROVIDER="github",
                       GCM_GITHUB_AUTHMODES="browser", GCM_TRACE="0",
                       GCM_TRACE_SECRETS="0", GCM_INTERACTIVE="true" if interactive else "false",
                       GIT_TERMINAL_PROMPT="0", GH_PROMPT_DISABLED="1", GH_HOST="github.com")
    return environment


def run(args: Sequence[str], *, cwd: Path, env: Dict[str, str],
        input_text: Optional[str] = None, timeout: int = 60,
        stage: str = "github_command") -> str:
    try:
        result = subprocess.run(list(args), cwd=str(cwd), env=env, input=input_text,
                                text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                timeout=timeout, check=False)
    except (OSError, subprocess.TimeoutExpired) as error:
        raise execution_error("github_tool_unavailable", stage, error=error) from None
    if result.returncode:
        # Tool output can contain credentials, URLs or user-controlled terminal sequences.
        raise execution_error("github_operation_failed", stage, returncode=result.returncode,
                              stderr=result.stderr)
    return result.stdout


def credential(repo: Path, *, interactive: bool, account: Optional[str] = None) -> Dict[str, str]:
    environment = secure_environment(interactive=interactive)
    if account is not None and not re.fullmatch(r"[A-Za-z0-9-]+", account):
        raise StandardsError("invalid_account")
    request = "protocol=https\nhost=github.com\n"
    if account:
        request += "username=" + account + "\n"
    output = run(["git", "-c", "credential.trace=false", "-c", "credential.traceSecrets=false",
                  "credential-manager", "get"], cwd=repo, env=environment,
                 input_text=request + "\n", timeout=300 if interactive else 60,
                 stage="credential_acquire" if interactive else "credential_read")
    fields = dict(line.split("=", 1) for line in output.splitlines() if "=" in line)
    if not fields.get("password") or not fields.get("username"):
        raise StandardsError("credential_unavailable")
    if account and fields["username"].casefold() != account.casefold():
        raise StandardsError("account_mismatch")
    if interactive:
        # Git normally approves after successful authentication; persist through the pinned store.
        payload = ("protocol=https\nhost=github.com\nusername=" + fields["username"]
                   + "\npassword=" + fields["password"] + "\n\n")
        run(["git", "-c", "credential.trace=false", "-c", "credential.traceSecrets=false",
             "credential-manager", "store"], cwd=repo, env=environment, input_text=payload,
             stage="credential_store")
    environment["GH_TOKEN"] = fields["password"]
    # Git and gh must use the same selected account without changing global helpers.
    environment.update(GIT_CONFIG_COUNT="1", GIT_CONFIG_KEY_0="credential.https://github.com.username",
                       GIT_CONFIG_VALUE_0=fields["username"])
    return environment


def gh_json(repo: Path, args: Sequence[str], environment: Dict[str, str]) -> Any:
    try:
        return json.loads(run(["gh", *args], cwd=repo, env=environment, stage="github_api"))
    except ValueError as error:
        if isinstance(error, StandardsError):
            raise
        raise StandardsError("invalid_github_response") from error


def check_tools(repo: Path, environment: Dict[str, str]) -> None:
    """Check executable availability in the same subprocess path; not network readiness."""
    for stage, args in (("tool_git", ["git", "--version"]),
                        ("tool_gcm", ["git", "credential-manager", "--version"]),
                        ("tool_gh", ["gh", "--version"])):
        run(args, cwd=repo, env=environment, stage=stage)


def paged_rows(repo: Path, endpoint: str, fields: str, environment: Dict[str, str]) -> list:
    # gh applies the filter to each page. @json emits one compact record per line.
    output = run(["gh", "api", "--paginate", endpoint, "--jq", ".[] | " + fields + " | @json"],
                 cwd=repo, env=environment, stage="github_api")
    try:
        rows = [json.loads(line) for line in output.split("\n") if line.strip()]
    except ValueError:
        raise StandardsError("invalid_github_response") from None
    if not all(isinstance(row, dict) for row in rows):
        raise StandardsError("invalid_github_response")
    return rows


def connection_changed(repo: Path, slug: str, pull: dict, connection_id: str,
                       environment: Dict[str, str]) -> Optional[bool]:
    """Compare the watched entry across the PR diff. None means evidence is incomplete."""
    base, head = pull.get("base"), pull.get("head")
    def valid_sha(value: Any) -> bool:
        return isinstance(value, str) and re.fullmatch(r"[0-9a-f]{40}", value) is not None

    if not valid_sha(base) or not valid_sha(head):
        return None
    try:
        endpoint = f"repos/{slug}/compare/{base}...{head}?per_page=1"
        comparison = gh_json(repo, ["api", endpoint, "--jq", "{sha: .merge_base_commit.sha}"],
                             environment)
        if not isinstance(comparison, dict) or not valid_sha(comparison.get("sha")):
            return None
        entries = []
        for revision in (comparison["sha"], head):
            endpoint = f"repos/{slug}/contents/{REGISTRY_FILE}?ref={revision}"
            raw = run(["gh", "api", endpoint, "-H", "Accept: application/vnd.github.raw+json"],
                      cwd=repo, env=environment, stage="github_api")
            registry = parse_registry(repo, raw.encode())
            entry = next((b for b in registry.bundles if b.id == connection_id), None)
            entries.append((registry.document_root, entry))
        if all(entry is None for _, entry in entries):
            return None
        return entries[0] != entries[1]
    except (ValueError, OSError, RecursionError):
        return None


def open_pr_changes(repo: Path, bundle: Bundle, sources: Any, environment: Dict[str, str],
                    *, connection_id: Optional[str] = None) -> list:
    """Inspect path metadata including the old side of renames, without reading PR bodies."""
    if not isinstance(sources, list) or (not sources and connection_id is None):
        raise StandardsError("explicit_sources_required")
    for source in sources:
        safe_path(repo, source)
    watch = set(sources) | {REGISTRY_FILE}
    if connection_id is None:
        watch.add(bundle.entrypoint)
    slug = github_remote(bundle.remote).removeprefix("https://github.com/")
    endpoint = "repos/" + slug + "/pulls"
    query = urlencode({"base": bundle.branch, "state": "open", "per_page": 100})
    pulls = paged_rows(repo, endpoint + "?" + query, "{number, head: .head.sha, base: .base.sha}",
                       environment)
    candidates = []
    for pull in pulls:
        number = pull.get("number")
        if type(number) is not int or number < 1 or not isinstance(pull.get("head"), str):
            raise StandardsError("invalid_github_response")
        files = paged_rows(repo, f"{endpoint}/{number}/files?per_page=100",
                           "{filename, previous_filename}", environment)
        touched = set()
        for row in files:
            if not isinstance(row.get("filename"), str):
                raise StandardsError("invalid_github_response")
            touched.add(row["filename"])
            if isinstance(row.get("previous_filename"), str):
                touched.add(row["previous_filename"])
        matches = watch & touched
        # GitHub caps the files endpoint at 3000. Unknown coverage is a candidate.
        limited = len(files) >= 3000
        if connection_id is not None and REGISTRY_FILE in matches and REGISTRY_FILE not in sources:
            changed = connection_changed(repo, slug, pull, connection_id, environment)
            if changed is False:
                matches.remove(REGISTRY_FILE)
            elif changed is None:
                limited = True
        if matches or limited:
            candidates.append(dict(number=number, head=pull["head"], paths=sorted(matches),
                                   coverage_limited=limited))
    return candidates


def route_pr_changes(route: Sequence[Tuple[Registry, Bundle]], source_repo: Path,
                     sources: Sequence[str], account: Optional[str]) -> Dict[str, Any]:
    """Check each declaring repository once, then the repository owning the selected sources."""
    scopes = []
    mount = None
    for owner, child in route:
        watched = [] if child.remote else [*sources, f"{child.path}/{child.entrypoint}"]
        scopes.append((owner.root, mount, watched, child.id))
        mount = child
    if mount.remote:
        scopes.append((source_repo, mount, list(sources) or [mount.entrypoint], None))

    candidates, failures = [], []
    checked = False
    for repo, bundle, watched, connection_id in scopes:
        try:
            if bundle is None:
                if not (repo / ".git").exists() or b"origin" not in git(repo, ["remote"]).splitlines():
                    continue
                remote = github_remote(os.fsdecode(git(repo, ["remote", "get-url", "origin"])).strip())
            environment = credential(repo, interactive=False, account=account)
            if bundle is None:
                slug = remote.removeprefix("https://github.com/")
                info = gh_json(repo, ["api", "repos/" + slug], environment)
                if not isinstance(info, dict):
                    raise StandardsError("invalid_github_response")
                bundle = Bundle("local", ".", "project", ".", remote,
                                branch_name(info.get("default_branch")))
            slug = github_remote(bundle.remote).removeprefix("https://github.com/")
            found = open_pr_changes(repo, bundle, watched, environment, connection_id=connection_id)
            candidates.extend(dict(pr, repository=slug, base=bundle.branch) for pr in found)
            checked = True
        except StandardsError as error:
            failures.append(dict(envelope(error=error)["diagnostics"][0], repository=str(repo)))
    if failures:
        return dict(pr_state="unavailable", open_prs=candidates, pr_diagnostic=failures[0],
                    pr_diagnostics=failures)
    return dict(pr_state="checked" if checked else "not_applicable", open_prs=candidates)


def verify_authentication(repo: Path, request: Dict[str, Any]) -> Dict[str, Any]:
    """Verify saved credentials using a new GCM process, then the GitHub identity API."""
    check_tools(repo, secure_environment(interactive=False))
    account = request.get("account")
    if request["operation"] == "login":
        acquired = credential(repo, interactive=True, account=account)
        account = acquired["GIT_CONFIG_VALUE_0"]
        del acquired
    environment = credential(repo, interactive=False, account=account)
    user = gh_json(repo, ["api", "user"], environment)
    if not isinstance(user, dict) or not isinstance(user.get("login"), str):
        raise StandardsError("invalid_github_response")
    if user["login"].casefold() != environment["GIT_CONFIG_VALUE_0"].casefold():
        raise StandardsError("account_mismatch")
    return {"status": "authenticated", "account": user["login"],
            "storage": environment["GCM_CREDENTIAL_STORE"],
            "credential_reuse_verified": True, "github_api": "verified",
            "git_transport": "not_checked"}


def require_head(repo: Path, expected: str, branch: str) -> None:
    if not isinstance(expected, str) or not re.fullmatch(r"[0-9a-f]{40,64}", expected):
        raise StandardsError("expected_head_required")
    branch_name(branch)
    if git(repo, ["rev-parse", "HEAD"]).decode().strip() != expected:
        raise StandardsError("head_changed")
    if git(repo, ["branch", "--show-current"]).decode().strip() != branch:
        raise StandardsError("branch_mismatch")
    if git(repo, ["status", "--porcelain", "--untracked-files=normal"]):
        raise StandardsError("local_changes_require_review")


def repository_operation(repo: Path, bundle: Bundle, request: Dict[str, Any],
                         environment: Dict[str, str]) -> Dict[str, Any]:
    """Create one explicit remote or inspect it after an uncertain creation result."""
    slug = github_remote(bundle.remote).removeprefix("https://github.com/")
    owner, name = slug.split("/")
    operation = request["operation"]
    if operation == "repo-create":
        owner_type = request.get("owner_type")
        visibility = request.get("visibility")
        if owner_type not in {"user", "organization"} or visibility not in {"private", "public"}:
            raise StandardsError("repository_creation_scope_required")
        if owner_type == "user":
            user = gh_json(repo, ["api", "user"], environment)
            if (not isinstance(user, dict)
                    or str(user.get("login", "")).casefold() != owner.casefold()):
                raise StandardsError("repository_owner_mismatch")
            endpoint = "user/repos"
        else:
            endpoint = "orgs/" + owner + "/repos"
        args = ["api", "--method", "POST", endpoint, "-f", "name=" + name,
                "-F", "private=" + str(visibility == "private").lower(), "-F", "auto_init=true"]
    else:
        args = ["api", "repos/" + slug]
    response = gh_json(repo, args, environment)
    if (not isinstance(response, dict)
            or str(response.get("full_name", "")).casefold() != slug.casefold()
            or type(response.get("private")) is not bool):
        raise StandardsError("invalid_github_response")
    actual_branch = branch_name(response.get("default_branch"))
    visibility = "private" if response["private"] else "public"
    status = "created" if operation == "repo-create" else "observed"
    if operation == "repo-create" and visibility != request["visibility"]:
        status = "created_needs_visibility_review"
    elif actual_branch != bundle.branch:
        status += "_needs_branch_review"
    return {"task": request["task"], "bundle": bundle.id, "operation": operation,
            "status": status, "remote": bundle.remote, "branch": actual_branch,
            "visibility": visibility, "standards_ready": False}


def execute(root: Path, request: Dict[str, Any]) -> Dict[str, Any]:
    """One repository operation. Caller owns human scope approval and semantic review."""
    allowed = {"task", "approved_task", "bundle", "operation", "branch", "expected_head",
               "expected_base", "pr", "title", "body_file", "method", "account", "remote", "base",
               "owner_type", "visibility", "sources"}
    if not isinstance(request, dict) or set(request) - allowed:
        raise StandardsError("invalid_request")
    task = request.get("task")
    if not isinstance(task, str) or not task or request.get("approved_task") != task:
        raise StandardsError("task_approval_required")
    registry = load_registry(root)
    operation = request.get("operation")
    if operation not in {"login", "push", "sync", "pr-create", "pr-status", "merge",
                         "repo-create", "repo-status", "auth-check", "pr-changes"}:
        raise StandardsError("unsupported_operation")
    if operation == "repo-create" and (
            request.get("owner_type") not in {"user", "organization"}
            or request.get("visibility") not in {"private", "public"}):
        raise StandardsError("repository_creation_scope_required")
    if request.get("bundle") == "local":
        if operation in {"repo-create", "repo-status"}:
            raise StandardsError("external_repository_required")
        actual_root = Path(git(registry.root, ["rev-parse", "--show-toplevel"]).decode().strip())
        if actual_root.resolve() != registry.root:
            raise StandardsError("repository_mismatch")
        remote = github_remote(request.get("remote"))
        base = branch_name(request.get("base"))
        actual = git(registry.root, ["remote", "get-url", "origin"]).decode().strip()
        if github_remote(actual) != remote:
            raise StandardsError("remote_mismatch")
        bundle = Bundle("local", ".", "project", ".", remote, base)
        repo = registry.root
    else:
        registry, bundle = resolve_git_owner(registry, request.get("bundle"))
        if not bundle.remote:
            raise StandardsError("external_repository_required")
        repo = (registry.root if operation in {"repo-create", "repo-status"}
                or (operation in {"login", "auth-check"}
                    and not (registry.root / bundle.path).exists())
                else repository_path(registry, bundle))
    slug = github_remote(bundle.remote).removeprefix("https://github.com/")
    result = {"task": task, "bundle": request["bundle"], "operation": operation}
    if operation in {"login", "auth-check"}:
        return dict(result, **verify_authentication(repo, request))
    if operation not in {"pr-status", "pr-changes", "repo-create", "repo-status"}:
        require_head(repo, request.get("expected_head"), request.get("branch"))
    if operation == "push":
        target = git(repo, ["remote", "get-url", "--push", "origin"]).decode().strip()
        if github_remote(target) != github_remote(bundle.remote):
            raise StandardsError("push_remote_mismatch")
    environment = credential(repo, interactive=False, account=request.get("account"))
    if operation == "pr-changes":
        return dict(result, status="observed", open_prs=open_pr_changes(
            repo, bundle, request.get("sources"), environment))
    if operation in {"repo-create", "repo-status"}:
        return repository_operation(repo, bundle, request, environment)
    if operation == "pr-status":
        return dict(result, status="observed", pr=pr_view(repo, slug, request.get("pr"), environment))
    branch = request.get("branch")
    head = request.get("expected_head")
    git_prefix = ["-c", "credential.helper=", "-c", "credential.helper=manager",
                  "-c", "credential.trace=false", "-c", "credential.traceSecrets=false"]
    if operation == "push":
        require_head(repo, head, branch)
        git(repo, [*git_prefix, "push", "origin", "HEAD:refs/heads/" + branch], env=environment)
        return dict(result, status="pushed", head=head)
    if operation == "sync":
        if branch != bundle.branch:
            raise StandardsError("sync_target_mismatch")
        git(repo, [*git_prefix, "fetch", "--no-tags", "origin", "refs/heads/" + branch], env=environment)
        fetched = git(repo, ["rev-parse", "FETCH_HEAD"]).decode().strip()
        if fetched != request.get("expected_base"):
            raise StandardsError("remote_changed_review_required")
        require_head(repo, head, branch)
        # No conflict-resolution strategy or reset is ever selected by this helper.
        git(repo, ["merge", "--ff-only", fetched], env=environment)
        return dict(result, status="synced", head=fetched)
    if branch == bundle.branch:
        raise StandardsError("pr_branch_equals_base")
    if operation == "pr-create":
        advertised = git(repo, [*git_prefix, "ls-remote", "--heads", "origin",
                               "refs/heads/" + branch], env=environment).decode().split()
        if len(advertised) != 2 or advertised[0] != head:
            raise StandardsError("remote_changed_review_required")
        existing = gh_json(repo, ["pr", "list", "--repo", slug, "--head", branch,
                                "--base", bundle.branch, "--state", "open", "--json", "number,url"],
                           environment)
        if existing:
            if len(existing) != 1:
                raise StandardsError("ambiguous_pr")
            return dict(result, status="reused", pr=existing[0])
        body = Path(request.get("body_file", ""))
        if not body.is_file() or not isinstance(request.get("title"), str) or not request["title"]:
            raise StandardsError("pr_content_required")
        run(["gh", "pr", "create", "--repo", slug, "--head", branch, "--base", bundle.branch,
             "--title", request["title"], "--body-file", str(body.resolve())], cwd=repo, env=environment)
        return dict(result, status="created")
    pr = pr_view(repo, slug, request.get("pr"), environment)
    if pr["headRefName"] != branch or pr["baseRefName"] != bundle.branch:
        raise StandardsError("pr_scope_mismatch")
    if pr["headRefOid"] != head:
        raise StandardsError("remote_changed_review_required")
    if pr["state"] == "MERGED":
        return dict(result, status="already_merged", pr=pr)
    if (pr["state"] != "OPEN" or pr["headRefOid"] != head
            or pr["baseRefOid"] != request.get("expected_base")):
        raise StandardsError("remote_changed_review_required")
    if pr["mergeable"] != "MERGEABLE":
        raise StandardsError("conflict_or_unknown_ask_user")
    method = request.get("method")
    if method not in {"merge", "squash", "rebase"}:
        raise StandardsError("merge_policy_required")
    run(["gh", "pr", "merge", str(pr["number"]), "--repo", slug, "--" + method,
         "--match-head-commit", head], cwd=repo, env=environment)
    after = pr_view(repo, slug, pr["number"], environment)
    return dict(result, status="merged" if after["state"] == "MERGED" else "pending", pr=after)


def pr_view(repo: Path, slug: str, number: Any, environment: Dict[str, str]) -> Dict[str, Any]:
    if type(number) is not int or number <= 0:
        raise StandardsError("pr_number_required")
    fields = "number,url,state,headRefName,baseRefName,headRefOid,baseRefOid,mergeable"
    return gh_json(repo, ["pr", "view", str(number), "--repo", slug, "--json", fields], environment)


def completion(results: Sequence[Dict[str, Any]], *, task: str,
               expected_bundles: Sequence[str]) -> Dict[str, Any]:
    """Report partial success without inventing a distributed rollback."""
    expected = set(expected_bundles)
    seen = set()
    done, remaining = [], []
    for item in results:
        identity = item.get("bundle")
        valid = (identity in expected and identity not in seen and item.get("task") == task)
        if valid and item.get("status") in {"merged", "already_merged"}:
            done.append(item)
        else:
            remaining.append(item)
        seen.add(identity)
    remaining.extend({"task": task, "bundle": identity, "status": "missing"}
                     for identity in sorted(expected - seen))
    return {"complete": bool(expected) and not remaining,
            "completed": done, "remaining": remaining}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--request", required=True, type=Path)
    args = parser.parse_args()
    try:
        result = execute(args.root, decode_json(args.request.read_text()))
        print(json.dumps(envelope(result), ensure_ascii=False))
        return 0
    except (StandardsError, OSError, ValueError, KeyError, TypeError) as error:
        code = error if isinstance(error, StandardsError) else "invalid_input"
        print(json.dumps(envelope(error=code)))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
