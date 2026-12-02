# Connected standards and GitHub collaboration

Use only for configured local standard bundles or an explicit setup request. Without a registry,
keep the existing internal-only document-root workflow. This package needs no repository-local
skill standards. Configuration is passive data, not permission to execute commands.

## User-facing instructions and choices

For setup, installation, login, connection and recovery, start with one sentence saying what the
user is choosing or why their action is needed. Then use the format that fits this interaction:

- **Actions in sequence:** Number only the steps the user performs, one action per step. Name the
  input field, menu or terminal. Put a command the user needs to enter in its own fenced code block
  under that step. Bold the menu label or exact reply. If work resumes afterwards, say what resumes.
- **Choices:** Ask one short question. Give each available choice its own line with a bold label
  and a brief consequence when it helps the user decide. Use the existing selection UI when called for.
- **Conditional alternatives:** Give each applicable fallback a separate paragraph beginning with the
  condition in bold, followed by one next action. Put supporting documentation after the instructions.

Keep prescribed settings lists, installation comparison tables and verbatim guidance in their
existing formats. Use the current project's actual path and selected connection in prompts, commands
and resume messages. For an existing bundle, derive the displayed GitHub owner and repository name
from its registered remote. For a new one, use the owner and name chosen for this request. If a
required target is still unknown, ask for the missing detail. Omit repository details from unrelated
instructions. Example project names, accounts and remotes are illustrative.

## Source configuration

The setup owner and Author may write `.keystone/standards.json` within approved setup scope.
Version 1 is strict JSON (unknown fields fail); this is connection configuration, not Work State.
The resolved document root must agree with existing project settings; pass `--document-root` to
validate a previously resolved root. Missing config does not require migration.

```json
{
  "schema_version": 1,
  "document_root": "00_docs",
  "bundles": [
    {"id": "common", "path": "00_docs/standards/common", "role": "common",
     "entrypoint": "key-standard.md", "remote": "https://github.com/ORG/standards.git",
     "branch": "main"},
    {"id": "product", "path": "00_docs/standards/product", "role": "project",
     "entrypoint": "key-standard.md"}
  ]
}
```

Omit `remote` and `branch` for internal bundles. External project-only and multiple project bundles
are supported; internal/external are storage choices, not authority. Bundle IDs are unique lowercase
slugs; `local` is reserved for the working repository. Paths are project-relative names beneath `standards/`, non-overlapping, without symlinks/traversal.
Unicode and spaces are supported; control characters, Windows-reserved punctuation and glob brackets
are rejected rather than interpreted as path patterns.
Existing workspace absolute paths may contain spaces. Only GitHub HTTPS remotes are supported in v1;
reject credential-bearing URLs, other hosts and configured commands rather than guessing a transport.
The entrypoint is relative to its bundle. An external repository root may hold the standard directly
or reference its own deeper standard tree. The index/Context Map points to the actual local entrypoint.
Every consuming project has one internal highest-authority standard. It defines project purpose,
scope and delegation. Each scope index entry identifies its owner and local entrypoint; link to a
clause's canonical text rather than copying its rule. External roots are subordinate in the consumer. Within the delegated scope, common rules govern project-specific rules unless an explicit project exception applies. Bring actual conflicts to the worker.
In older external-only layouts, preserve sources and establish the internal root through Author.
Foundation
acceptance still requires source review; `inspect` availability is not ready/acceptance evidence.

Run package-local `scripts/standards_runtime.py --root ROOT inspect` to validate locations and ownership.
For a missing external clone, obtain setup approval then use `... clone --bundle ID --approved`.
It verifies identity before reuse, excludes the registered directory from parent Git, rejects already
tracked paths, and never deletes a partial clone on failure. Inspect retained local files before retry.
An existing local directory with the wrong repository/remote is a conflict, not a clone destination.
Clone resolves all registered external children of each clone at their declared relative paths.
Each immediate parent owns its own registry. Ordinary Markdown links do not trigger clones. Show
that the approved read/setup scope includes transitive clones; if access is unavailable report the
qualified child, retain successes and rerun the top-level clone to resume. Nested Git directories
are ignored locally by their immediate parent. An origin on the current ancestor chain is a cycle,
even on another branch. Sibling chains may mount the same upstream separately to preserve links.
Use one checkout and one PR per upstream repository/base/clause; review divergent local changes.
Reinspect after syncing a parent and rerun clone for new children. Report removed or redirected
connections for review; preserve existing clones and edits. Before accepting or publishing a
registry edit, run inspect on the resulting reachable connections, repair missing dependencies
within setup scope and resolve any reported cycle. Use qualified IDs such as `a/b` for
check, GitHub operations and Linker. For nested results, clone returns a connections list; single
leaf successes retain the original string. Inspect distinguishes missing entrypoint from clone status.
GitHub login may be prepared before clone with the approved login operation below. No global Git
credential helper is installed or changed. Clone uses a per-command GCM helper.

Current works/state belong only to the current work repository. Never copy external works/state into
its execution recovery. Existing Work State and `key.worktree.path` rules remain unchanged: external
standard clones are not execution linked worktrees. Git ignore does not hide registered standards
from document reading. Do not move this Keystone development repository's documents as part of setup.

## Freshness before work

At Step start/resume and before code edits, Main/Coordinator and Author use the same check. Reader
reports missing evidence and hands off remote/mutating operations; it does not perform them itself.
The direct Main path must perform this even without Coordinator. A pure orientation is not a fetch.

Use `... check --bundle ID --task TASK --source PATH [--source PATH ...] [--previous FILE]`.
For external bundles paths are repository-relative; internal paths are relative to the work repository.
Use `--fetch` only within the approved remote-read scope and host permissions. Fetch updates Git refs,
not working files. It does not pull, reset, switch branches or resolve conflicts. Save the returned
`data` snapshot (or the whole JSON envelope) only where the current task permits a local resume record.
Keep credentials out of snapshots. `task` must identify the actual current task, not a session or user.

- The result separates local HEAD, remote revision, selected raw-byte digests, changed paths, paths
  requiring rereading, and remote differences. New/untracked, deleted and moved files are candidates.
- `ask_local`: explain failed/unperformed remote verification and ask once whether the current local
  version may be used for this task. Wait for the answer. For an actual yes, reuse `--allow-local-task
  TASK` only within this task. A previous snapshot never grants permission to the next task.
- `review_remote`: read the relevant differences before choosing approved synchronization; remote
  verification does not mean the remote version is applied. Preserve local modifications.
- `review_changes`: intersect changed paths with standards governing this task and connected context.
  Read affected content only, but inspect new/deleted/renamed references and entrypoint/role changes
  before declaring them unrelated. An empty supplied source list is not evidence of no relevant rules.
- `unchanged`: reuse the selected content. The helper hashes only explicitly selected source bytes;
  it does not reread all standards. A changed registry, branch, repository or task invalidates reuse.

Before edits run the combined check with `--fetch --open-prs` (and `--account NAME` when selected).
It returns Git evidence and separate PR visibility/candidates. For a separate read-only PR check
use the equivalent `pr-changes` request to the same base:
`{"task":"R001/S01","approved_task":"R001/S01","bundle":"a/b","operation":"pr-changes","sources":["rules/refunds.md"]}`.
Include the local index and known governing sources. On the route to a nested source also check each
parent's registry for link changes (current worktree, upstream and pending PRs). Supply the parent
registry path as an explicit source. At setup/connection change inspect the tree; on ordinary Step
checks resolve only the applicable chain. Limit content reads to affected paths and references.
Show candidates (including uncertain coverage) separately from merged changes. Ask the worker how
to proceed before code changes, retain the answer for unchanged task evidence, and renew on changed
head, scope or links. If a previously observed candidate leaves the open set, check its outcome
before reusing a decision to work against it. API failure uses the same task-only local fallback.
Before external source edits, report known affected consumers and ask for the worker's choice.
GitHub enforces submission/merge rights. Consumption of a proposal alone does not grant edit scope.

The snapshot is evidence for Main's semantic check, not a mechanical authorization to edit. Resolve
missing local source or a real meaning conflict even when the user permits offline work. Unconfigured
internal-only projects keep their existing relevant-source/Git checks without requiring this registry.

## Repository-qualified graph lookup

With connected bundles, Linker uses `scripts/connected_standards.py --root ROOT --request FILE`.
The request maps repository/bundle IDs to explicit relative source paths:
`{"local":["00_docs/works/.../key-work.md"],"common":["key-standard.md"]}`.
External works/state are excluded; the `local` view excludes external bundle directories. The response
keeps the per-repository graph versions. A request without repeated external mounts keeps the v1
wrapper. Requests covering multiple mounts of the same registered remote and base branch return
v2 with `replica_checks`; `owners` retains the observed declarations at each mount. Preserve
`(repository, id)` and local locator in context/handoffs. The same ID in independent origins is ambiguous.
Resolve it with the explicit repository and path; do not rename existing IDs or infer an undeclared
cross-repository relation. `lookup_owner` supports an optional explicit repository. Follow references
by another bounded request to that owner. Remote revision is unknown until separately checked.
A partial view or unresolved reference is not a full-graph pass. Work State is recovered separately.

For an edit, include the known relevant mounts and explicit paths in one fresh request and pass
`--owner ID`. Use `owner_lookup` for the decision. For matching copies it returns one logical
candidate and lists the checked replicas. Choose one working copy and one upstream PR. For
`review_required`, show the affected routes and clause locators. Compare the indicated sections
when digests differ and ask once which change to keep. A missing declaration, an unreadable path
or unsupported comparison keeps selection pending even for a repository-qualified lookup. Refresh
older saved views before choosing an edit target. Checks cover only the requested local sources.

### Following a clause and recovering an interrupted move

During ordinary reading, use the referring document and its linked owner to check the path, stable
ID and fragment. Reuse those bytes within the same read. Keep existing freshness checks at their
normal boundaries. A successful lookup needs no history search, fetch or individual PR lookup.

On a broken link, or when resuming or closing a known move, use Linker's package-local
`scripts/connected_standards.py --root ROOT --links --request FILE`. Main prepares the request
from task evidence. Include each known referring document and the former locator for a move.
For a document owner the fragment is optional. For a clause supply the heading fragment.
When the referring source declares the relation in `key.refs`, include that owner's
`referrer_id` in its reference entry so the helper also verifies the declared target ID.
Paths are relative to the owning Git repository. Use `local` for the root repository or the
qualified external mount such as `a/b` for a nested repository.

```json
{"owner":{"repository":"common","path":"rules/new.md","id":"key.rule","fragment":"refunds"},
 "previous":{"path":"rules/old.md","fragment":"refunds"},
 "references":[{"repository":"local","path":"00_docs/standards/project/guide.md"}]}
```

1. On resume and before closure, add `--bases FILE` even when local links resolve. Supply the
   current task's confirmed remote base for every owning repository and every declaring parent,
   for example `{"local":{"base":"main","revision":"<full SHA>"},"common":{"base":"main","revision":"<full SHA>"}}`.
   Use the registered base for external owners and the reviewed target base for the root. Reuse
   revisions from the current freshness check. If a base is missing or its freshness is unknown,
   Main/Connect obtains only that base within remote-read scope. A cached tracking ref alone
   does not establish freshness. Linker compares the pins to the tracking refs and reads the
   committed registry and Markdown blobs locally. It never fetches. Missing evidence leaves
   closure open. Preserve local progress if the published view is unavailable.
2. Check the returned working and published views. The helper checks the active ID, target
   heading, known inbound inline links, and any remaining link to the former locator. Supply
   `reviewed_digest` from the previously reviewed owner's `owner_digest` for a content-preserving
   move. If no digest was recorded, compare the prior clause from its last coherent revision
   before accepting the move. A different rule, duplicate owner, unsupported locator or
   incomplete consumer coverage goes to scoped source review. A passing view covers the supplied
   references. Check each expected mount of a shared upstream, including any missing replica.
   Review changes to the scope index, additional consumers and other Markdown link
   forms explicitly.
3. If a required source is missing, Connect's failed check includes the most recent reachable
   first-parent path change, commit and commit date in `source_history`. Linker also looks for
   the commit where the old ID/fragment stopped resolving when that locator fails. It compares
   parent and child text for up to twelve path changes. To investigate an unknown destination,
   start with the broken locator as `owner`, then inspect the identified commit's changed paths
   and the same stable ID there. Compare the parent and commit for a rename or an edited clause.
   Staged, unstaged or untracked changes and unavailable history are separate evidence. An empty
   search cannot establish a deletion date or the intended replacement.
4. When only one side reached its base, identify the pending owner and path. Inspect that
   checkout's staged/unstaged files, local commit, pushed head and existing PR in order. Resume
   at the first incomplete stage. If a known PR leaves the open list, use `pr-status` on that
   repository and number before choosing the next action. The snapshot retains the last
   successful PR list across a failed check and reports departures on recovery. Reuse a matching
   open PR. For a closed unmerged PR compare the base contents and retain the outstanding change
   for a worker decision. An unavailable PR status leaves submission unresolved. Check each
   PR's repository, base and head. Verify the actual base contents after a squash merge. When
   only a checkout lags, use the existing
   reviewed fast-forward workflow on its base; preserve feature branches, local commits and
   edits. Ambiguous evidence or conflicting rule text goes to the worker with the affected paths.

## Authentication and approved GitHub operations

The implementation uses Git Credential Manager (GCM) for browser OAuth, pinned to `keychain` on macOS
and `wincredman` on Windows. It disables credential traces and uses no plaintext fallback store.
GitHub CLI (`gh`) is used for PR/API operations with a token held only in child-process environment;
no token is requested from the user, printed, or written to a config file. Do not call `gh auth login`
as a replacement: its hidden `--secure-storage` flag does not prevent plaintext fallback.
Required installed tools are Git, GCM and gh. Missing tools/store or inaccessible OS UI is a failure;
do not install, switch accounts, change global helpers or introduce another store without approval.

Main's approved execution path uses `scripts/github_workflow.py --root ROOT --request FILE`.
Request data records the caller's task scope; it does not grant host permissions. Keep the approved
repository/branch/change scope in the task context and compare every request against it.

```json
{"task":"R001/S01","approved_task":"R001/S01","bundle":"common","operation":"login"}
```

`login` is explicit browser/credential-store interaction; it supports a missing clone and optional
`account` selection. Other operations are noninteractive and fail if authentication needs intervention.
`push`, `sync`, `pr-create`, `pr-status`, `merge` use the same selected account. For the working code or
marketing repository use `bundle: "local"` plus explicitly approved `remote` (GitHub HTTPS) and `base`.
The root's origin must match. Internal standard changes go through this working-repository scope.

Except `login`/`auth-check`/`pr-status`/`pr-changes`/`repo-create`/`repo-status`, provide `branch` and reviewed `expected_head`; a different HEAD, branch or
uncommitted work blocks the operation. Additional operation fields:

- `push`: normal push of HEAD to the named branch; never force push.
- `sync`: branch must equal the registered base; provide reviewed `expected_base`. Fetch then ff-only
  merge that exact revision. A changed remote or divergence requires review, never reset or auto-stash.
- `pr-create`: provide `title` and local `body_file`. Reuses a unique open PR for the same head/base.
- `pr-status`: provide numeric `pr`; report remote state before resuming interrupted operations.
- `merge`: provide numeric `pr`, reviewed `expected_base`, and team `method` (`merge`, `squash`, `rebase`).
  The helper verifies scope and current head/base, refuses conflicting/unknown mergeability, and uses
  GitHub's head-match guard. It never uses admin bypass or deletes branches. Required checks/reviews and
  host approvals remain in force. Concurrent base changes still need GitHub checks and post-merge review;
  the CLI guard is for head, not a distributed or base-lock transaction. Pending/queued is not merged.

Actual meaning or Git conflicts always go to one-question-at-a-time Clarify before resolution. Author
then edits the selected source(s) and revalidates. A project-only exception to a connected common rule
is explicit; importing a clause after declining connection preserves provenance and becomes an
independent project rule without future automatic sync. Missing source cannot be invented.

Keep each repository's PR/result and remaining work in the current task record. `completion(results, task=TASK, expected_bundles=IDS)`
requires a result for every approved repository and checks the task; missing, duplicate, failed or
pending entries cannot count as complete. Successful results must be `merged`/`already_merged`.
Preserve successful merges, recover the remaining approved work, and never automatically roll back.
Binary Word/PPT/image auto-merge and actual document migration are outside this implementation.

## Verification limits

Fixtures exercise local Git, configuration, mocked tool failures and request guards. They do not prove
browser consent, OS-store persistence, token expiration/cancellation or live GitHub checks on either OS.
Validate those separately in an approved Windows/macOS environment before claiming end-to-end support.
Sources: GCM `docs/environment.md` and `docs/credstores.md`; GitHub CLI `pkg/cmd/auth/login/login.go`.

## Connect lifecycle and new remote creation

`keystone-connect` owns creation, connection and ongoing external-standard Git collaboration.
Init hands off external setup; Author hands off transport after source edits; Main/Coordinator uses
Connect's contract for task checks and publication. Preserve scope/resume context across handoffs.
Reader/Linker remain read-only. Existing package helpers remain compatibility execution entrypoints.

After registering a proposed external bundle, use the same GitHub request envelope:

```json
{"task":"R001/S01","approved_task":"R001/S01","bundle":"common",
 "operation":"repo-create","owner_type":"user","visibility":"private"}
```

`owner_type` is `user` or `organization`; visibility is explicitly `private` or `public`. The registered
GitHub URL determines owner/name. A personal owner must match the authenticated account. Creation uses
GitHub's repository API with `auto_init=true`, giving a README initial commit. It does not upload local
files, clone, rename branches, or accept standards. The actual default branch and visibility are returned;
`created_needs_branch_review`/`created_needs_visibility_review` require review before proceeding.
Only external bundles can be created; this does not create the current working repository.

`repo-status` uses the same envelope without owner_type/visibility, reads the remote identity/default
branch/visibility without requiring a clone or HEAD, and helps recover uncertain creation results.
On any create failure inspect this same remote before retry. Existing repositories are not silently
adopted or deleted. Neither successful status nor creation proves the source entrypoint is ready.
The helper is noninteractive except for the separately authorized `login` operation.

API reference: https://docs.github.com/en/rest/repos/repos (personal and organization creation).

## Same-path authentication and execution diagnostics

Use `operation: "auth-check"` with the existing task/bundle envelope (optional account) to check
Git/GCM/gh execution, noninteractive credential lookup and GitHub identity via this helper's actual
subprocess path. It works before an external clone exists and does not explicitly invoke login/store
or a remote write. It requires the same host permissions as those calls; it is not a permission grant.
`login` first checks tools, then obtains/stores credentials, then starts a fresh noninteractive GCM
process and checks the API identity with that retrieved credential. Failed reuse is a failed login
result even if the browser interaction succeeded. Account mismatches never pass.

Both return `credential_reuse_verified: true`, `github_api: "verified"`, and
`git_transport: "not_checked"` only after the relevant checks succeed. This is authentication evidence,
not creation/connection/PR completion. Verify target Git transport separately through the approved
clone/fetch/sync path. Tool versions alone prove neither network access nor credential-store access.

Compatibility: v1 envelope and existing error codes remain. Diagnostics may add `details` with fixed
stage/failure_kind labels, exit_code/os_errno, allowlisted symptom signals and `cause: "undetermined"`.
No subprocess stdout/stderr, command arguments, environment, credentials or arbitrary error strings
are included. Missing details retain legacy behavior; consumers must tolerate additional v1 fields.
Freshness results additionally preserve `remote_diagnostic` (or null) while keeping ask_local and
current-task-only offline approval behavior. Do not interpret a pass envelope for local inspection as
remote verification. Signals such as credential_store/network/tls_trust are clues, not root-cause proof.

If host access is blocked, use Approval-route selection below for the scoped helper operation; the
helper does not elevate itself. If no permitted route is available, follow Host-specific recovery below
before offering a user-selected terminal alternative. Do not fix
execution restrictions by copying tokens, disabling certificate checks, reinstalling repeatedly, or
claiming that prior standalone curl/login success validates the current subprocess context. Never
retry uncertain writes automatically; inspect repo/branch/PR status first.

## Missing tools: concrete installation offer

Distinguish skill installation, temporary binary download and durable tool installation. Check the
actual executable resolution used by the helper, including Git's subcommand lookup for GCM, before
calling an execution failure an authentication problem. Inspect existing installation locations before
proposing a duplicate installation. Do not send the user straight to manual installation when an
approved host execution path can perform it.

Before asking to install, research the applicable official release and installation method for the
actual OS/architecture. Prefer a supported current-user installation when practical. Present a concise
user-facing table with actual values for each needed tool:

- Tool name, purpose, publisher/project and official release page link.
- Exact version, OS/architecture, download URL (or package identifier and its upstream source).
- Installation method and absolute destination; whether this is durable or temporary preparation.
- Exact PATH/startup file/Git configuration changes, or explicitly no such changes.
- Required administrator privileges and separate host permissions.
- Available checksum/signature evidence and the actual verification result. Mark checks not yet run
  as unverified, explain when they will run, and never claim official origin proves successful trust
  verification. Any needed temporary download for verification is not an installation.
- Removal procedure and how the named configuration changes can be reversed.

Resolve the plan before the question. Do not output placeholders, an instructional template, or
sentences promising to provide these details later. Unknown installation scope must be resolved before
requesting install approval. Ask one concrete question about installing the displayed plan, reusing
existing consent if it already covers those exact changes. If installation would add a package manager
or extra dependency, include that dependency and its effects rather than installing it implicitly.

After consent, use the host's supported approval mechanism for required access. Do not self-elevate or
change permissions. Verify the selected release using the available documented checks, install within
scope, then confirm discovery and execution through the same helper subprocess path used for future
work. A one-process PATH override alone is not durable setup; explain any required new terminal/session
and verify in that context before claiming availability. Continue with auth-check and, only when needed
and authorized, login, then resume the original connection request. Tool installation does not approve
account switching, credential writes or remote mutations. If the user declines or the host cannot grant
access, follow Host-specific recovery or continue permitted local work without silent substitute installs.


### Same preparation path from Init and Connect

An Init handoff and a direct Connect invocation use this same preparation and recovery workflow.
Load the Connect contract when available; invoking a package helper alone does not perform the agent's
missing-tool/install/approval decisions. For `tool_gcm` failures, Git's explicit missing-subcommand
message is reported as `failure_kind: "not_found"` while preserving the existing error code and v1
shape. This means unresolved in the current execution context, not proof that no copy exists anywhere.
Inspect existing locations and PATH/Git lookup before proposing installation. Other exit-code-1 failures
remain undetermined; do not turn them into missing credentials or a sandbox diagnosis.

A DNS or home-directory write failure in default execution is not proof that scoped approval is
impossible. Determine the current host's actual approval capability, preserve the concrete installation
consent, and use its supported approval mechanism. Fall back to manual execution only for an explicit
policy prohibition, unavailable approval capability or an actual rejected request, with that reason
stated to the user. Do not reuse another session's restriction or invent an attempted approval.
These instructions never override host policy or grant permission by themselves.

Authentication failure does not block independent approved local Git preparation. Inspect the intended
root and any parent Git ownership first; initialize only if the new-project setup scope covers it,
otherwise ask about that concrete missing scope. Preserve existing repositories. Optional session-title
configuration failure is separate from standards connection; continue independent authorized work and
retain its precise resume point. Do not change global permission/configuration to recover either task.

## Git readiness and optional project approval settings

Init and Connect share this workflow. Prepare only what the requested operation needs; internal-only
setup and read-only orientation do not require external Git tooling, login or an approval-settings menu.
Recover existing choices. A clear request goes directly to its setting; ready/unclear intent uses Init's
current-settings list. Missing or stale evidence is `unknown`, not a guessed effective setting.

### Approval-route selection

Apply this procedure to protected configuration writes, installation and Git access. A project config
need not exist before requesting host permissions; this procedure does not itself authorize creation.

1. Inspect both current policy and actual exposed tools. `sandbox_approval` and `request_permissions`
   are separate categories. `sandbox_approval: false` is not proof that all requests are forbidden;
   `request_permissions: true` is not proof that the host exposes that tool. Do not infer tool support
   from an IDE name, another session, or a conversational consent question.
2. When exposed and permitted, use the actual `request_permissions` schema to request only the paths,
   access and network permissions needed for the approved next action. For config creation, include
   the target `.codex` directory/file and necessary directory creation, not home-wide access. Do not
   change policy to enable this request or substitute `request_user_input` for a host permission tool.
3. Inspect the returned grant, including partial scope and lifetime. Apply it to subsequent tools only
   through the host's documented mechanism. Do not assume the requested scope was granted or persists
   across turns/sessions. Verify the actual write/helper execution; filesystem/network permission does
   not establish keychain access. Keep config content within its separately approved scope.
4. If the separate tool is unavailable, use command-scoped approval when permitted by the current host.
   Do not switch routes to evade an explicit denial. After rejection, use only a materially safer,
   policy-permitted alternative or explain the rejection; do not repeat the denied action.
5. Before manual fallback, distinguish policy prohibition, missing tool exposure, actual rejection,
   partial grant and failure despite a grant. Record the blocker and next action in existing progress.
   Never claim a request was attempted when only a policy value was read.

Existing usable host approval routes do not require config creation or a policy change. Protected
writes do not justify sending users straight to manual config creation. Mandatory host policy remains
in force; neither this workflow nor a new config file overrides it.

### Host-specific recovery

Use this after discovering that the necessary host approval route is unavailable, including blocked
`git init`, `.codex` creation, tool installation or authentication. Do not default to terminal commands
or require a config file to unlock its own creation. An explicit denial still follows the no-bypass
rule above; do not guide users to weaken a mandatory policy or auto-approve the agent's own access.

1. Establish the execution environment using explicit user context and trustworthy host information.
   Distinguish the interface from the executor (local computer versus cloud/remote workspace). An IDE
   terminal running Codex CLI follows the CLI route, not that IDE's chat integration route. A generic
   session `source` label, OS or working path alone does not establish the interface. Preserve unknowns.
   If the surface is unknown and changes the recovery instructions, ask once:
   `지금 ChatGPT 앱, IDE의 AI 채팅, 터미널 Codex 중 어디에서 작업 중인가요?`
   Do not ask again when the user already identified it.
2. Give only the relevant next action, in the user's language, with the blocked operation and why the
   action is needed. Keep technical policy fields in diagnostics rather than requiring users to edit them:

   | Confirmed surface | User action when available |
   | --- | --- |
   | Codex CLI, including an IDE terminal | Enter `/permissions` in the Codex input, then select `Ask for approval` or the version's equivalent interactive approval mode. This is not a shell command. |
   | ChatGPT desktop app with local project access | Open the permission control below the current conversation's composer and select `Ask for approval`, if available. Do not instruct `/permissions` unless this surface actually exposes it. |
   | JetBrains AI Assistant's Codex | Open the operation-mode picker and select `Workspace access`, if available. Distinguish it from collaboration/Plan mode. |
   | Other IDE integration or cloud/remote executor | Check the identified product/version's official permission and local-access guidance; do not invent menu names or imply a cloud workspace can write to the user's Mac/Windows paths. |

   Menu labels and availability vary by version and managed requirements. These are documented routes,
   not evidence that this user's menu exists. Do not recommend Full access as the default repair.
   The user selects security settings; never inject terminal input or use UI automation to grant the
   agent its own permissions. Merely sending `/permissions` as assistant text does not execute it.

   Apply **User-facing instructions and choices** to the confirmed surface. Example for a Korean
   CLI session blocked on local Git initialization (use the actual task):

   현재 세션에서 Git 초기화에 필요한 승인을 요청할 수 없어 작업이 대기 중입니다.

   1. 지금 대화 중인 터미널 Codex 입력창에 아래 명령을 입력하고 Enter를 누르세요.

      ```text
      /permissions
      ```

   2. 메뉴에서 **Ask for approval** 또는 추가 권한이 필요할 때 사용자에게 승인을 요청하는 항목을 선택하세요.
   3. 이 대화에 **변경했어요**라고 답해 주세요. 실제 권한을 확인한 뒤 Git 초기화를 이어가겠습니다.

   **해당 항목이 보이지 않으면** 메뉴에 표시된 선택지를 그대로 알려주세요.
3. Retain the task, selected bundles/accounts, accepted setup scope, completed work, blocker and next
   operation in the existing writable progress record; if it cannot be written, provide a concise
   resume summary. Say the user can reply `변경했어요` to continue. Do not discard installed tools,
   recreate standards, repeat initial choices or demand a new skill invocation.
4. On reply/resume, recheck the effective policy and exposed tools. User confirmation or a saved config
   alone is not a grant. If permitted, continue with the next already-authorized operation, inspecting
   partial state first (especially existing `.git`, partial clones or uncertain remote mutations).
   Do not run arbitrary write probes. A successfully executed command verifies only that operation.
5. If the menu is absent/disabled, already selected, or the same action remains blocked after a change,
   stop repeating that advice. Obtain the app/integration version or visible mode, one question at a
   time as needed, and compare with official guidance and actual host evidence. Identify a confirmed
   managed restriction or mark its origin unknown. Suggest restart/update only with applicable evidence,
   not as a claimed fix. Continue independent permitted work and retain a precise blocked resume point.
6. Offer terminal execution only if the user requests or chooses that alternative; first prepare the
   concrete reviewed commands and explain their effects. It is not the nondeveloper default and does
   not prove future app execution works. If no usable route exists, state the product limitation rather
   than promising universal execution or repeatedly asking for installation/configuration.

Documentation checked 2026-11-23; verify current product guidance when labels or behavior differ:
- https://learn.chatgpt.com/docs/permission-modes
- https://www.jetbrains.com/help/ai-assistant/codex-agent.html#select-operation-mode

### Ordered Git preparation gate

For external Git setup, complete these stages in order before `auth-check`, `login` or remote access,
whether entered from Init, Connect or a resumed task. Read-only local discovery is allowed throughout.

1. Apply Approval-route selection to the current session's effective restrictions and exposed tools first.
   Read relevant configuration separately; absent config is not evidence that approvals are disabled,
   and another session's failure is not the current policy. Mark unavailable evidence unknown.
2. Determine whether the needed execution can proceed through existing permissions or scoped host
   approval. If so, reuse that path without requiring a config file or restart. If a project policy
   change is needed, use the separate consent/minimal-patch procedure below. A written file alone
   does not clear this gate: if the operation depends on changed permissions, retain the resume point
   until a new session verifies them. If no permitted approval route covers the action, explain the restriction
   and use Host-specific recovery; do not retry blocked authentication.
3. Discover and execute Git, GCM and gh version checks in the intended helper execution context,
   without reading credentials. For missing tools follow the concrete installation offer and consent
   procedure, execute through the supported host approval path when required, and verify discovery
   and execution again. For an execution restriction return to stage 2; for an unknown failure report
   the evidence without treating it as missing credentials. Do not start login to fix missing tools.
4. Only after the required tools and execution path are ready, run `auth-check`, establish separately
   approved login if needed, then perform the authorized repository operation. An authentication-time
   keychain/network restriction returns to stage 2 with its new evidence, not a repeated login loop.

Record completed stages, observed blocker, settled choices and the exact next action in the existing
task progress when available; do not create a separate state store. On resume recheck current host
capabilities and tool availability, reuse applicable consent, and continue the unfinished stage.
A declined setup or blocked dependent operation does not stop independent permitted local work.
Internal-only setup and inspect do not enter this gate unless the requested operation needs Git setup.

Check the intended local Git root and parent ownership, required tool discovery/execution, configured
remote/base and account authentication as separate concerns. Prepare absent local Git only in the
approved new-project setup scope. Preserve existing branches/remotes. If committing requires missing
user.name/user.email, ask for the actual values and set them only for the approved repository; do not
infer commit identity from GitHub login or change global identity. GCM uses the existing per-command
helper configuration: global credential-helper replacement is not a prerequisite.

### Offer project execution approval configuration

When requested or actually needed for the Git setup, inspect the project config, relevant effective
host policy if available, and higher-priority restrictions. Do not dump global config, tokens or unrelated
settings. Show the absolute target file, current value (or absent/unknown), proposed value and effect
for each of these top-level `.codex/config.toml` settings:

```toml
approval_policy = "on-request"
approvals_reviewer = "user"
sandbox_mode = "workspace-write"
```

Explain in the user's language: ordinary workspace work remains sandboxed, additional execution
permissions can be requested from the user when the host permits it, and this config affects all Codex
work in this project, not just Keystone or Git. It neither grants automatic installation/remote write
approval nor changes the running session's permissions. Ask one concrete consent question about the
shown file/values/effects. Reuse an explicit request/previous answer covering the exact same scope;
keep this separate from title opt-in, tool installation, account login and repository publication.
If the user declines, preserve current settings and continue independent permitted work.

Existing different values, especially granular approval tables, must be shown as a before/after
change: switching to on-request can alter other prompt categories. Do not erase that distinction or
silently replace an intentional policy. If current effective settings are already suitable, reuse them;
do not force a project override. A mandatory managed restriction cannot be relaxed by this workflow.

### Apply and verify only the selected scope

An accepted choice authorizes only the three named project keys, using the host's existing allowed
write/approval path. Never self-elevate, disable sandboxing, grant network_access/writable_roots,
auto-trust a project, edit user/global config, or alter managed policy/host launch overrides. If writing
`.codex` is protected and the current host cannot authorize it, use Host-specific recovery and explain
the exact restriction. Retain a reviewed patch for a user-chosen manual alternative; do not bypass the block.

Read and parse current TOML, then prepare a minimal patch preserving unrelated bytes/comments. Recheck
the raw-byte baseline before applying and replan on change. Root scalar keys must be placed at the root,
not appended under the last table. Handle an explicitly approved approval_policy granular inline/table
replacement without leaving duplicate scalar/table definitions. Invalid TOML, conflicting declarations,
symlinks/ambiguous targets or inability to parse and preserve the scope means no write; do not regenerate
the whole file or install a parser dependency implicitly. Parse the resulting document and verify only
the selected values changed. Keep optional title hooks and other project settings intact.

Report `file updated` separately from `effective policy verified`. Project configuration is loaded only
for a trusted project; user trust and higher-priority policy remain host-owned. Use a new session and
its actual reported permissions to verify application, not the file alone. If a forced granular policy
still denies sandbox approval, state that project configuration did not override it and identify the
known app/launch/managed source, or mark the source unknown. Do not promise restart alone will fix it.
Resume the original approved Git/auth/connection task only within the effective permissions.

Official references (recheck supported fields for the executing host/version when needed):
- https://learn.chatgpt.com/docs/config-file/config-reference
- https://learn.chatgpt.com/docs/agent-approvals-security
- https://learn.chatgpt.com/docs/enterprise/managed-configuration
