---
name: keystone-init
description: "Inspect, initialize, repair, or configure bounded project guidance or an optional Keystone integration. Use for direct initialization requests, Init handoffs, explicit session-title requests, and bare Init in a ready project to refresh the current host's managed project guidance block and show settings; inspect is read-only, initialize/repair own the fixed scaffold and R000, and configure may change only its named project-local integration."
---

<!-- keystone: id=key.skill.init kind=output_artifact artifact_kind=skill_source -->
<!-- keystone: produced_from=key.work.skill-runtime-implementation.order -->
<!-- keystone: governed_by=key.standard.project key.standard.bootstrap key.standard.skill.init -->
<!-- keystone: derived_from=key.work.decisions.dec-works-020 -->

# keystone-init

## Intent and State Routing

Before choosing an operation, identify what the user wants and inspect only the relevant configuration,
entrypoints and recovery records. A bare Init invocation is not always a request to initialize again.
Do not scan all source code or standards merely to choose a route.
For setup choices, user actions and recovery messages, follow **User-facing instructions and
choices** in `references/connected-standards.md`. This presentation guidance also applies to
internal-only setup. Use the prescribed formats below for current settings and review-mode selection.

- Uninitialized: skip the current-settings menu and start first-time setup, reusing explicit choices.
- Interrupted bootstrapping/partial: recover the original request, settled choices and unfinished work.
  For an unfinished first-time Init, verify the saved review mode under Operating Mode Guidance.
  Resume or repair the missing foundation without repeating the menu or settled questions.
- Explicit settings lookup (e.g. `현재 설정을 보여 주세요` or `현재 설정만 보여 주세요`):
  inspect the requested values and end the reply after reporting them. Omit the change menu,
  follow-up question and invitation to edit. The word `만` is optional. Leave even stale guidance untouched.
- Direct bare Init in a ready project: use the installed Project Entry Guidance planner before showing the
  usual current-settings menu. Sync the project-root Keystone block and resolve the current host’s title choice before the settings menu.
  Use the actual resolved document root and package contents, even when version labels match or are absent.
  Follow **Ready-project settings display** below.
- Other unclear intent, or a request to choose a setting to change in a ready project: show the current
  settings list below. Merely displaying it is read-only and grants no edit authority.
- Clear intent: skip the menu and handle only that purpose. Explicit read-only inspection always wins
  over setup/resume. Resolve real conflicts before dependent writes rather than choosing a default.

For the current-settings list, use numbered `setting: actual value` entries, each followed by a short
explanation. Inspect the actual document root, standards bundles/local entrypoints/roles/remotes/branches,
review mode, project guidance, optional title setting and project execution approval settings only as
relevant. Distinguish configured approval values from the current host's effective policy. Show `미확인` for unverified
values; distinguish configured remote/branch from clone availability, standard acceptance and remote
freshness. Do not fetch just to display the menu, invent defaults, show placeholder examples as facts,
or silently convert this repository's legacy configuration to a new format. Only when offering
the change menu, end with the selection prompt:
`변경할 항목의 번호를 선택하거나, 원하는 작업을 말씀해 주세요.`

**Ready-project settings display** (direct bare invocation only):
- Once the title choice is settled, a plan with `summary.change == no_change` goes straight to the usual settings menu. Skip guidance apply.
  Omit sync commentary, version comparisons, “최신입니다” and “변경 사항 없음” from the response.
- For `add` or `replace`, review the actual old and proposed instructions, then use the bounded apply
  procedure below. Replacement drops retired text inside the markers. After verifying the write,
  show the current settings and briefly name what was added, replaced or removed before the usual
  selection prompt. Never report a planned change as applied.
- If the plan, semantic review or write is blocked, show the settings and the concrete conflict or
  failure. Ask only for the decision needed to resolve a conflict instead of a generic menu question.
  Do not update any other settings, hooks, project documents or work state as part of this sync.

A clear request to change an existing Keystone setting routes to its bounded configure/owning workflow;
repair addresses missing foundation, Connect handles external standards, and inspect only reports.
Do not re-ask review-mode or title opt-in when those settings are settled and unrelated to the request.
Changing a review mode uses its existing state-owner contract; do not treat menu selection as permission
to change unrelated settings. The menu does not broaden Init's fixed scaffold write authority.

A request to reconcile or regenerate standards from code routes to bounded Main/Reader investigation
and Author source edits, not bootstrap repair. Compare relevant implementation and existing meaning;
newer code does not automatically override standards. Clarify actual semantic choices one at a time.
Do not rewrite code, replace all standards, or reinitialize merely because implementation has diverged;
whole-document regeneration needs the user's stated scope. Preserve the original request across handoffs.

## Operating Mode Guidance

During first-time initialization, when review mode has not already been settled, explain the fixed
work hierarchy and let the user select general or sprint review timing. Preserve existing choices on
resume/repair; do not start this question during inspect or unrelated configure work. Read `references/management-review.md` and output
`references/work-structure-and-review-mode.ko.md` verbatim in a normal assistant message before any
selection UI. Keep the selection UI limited to a short question and general/sprint choices, as specified
in `references/management-review.md`. This explicit choice also authorizes the
bounded review configuration in the single managed state file; it does not authorize corpus migration.
Use the package-local state helper under the referenced contract. Never reconfigure from inspect alone.

During first-time Init, including a resumed R000 from that setup, apply these steps as soon as the
document root and the user's review-mode choice are known, before pausing or reporting completion:

1. Take the explicit choice from the current request, the selection response or the unfinished
   setup record. Map 일반형 to `general` and 스프린트형 to `sprint`. Read the package-local
   `scripts/managed_work_state.py --root ROOT --document-root DOCS list` result. A choice recorded
   in Markdown alone still needs saving. An already matching `result.review.mode` needs no write.
2. If the stored mode is absent, use that user's choice without repeating the selection. If the
   stored mode and recovered choice disagree, ask once which to keep before changing either.
   With only a stored mode, reuse it. If neither is known, use the selection flow above.
3. To save, pass a temporary JSON payload containing the chosen `mode` to the same CLI's
   `review --operation configure --payload-json FILE --expected-digest DIGEST`. Use
   `result.sources[DOCS/state/current.json]` from the list, or `none` when the file is absent.
   List again and verify `result.review.mode`. On stale state reread and compare before retrying.
   On failure, retain the choice and pending save in the R000 record.

This saves only review configuration. Never create a managed manifest just to save the mode.
During settings lookup, unrelated repair or inspection of an established legacy project, leave
review state untouched. If the choice exists only in notes, identify it as recorded but not configured.

## Connected Standards

Use `keystone-connect` for approved external-standard creation, connection, synchronization and
publication. Preserve the original task and resume after the handoff; do not require user reinvocation.
Its lifecycle contract owns transport; existing package-local helpers remain compatible entrypoints.
For external setup/resume, actually load the available Connect SKILL and the common reference's
ordered Git preparation gate, missing-tools and execution-permissions sections before running authentication. A name-only handoff
or a helper call alone does not apply Connect's installation/recovery workflow. If the Connect skill
is unavailable, use the self-contained shared contract instead of asking the user to reinvoke it.
If tool setup fails, follow missing-tool inspection and the concrete installation offer; if host access
fails, inspect current approval capabilities and request the supported scoped approval. Do not return
immediately with a manual auth-check command. Resume the original Init after the approved setup.
Record optional title-setting failures independently and continue unrelated authorized foundation work.
For an approved title-setting write blocked at `.codex`, load the shared reference's Approval-route
selection before manual fallback. This does not authorize changing Git execution policy or starting
external Git setup for a title-only request.

For explicit external-standard setup, registered `.keystone/standards.json` bundles, or work using
those bundles, read `references/connected-standards.md`. Use its package-local inspection and
freshness helpers; preserve repository-qualified owner identities and the current repository's
works/state. Internal/external storage never determines authority. At Step start/resume and before
edits, verify applicable standard changes without rereading the corpus; offline permission lasts
only for the current task. Actual standard/Git conflicts require a user answer before resolution.
Reader and Linker remain read-only; remote operations belong to the approved Main/execution path.
The shared reference also defines browser/OS-store authentication and task-scoped GitHub commands.

## Purpose

Make a project recoverable by creating or repairing Keystone's minimum document foundation, then start project-standard authoring. Support:

- `inspect`: detect and report state without writing.
- `initialize`: create the fixed scaffold for an uninitialized project.
- `repair`: fill only missing, non-conflicting scaffold in a partial project.
- `configure`: sync project guidance on direct bare Init in a ready project, or apply explicitly
  requested guidance or an optional integration without changing bootstrap state.

This installed contract is self-contained. Never require a project standard, Context Map, work order, progress record, Artifact Graph, or project-local Init/Author/Clarify standard as a prerequisite. Never create `standards/skills/**` in a consuming project.

## Consent and Required Context

A direct Init request includes consent to initialize within its stated scope; do not ask for initialization consent again. A handoff from another file-changing skill must preserve the once-given consent for the same conversation and scope.

Use:

1. Mode: `inspect`, `initialize`, `repair`, or `configure`.
2. Repository root and current instructions.
3. User request and any handoff/resume context.
4. Existing `.keystone` settings, document conventions, files, and workspace risks.

Preserve `original_request`, `original_skill`, `initialization_reason`, `resume_step`, accepted user decisions, and existing-file risks across every handoff.

## State Detection

Inspect actual files and settings; never trust a single `initialized` flag.

- `uninitialized`: no Keystone configuration, authoritative document root, or R000 foundation is resolvable.
- `bootstrapping`: scaffold and R000 exist while the project standard is being authored, verified, or accepted.
- `partial`: required configuration, indexes, Context Map, decisions, or R000 files are incomplete.
- `conflicted`: root candidates, existing paths, settings, or user instructions conflict and cannot be merged safely.
- `ready`: one authoritative root is resolvable; Context Map, standards/works indexes, decisions, an accepted internal top project standard, and recoverable work exist; no required User Decision remains open.

An existing accepted Keystone corpus may be adopted as `ready` without retroactively creating config or R000 when one root and active work are recoverable. Missing Artifact Graph relations, document-item or claim metadata, Linker reports, Coordinator outputs, or project-local skill standards never make the state `partial`.

## Document Root

Resolve candidates in this order:

1. Current explicit user instruction.
2. `.keystone/config.local.yaml`.
3. `.keystone/config.yaml`.
4. Explicit project-local agent setting.
5. One conflict-free existing document convention.
6. Default `00_docs`.

Apply safe explicit/default settings without unnecessary questions. Init may directly ask about built-in setup choices such as document root, tracking, output language, or storage location when a real choice remains. Do not claim to activate or switch any host execution mode.

Use Clarify only for one actual semantic decision at a time: choosing between conflicting authoritative roots, adopting/moving/replacing existing documents, project purpose/scope/policy/terminology/authority, sensitive storage, destructive migration, or external publication. Resume Init after the answer. Do not send default metadata, filenames, indexes, routing, or skill behavior to Clarify.

## Standards Preparation Choice

During `initialize`, after resolving the root and inspecting existing documents and registered
bundles, resolve how standards will be prepared **before creating standard content or handing its
authoring to Author**. Finish any pending initialization question first; ask only one at a time.
Reuse a valid existing configuration or the user's explicit choice and briefly explain that reuse.
Only when the choice is unresolved, ask in the user's language:

> 이 프로젝트의 목적과 범위는 내부 최상위 기준서에 둡니다. 그 아래에 적용할 기준서는 어떻게 준비할까요?
>
> 1. **프로젝트 내부에 새로 작성** — 이 프로젝트 안에 기준서를 둡니다.
> 2. **별도 GitHub 저장소에 새로 작성** — 기준서용 저장소를 만들어 연결합니다.
> 3. **기존 GitHub 기준서 저장소 연결** — 이미 관리 중인 기준서를 가져와 사용합니다.

- Internal: prepare Init's minimum foundation, then hand standard content to Author.
- New external: hand the concrete repository setup to Connect, then standard content to Author.
- Existing external: hand clone/connection to Connect, then have Author verify applicability and
  register the actual local entrypoint. A repository's existence does not accept its standards.

Wait for the choice before defaulting to internal content or creating a remote. This selects the first
bundle, not an exclusive project-wide storage mode. Once its choice and required details are settled,
ask once whether additional standards should be connected. For each requested addition, resolve only
its missing details and reuse the same flow. Skip this question when the user has already specified
the complete bundle set or said no additions. Mixed internal/external and multiple external bundles
remain supported. Every project has one internal highest-authority standard describing its identity,
purpose and delegated scopes. The choices above select where subordinate rules live. Have Author
adopt or draft the internal root even when all subordinate rules live externally. For an older
external-only project, retain its accepted sources and offer a bounded root/index repair.
For each new standard, resolve its scope with the user before drafting. Offer whole scope or a
user-defined boundary, for example discipline (development/marketing/planning), module
(accounting/inventory/purchasing), or function (search/checkout/refunds). Reuse an explicit answer.
Index each direct standard by scope and local entrypoint. Follow each child's own index to deeper dependencies.

Keep the choice and resume point in the existing initialization work record when available, using
the established document owner. Do not invent a new global preference or state file. On resume/repair,
recover settled choices rather than repeating the menu. `inspect` only reports configuration and
does not start setup questions or writes. Existing-document adoption/movement or actual conflicts go
to Clarify; ordinary storage selection does not. Preserve original scope across Connect/Author
handoffs and resume without asking the user to reinvoke a skill. The choice does not itself approve
an unspecified remote target, visibility, migration, or standard meaning.

## Fixed Bootstrap Write Authority

`initialize` and `repair` may create only:

1. `.keystone/config.yaml`
2. `<document_root>/key-context-map.md`
3. `<document_root>/standards/00_key-index.md`
4. `<document_root>/works/00_key-index.md`
5. `<document_root>/works/key-decisions.md`
6. `<document_root>/works/r000-project-foundation/00_key-index.md`
7. `<document_root>/works/r000-project-foundation/project-foundation/00_key-index.md`
8. `<document_root>/works/r000-project-foundation/project-foundation/key-work-project-foundation.md`
9. `<document_root>/works/r000-project-foundation/project-foundation/key-progress.md`

R000 means the exceptional foundation round before standards exist. Its first and default step is `S01 Establish Project Standards`; all ordinary rounds also start at `R001` and steps at `S01`.

Create neutral draft/pending templates containing purpose, scope, source evidence, User Decision candidates, completion criteria, verification, and resume context. Do not create or fill `<document_root>/standards/01_key-project-standard.md`; Author owns project meaning. Do not approve project meaning or mark R000 accepted.

Scaffold templates may use stable section or item metadata where the fixed template already defines an independently recoverable work step or acceptance item. Do not require exhaustive `key.rule.*`, `key.claim.*`, or `key.acceptance.*` coverage, invent project-specific item IDs, migrate existing item metadata, or treat missing item metadata as a bootstrap defect. Item-level admission and source metadata repair belong to Author after project meaning is available; stale/gap interpretation belongs to read-only Linker.

Give every newly created Markdown scaffold document an immutable `created_at: "YYYY-MM-DD"` using the actual creation date. Keep draft/pending approval free of `accepted_at`; Author records it only after Main or an authorized user accepts the current meaning. If Init records an actual decision, include `결정일: YYYY-MM-DD`. Do not add a general `updated_at`.

## Project Entry Guidance

Keystone remains the document base when external skills are used. Initialization consent includes
one managed block in the current host's project-root file. Codex manages `AGENTS.md` and Claude Code
manages `CLAUDE.md`. Announce the target and content before applying it; do not
ask for the same consent again. For an existing ready project, direct bare Init or an explicit request to
add/update this guidance selects `configure`; repair may change it only within the approved guidance scope. Inspect
and Reader never write it. This is independent of the optional session-title opt-in below, and a
missing block does not make an otherwise ready foundation partial or trigger reinitialization.

1. Resolve the actual document root using Document Root above. Read existing project instructions and
   review the proposed block for semantic conflicts. Preserve user rules; unresolved conflicts mean
   no write and one material decision to the user. A helper cannot determine semantic compatibility.
2. Run this host's installed `scripts/project_guidance.py --project-root <root> --document-root <resolved-root>`
   to inspect a plan without writing. Verify `summary.target` matches this host's root file.
   Stop on a mismatch. Never choose the host by inspecting which files already exist.
   Read the current target and proposed block. Preserve existing imports such as `@AGENTS.md`
   and check for duplicate guidance and conflicting instructions across imported files.
   Leave the other file in place, including guidance written by earlier versions. Do not add imports.
   Check the block for the Context Map, standards and works entry points, bounded reading,
   the work-order decision before the first approval question (or the first requested edit),
   external-plan adoption, minimum current meaning, and Main/Author completion and resume
   responsibilities. Check that Main can
   use Talk for open choices within user and host limits, answer settled questions directly,
   ask before panel calls when tokens may run short and require explicit user permission
   to create or convert to a Discussion. Do not copy policy bodies
   or external Tasks, force whole-corpus reading for general questions, or auto-run/delegate external skills.
   For new and updated guidance, verify that Main compares the proposed behavior with the standard
   and Step criteria and explains the applicable Step, order amendment, new Round or no-Round path.
   When the plan must change and implementation was not requested, Main must ask only about the
   required documents that still need approval. A "yes" applies only to the question asked.
   With document-only approval, have Author apply the changes, report the result and stop without
   asking to implement. Use any existing code-edit prompt only when code is next and needs approval.
   If only code was approved, obtain missing document or Round permission before any edit. If both
   were already approved together, update the documents first without asking again.
   For changes to a selected Round's policy, behavior or completion criteria, point Main to the
   installed Coordinator's `Standards Realignment During Implementation` section and its
   pre-implementation acceptance check. The user need not re-invoke Coordinator.
   A covered defect uses the existing Step record for the reviewed clause, reason and verification.
   If the missing entry is outside the approved scope, report it alongside the code result. Keep
   the exception for edits with no functional impact.
3. Only after conflict-free semantic review, use the same host's entrypoint and arguments plus
   `--apply --semantic-reviewed --expected-baseline <baseline-from-plan>`. Use the opaque
   `summary.baseline` from this preview. If the target, original bytes or proposal change, replan
   and review again. The flag records the caller's review, not automatic semantic detection.
4. The helper creates a minimal file if absent or appends/replaces only the standalone
   `<!-- keystone:project-guidance:start -->` / `<!-- keystone:project-guidance:end -->` pair.
   Preserve all outside bytes; identical reapplication is `no_change`. One-sided, duplicate, nested,
   malformed markers, symlink targets, shared backing files or ambiguous boundaries mean no write.
   Never bypass a rejection or replace the whole file. Re-read the result and verify preserved
   user instructions.
5. Limit guidance writes to the verified target. Leave the other host's file untouched, even if
   the target is missing. Never add global hooks, a daemon or a new state store. Do not resolve a
   conflict by silently changing the target project.
6. For bare Init follow Ready-project settings display. When reporting a write, distinguish the
   file update from foundation readiness and actual host loading.
   Deterministic file tests do not prove that a fresh host/agent follows the guidance; verify that
   independently with external-skill-only entry, interruption recovery and missing reflection cases.

## Optional Codex Project Integration

`Keystone 세션 제목 표시` is opt-in and separate from the fixed bootstrap scaffold.

1. On initialize, repair, and direct bare Init in a ready project, resolve **this host's** choice.
   A different host may already have initialized the foundation. Reuse it. Skip the title workflow on
   inspect, explicit settings lookup, Reader, and unrelated configure requests.
   Inspect the existing project-local Codex config if present. Check both the title setting and
   the Keystone Reader command below. Run the installed
   `scripts/title_choice.py status --project ROOT`. For an existing equivalent configuration with
   other keys or formatting, pass `--codex-hook-verified` only after checking both settings.
   Malformed or ambiguous config is a conflict. Only an `ask` result gets this question:
   “이 프로젝트에서 Round를 선택하면 현재 도구의 세션 제목을 `R031:스킬이식` 형식으로 표시할까요? (yes/no)”
   Wait for an explicit answer. Reuse an explicit enable request as yes. With `enabled` or
   `declined`, continue the original Init route without asking.
2. On yes, run the same helper with `yes`. It creates the minimal config when absent.
   On `patch_required`, apply only the two TOML targets below, verify both in the resulting
   file and rerun `yes --codex-hook-verified` to clear any earlier decline.
   On no, use `no` to record only `.codex/keystone-title.declined`; leave the hook config intact.
   Report errors without treating the choice as applied. Use only the current host's path.
3. In a ready project, an explicit natural-language request such as `Keystone 세션 제목 표시를 켜줘`
   selects `configure` and is itself consent for the same bounded write. Do not ask the yes/no question
   again.
4. Set the value in this order:

   ```toml
   [tui]
   terminal_title = ["activity", "thread-title", "task-progress"]

   [[hooks.UserPromptSubmit]]
   [[hooks.UserPromptSubmit.hooks]]
   type = "command"
   command = '"$HOME/.codex/skills/keystone-reader/scripts/keystone_session_title.py" --hook'
   ```

   The TOML single-quoted value must contain the path's double quotes directly. Do not prefix those
   double quotes with backslashes; a literal backslash can make the shell treat the quote as part of
   the executable name and return exit code 127.

5. If `.codex/config.toml` does not exist, create `.codex/` and the smallest valid file containing the
   tables above. If it exists, re-read current bytes, parse it as TOML, and create or replace only the
   two named targets; preserve every other table, key, comment, and ordering as far as the target-line
   patch allows. Never reserialize the whole file merely to apply this setting.
6. If TOML is invalid, `[tui]` is duplicated or structurally conflicting, the key is duplicated, or a
   safe minimal patch cannot be determined, write nothing and report the conflict. Do not guess or
   replace the file.
7. Never edit `~/.codex/config.toml`, another project, or any profile, provider, authentication,
   notification, telemetry, IntelliJ, or unrelated Codex key through title setup. Permission changes
   require the separate Optional Git Execution Setup contract below. Do not introduce a plugin,
   daemon, watcher, App Server, or network dependency.
8. Report that Codex loads a project-local config and command hook only for a trusted project. Codex may
   ask the user to trust the project hook once. This host condition does not change Keystone's
   initialization or ready state.

## Optional Git Execution Setup

Before declaring a protected `.codex` write or installation manual-only, follow the common reference's
Approval-route selection. Check actual `request_permissions` exposure and policy separately from
command escalation; `sandbox_approval: false` alone is not a complete prohibition. A host grant can
precede config creation; verify its returned scope and lifetime before the separately approved write.
If no permitted route exists, follow the shared Host-specific recovery for CLI, ChatGPT app or IDE.
Do not default nondevelopers to terminal commands. Preserve R000's next operation and recheck actual
permissions after the user's mode change; unknown surfaces get one question, repeated blocking gets
version/integration/policy diagnosis. This also applies to `git init` and approved title-setting writes.

For requested Git setup or external standards preparation, read and follow the shared reference's
"Git readiness and optional project approval settings" section. Both Init and Connect can execute this
same bounded procedure; do not ask the user to invoke another skill. Check local Git ownership, tools,
authentication and remote/base separately. Prepare missing settings only as required and approved;
commit identity is repository-local and is not inferred from GitHub login.

Offer a separate project execution approval option when needed: show actual current/proposed values,
the absolute `.codex/config.toml` target and project-wide effects before obtaining consent. Only the
selected top-level approval_policy, approvals_reviewer and sandbox_mode may change, with the shared
TOML baseline/minimal-patch/validation rules. This is a separate configure authority, not part of the
fixed scaffold or title opt-in. Preserve all other configuration and existing intentional policies.
A specific request for these settings can use configure in a ready project without reinitialization.
Do not ask about this option for unrelated or internal-only setup when no need exists.

Keep global config, managed policy, trust decisions and current host permissions outside this authority.
If the host forbids the necessary write, use Host-specific recovery and retain a reviewed patch for a
user-chosen manual alternative; never modify a file to
bypass current execution restrictions. File creation is not effective-policy verification: confirm the
actual policy in a new trusted session and report any higher-priority override. Preserve the existing
resume point and continue only within the permissions actually available.

## Work State Document Root

When Work State verification is required, run this package's
`scripts/work_state_runtime.py --root ROOT --document-root DOCS`, where DOCS is the already resolved
repository-relative document root (including a configured non-default root). The CLI default is
`00_docs`; it does not resolve project configuration for the caller. Check recovered initialization,
source count and the expected Round/Work/Step as well as `status`. An empty or mismatched projection
cannot verify known existing work. Report that gap and keep affected acceptance pending; do not
rewrite source paths to a virtual `00_docs` tree or substitute a manual success claim.

## Workflow

1. Apply Intent and State Routing: inspect the user purpose, repository state, relevant settings, root
   candidates, scaffold and existing-change risk. For a direct bare invocation in a ready project, sync the managed guidance
   and show settings as specified above. Other unclear ready-project requests only display the menu.
2. Return a no-write state report immediately in `inspect` mode.
3. Resolve safe built-in settings or ask Init's own concise setup question when needed. For requested
   Git preparation use Optional Git Execution Setup, recovering existing choices before asking.
4. During initialize, repair and direct bare Init in a ready project, follow the current host’s title-choice procedure once. In `configure`, stay within Project Entry Guidance or the explicitly requested
   optional integration.
5. Handoff one semantic conflict or User Decision topic to Clarify only when necessary, then resume.
6. For `uninitialized`, create missing fixed scaffold files and R000 templates, then apply Project Entry Guidance.
7. For `partial`, preserve all existing files and dates, and repair only missing non-conflicting scaffold. Never replace `created_at` with the repair date or infer a missing legacy date.
8. Record verified repository facts and user instructions as R000 evidence; Main performs ordinary pre-Keystone code/README/config inspection.
9. Apply Standards Preparation Choice before standard authoring: recover or ask the storage choice,
   then complete the shared ordered Git preparation gate before external authentication or connection,
   even if external setup was first selected here rather than in step 3. Complete any approved Connect
   setup, and resolve requested additional bundles. Handoff new
   project-standard drafting or existing-standard applicability review to Author with evidence,
   actual local entrypoints and accepted decisions.
10. After Author returns, Main verifies and accepts the project standard when no User Decision remains.
11. Validate actual files, links, statuses, document root, R000 recovery, and project-standard acceptance before reporting `ready`. For first-time Init or its resume, also verify the selected review mode in the state CLI's list result.
12. Resume the original skill, request, and exact interrupted step automatically.

Initialization and repair are idempotent: never overwrite an existing file unconditionally, duplicate valid scaffold, move existing documents, perform broad normalization, or migrate document, section, item, or claim metadata automatically. Preserve user and other-agent changes.

## Context Readiness Boundary

Session orientation and cache/index readiness for a usable Keystone foundation are Reader work and are
not an Init mode. Init never scaffolds or repairs Linker's external cache and never treats it as source
of truth. A missing, stale, or corrupt graph/index cache does not lower the initialization state; source
documents and recovery invariants determine that state. After initialize or repair, hand first
orientation to Reader, whose repository artifact scan remains lazy until the resumed request needs it.

Do not invent project-specific `depends_on` targets or `work_gates` in the fixed R000 scaffold. During
repair, report missing or conflicting dependency targets as recovery risks without creating future IDs,
rewriting relations, or changing work status. Dependency gaps alone do not change initialization state.

## Lean Bootstrap Boundary

Create only the source documents needed to make project meaning recoverable.

1. Keep R000 and scaffold state in their owning source documents. Do not add duplicated current-state
   pointers, generated projections, or compatibility artifacts as initialization prerequisites.
2. Do not create a graph cache, finalization manifest, acceptance event, external evidence directory,
   key, receipt, or snapshot to prove initialization occurred.
3. Let Reader derive session context and let Author/Main establish and accept project meaning after the
   scaffold exists. Init never turns file creation into acceptance.
4. Preserve historical or project-specific material already present, but do not recreate a retired
   producer merely because an old record names it.

## Handoff and Output

Keep detailed state and handoff payloads agent-facing. They may contain:

```yaml
init_result:
  mode:
  state_before:
  state_after:
  document_root:
  created: []
  preserved: []
  conflicts: []
  missing_or_unverified: []
  author_handoff_required:
  resume:
    original_skill:
    original_request:
    step:
  verification:
  residual_risk:
  recommended_next_action:
```

For ready-project settings use the routing and display rules above. For setup or repair, tell the user only the state, root, created/repaired items, conflicts or limits, verification, resume result, and next action. Do not dump raw structured payloads unless requested or required for handoff/audit/debug/verification.

## Fail-soft and Stop Conditions

- `inspect` is always read-only and may report partial orientation.
- Treat `partial` as repairable, not automatically fatal.
- In `conflicted`, preserve files, identify the single blocking topic, and do not guess.
- Separate confirmed errors from items that could not be inspected.
- If initialization is declined, write nothing and return available orientation plus how to run Init later.

Stop before writing when:

1. Multiple roots or existing-file meanings remain unresolved.
2. Progress requires overwriting, moving, or destructively normalizing existing content.
3. User instructions conflict with settings.
4. A required semantic User Decision is unresolved.
5. Work would exceed the fixed bootstrap, Project Entry Guidance, or explicitly selected optional integration
   authority.
6. Sensitive storage, external publication, or another high-risk action lacks authority.

## Verification

Verify that:

1. `inspect` made no changes and state came from actual files.
2. Initialize/repair changed only missing fixed scaffold and authorized Project Entry Guidance, preserving existing content.
3. Document-root priority and conflicts were handled correctly.
4. R000 and its first step are `R000`/`S01`, and project-standard authoring stayed with Author.
5. No project-local skill standards, profiles, mandatory routing payloads, or host-mode claims were introduced.
6. `ready` includes accepted project meaning and recoverable work, not merely file existence.
7. New scaffold documents have their actual creation date, pending documents omit `accepted_at`, and repair preserves existing dates without speculative backfill.
8. The original request and caller resume automatically after initialization.
9. Missing document-item or claim metadata did not change initialization state, and no exhaustive item metadata was invented or migrated.
10. Project-specific dependencies and gates were not inferred or created, and dependency gaps did not mutate initialization state.
11. Session-title consent changed only its named project-local targets. Separate Git execution consent
    changed only the selected approval_policy/approvals_reviewer/sandbox_mode fields. A declined title writes only its host-local marker. Invalid
    or conflicting TOML and every global path remained no-write. File and effective-policy verification
    were reported separately.
