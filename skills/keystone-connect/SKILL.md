---
name: keystone-connect
description: "Create and connect external GitHub standards repositories, check changes, bring updates into local clones, and submit changes through push, PR and policy-governed merge. Use for initial setup and ongoing standards collaboration; preserve source authoring and user conflict decisions."
---

<!-- keystone: id=key.skill.connect kind=output_artifact artifact_kind=skill_source governed_by=key.standard.skill.connect key.standard.project -->

# Keystone Connect

## Purpose and scope

Own the external standards repository lifecycle: create, connect, check, sync, publish and resume.
Use the package-local [connected standards contract](references/connected-standards.md) for registry,
GitHub authentication, command schemas, freshness decisions and partial-success rules. The package is
self-contained and needs no consuming-project skill standards or imports from another skill.
Apply its **User-facing instructions and choices** section when showing setup options, requesting
user action or resuming a connection. Name the repository selected for the current operation.

Preserve the caller's original request, current task, approved repository/branch/change scope and
resume point. Init owns project foundation; Author owns standards meaning and document indexes;
Main/Coordinator owns execution acceptance. Use those skills when available without requiring the
user to invoke them again. Do not invent accepted standards or claim foundation readiness from clone.
Reader and Linker may request context but remain read-only. Internal-only projects need no connection.

## Prepare one concrete operation

Inspect the resolved project root, applicable instructions, existing registry, Git ownership and local
changes. If project Git is absent, initialize it only within an explicit new-project setup request;
check that the directory is not already owned by a parent repository. Do not create a working GitHub
repository merely because external standards creation was requested.

Resolve the bundle ID, role (common/project), local path, entrypoint, remote and target branch.
For creation also resolve owner (personal/organization), repository name and public/private visibility.
Suggest private if unspecified, but obtain the actual publication choice before creating a remote.
Show the concrete target and effects; reuse authorization already given for this scope. Configuration
and helper approval fields are not host/user permissions. Missing tools require scoped setup, not a
silent global install or manual-token fallback.
For missing tools, follow the shared reference's "Missing tools: concrete installation offer" section.
Before asking to install, show verified actual release/source/version, absolute destination, exact
configuration changes, permissions, verification results and removal procedure. Never show a template
or promise to supply these details later. Distinguish temporary downloads from durable installation.
After approval, perform the scoped installation through permitted host tools, verify the same helper
execution path, and resume authentication/connection; manual installation is a fallback, not the default.

Write or extend `.keystone/standards.json` only in approved setup scope, preserving existing bundles.
Validate using `scripts/standards_runtime.py --root ROOT inspect`; absent clones or source entrypoints
are expected during setup, not a reason to fabricate source. Conflicting paths/remotes stop the
operation. Never convert tracked internal files or Git history during ordinary connection.

## Git preparation and project approval configuration

Follow the shared reference's "Git readiness and optional project approval settings" section for the
same local Git, tool, account and execution-policy preparation used by Init. When a project approval
change is requested or needed, present the actual target/current/proposed values and effects, obtain
scoped consent, then minimally patch only approval_policy, approvals_reviewer and sandbox_mode in the
project `.codex/config.toml`. Preserve existing granular-policy intent and all unrelated settings.
This separate option does not authorize global config, trust registration, broad network/filesystem
access, or changes to managed/host policy. Do not infer that writing config grants current permissions.
Validate the file and confirm effective policy in a new trusted session separately. Host write denial
requires its supported approval or a reviewed user-applied patch; never bypass it. Continue independent
permitted work and resume the original task after preparation. Do not conflate Git author identity,
GitHub login, tool installation and remote-write approvals.

## Create and connect

Before step 1, complete the shared reference's ordered Git preparation gate. This prerequisite applies
to direct invocation, Init handoff and resume; auth-check is not a substitute for tool preparation.

1. After preparation, use `auth-check` in the same execution context as subsequent work to check tools, saved-credential
   access and GitHub identity without requesting browser login. If authentication must be established,
   run the separately approved `login`; success requires a fresh noninteractive GCM read and API check.
   An auth-check failure is not automatically missing credentials: inspect its safe diagnostic first.
   Do not print tokens or use `gh auth login` fallback.
2. For an existing remote, use `repo-status` to inspect it, then approved `clone`. For a new remote,
   use `repo-create` with explicit owner type and visibility. Its README initialization creates a first
   commit; it does not create or accept project meaning. Never treat creation as a permission grant.
3. Compare returned default branch with the planned branch. If the user did not require a specific
   branch, align the new registry to the observed default within setup scope; otherwise ask before
   changing the plan. Never rename a remote branch automatically. Empty preexisting repositories need
   an explicitly scoped first-commit plan before branch clone; do not recreate them.
4. Clone under the registered standards directory. The clone helper checks reuse/identity and parent
   Git ignore. Verify the actual external Git root and parent exclusion. Preserve partial files.
5. Clone follows declared child registries recursively. Inspect the whole result and resume partial connections by rerunning the same top-level clone. Have Author write new standards or link the actual existing local entrypoint into the project's
   scope index/Context Map beneath its own internal highest-authority standard. Works/state
   remain in the current working project. Resume Init's foundation assessment or the original task.

On creation error, timeout, or lost response, inspect the same remote using `repo-status` before any
retry. An existing repository is a candidate for reviewed connection, not proof this request created
it. Never choose another name, delete a repository or roll back successful operations automatically.

## Check, bring updates, publish

At Step start/resume and before edits, use the shared change check with relevant source paths; read
only potentially relevant changed content. Use `check --fetch --open-prs` (or pair the Git check
with `pr-changes`) for the affected paths and
the connection registries along their route. Show merged changes separately from pending PRs;
the worker decides impact and whether to continue, use the proposal, or wait. Obtain a separate
worker choice before editing an external original. Main direct edits use the same condition. Failed remote
verification asks once whether local may be used for this task; wait for the answer. It does not
permit missing source or conflict resolution.

For bringing updates, inspect current head, branch, local changes and remote revision. Sync only the
reviewed base through the helper's ff-only operation. Preserve dirty files; do not auto-stash/reset.
Divergence or Git/meaning conflicts go to one-question Clarify before resolving them. Explain both
sides and honor the selected common-rule correction/project exception/import policy.

For publishing, identify the true owning repository and review the exact paths/diff. Under approved
scope, prepare a feature branch, stage only intended paths and commit with existing identity; do not
use blanket `git add .` or alter global identity. Never include unrelated staged changes. Obtain the
clean committed head and use helper push, pr-create/reuse, pr-status and merge as policy requires.
Do not bypass protection, required reviews/checks, force-push or automatically delete branches.
Author handles content changes; Connect handles Git operations. A PR submitted or queued is not merged.

## Report and resume

For a broken clause link or a move in progress, follow “Following a clause and recovering an
interrupted move” in the shared reference. Supply confirmed base commits to Linker on resume and
closure. Reuse the task's existing remote checks and inspect the individual PR only when needed.

Report each repository's creation/connection, usable source, local revision, remote submission and
merge separately, plus failures and exact next action. Preserve successful repositories when another
fails. Use the current task's permitted work record, not a new global state store or credential log.
Do not claim all repositories complete from a partial result, or OS/GitHub behavior from fixtures.

## Execution permissions and recovery

Read the shared reference's execution-boundary diagnostics before retrying authentication or transport.
A successful standalone download or terminal login does not validate the sandboxed helper's path.
Interpret details as symptoms: keychain/-50 or TLS/signature errors alone cannot identify sandbox denial,
corruption or a missing credential. Do not repeatedly log in, reinstall or clear credentials to guess.

When evidence indicates host restrictions, request the host's supported approval for the specific
helper operation and its subprocesses. Never request an unrestricted Python prefix, self-elevate,
change global permissions, disable TLS validation or transfer tokens across execution boundaries.
Check current approval capabilities; do not infer them from a previous session's failure report.
Follow the shared Approval-route selection: inspect actual `request_permissions` exposure and policy
independently of `sandbox_approval`. Verify returned scope and lifetime before acting on a host grant.
Config creation is not a prerequisite for host permission requests; a policy flag is not tool exposure.
DNS failure or a denied write in the default sandbox does not establish that approved execution is
unavailable. Use the current host policy/tool capability as evidence; when approval is supported,
request it for the concrete approved action. Manual-only guidance requires an explicit current policy
prohibition, absent approval capability, or actual rejected request. State that evidence accurately;
never claim an approval attempt occurred when it did not.
If approval is unavailable, follow the shared Host-specific recovery before any manual alternative:
CLI `/permissions`, ChatGPT app permission control, or the verified IDE operation-mode picker. Ask the
surface only if unknown; never assume a session source label identifies the UI. Preserve the resume
point and recheck effective permissions after user action. Missing menus or repeated blocking require
version/integration/policy diagnosis, not repeated advice. Terminal commands are a user-chosen fallback;
use quoted paths and secret-free requests, and do not claim they verify future app execution.
After an uncertain create/push/merge result, inspect the actual target state before retrying writes.
Authentication is not repository authorization, and API success is not proof of Git transport readiness.
