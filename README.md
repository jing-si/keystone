# Keystone

Keystone is a document-mediated control plane for keeping human intent,
standards, work recovery, artifact links, and bounded agent execution aligned.

Human-readable source documents define project meaning:

```text
project foundation -> standards and work orders -> artifact graph -> implementation
```

Keystone separates long-lived project meaning from task execution details:

- 기준서 define reusable policies, architecture, terminology, authority, and
  verification expectations.
- 작업서 preserve goals, scope, plans, and work history. Current execution state comes
  from the project's selected state backend: managed state or legacy progress records.
- The Artifact Graph connects documents to code, config, schema, API, and test
  artifacts without making every missing relation a blocker.

## Skills

Keystone consists of eleven independent, cooperating skills:

| Skill | Responsibility |
|---|---|
| `keystone-init` | Inspect, initialize, or safely repair the minimum Keystone foundation and R000 scaffold; configure an explicitly requested optional integration. |
| `keystone-connect` | Create/connect external standards repositories, check and bring updates, and submit changes through GitHub policy. |
| `keystone-author` | Create and revise project standards, work orders, progress records, decisions, indexes, and Change Sets. |
| `keystone-reader` | Read existing Keystone documents, recover active work, and prepare a focused context brief. |
| `keystone-discuss` | Moderate cross-Round debates and parallel experiments, preserve dissent and wait for user decisions. |
| `keystone-mission` | Define and reopen a developer goal, its evidence and work references, even before a Round exists. |
| `keystone-orchestration` | Plan dependencies, direct authorized independent sessions and verify their combined outcome. |
| `keystone-ideas` | Keep lightweight idea notes; search and manage them with a consistent ID, title, reason, and recording-date table. |
| `keystone-clarify` | Resolve one actual high-impact user decision at a time, then return control to the caller. |
| `keystone-linker` | Reconstruct current graph context without editing source surfaces, decide canonical graph mutations, and validate owner-applied results. |
| `keystone-coordinator` | With scoped user permission, execute directly or orchestrate a selected external-skill worker, then supervise proportional verification and durable Keystone closure. |

Each installed skill package contains its own runtime contract. A consuming
project does not need project-local `standards/skills/**` files. The documents
under this repository's `00_docs/standards/skills/**` are development and review
specifications for Keystone itself.

## Missions

Use `$keystone-mission` in Codex or `/keystone-mission` in Claude Code to save a goal, even
when no Round exists. Ask to open M001 later to inspect its scope, evidence and outstanding
decisions. The [record guide](skills/keystone-mission/references/records.md) describes revisions
and handoffs. The developer confirms the goal and accepts the result separately. Linking a
Round grants no execution authority.

With a confirmed mission and a separate mandate, use `$keystone-orchestration` in Codex
or `/keystone-orchestration` in Claude Code. For example, “Plan M001 from the current orders.
Show what can start and what must wait. Do not contact anyone yet.” The [planner](skills/keystone-orchestration/references/planning.md)
calculates critical paths when estimates are available. [Live direction](skills/keystone-orchestration/references/sessions.md)
requires authorized independent sessions and a verified reply route. Check support on each
host before dispatch.

## Moderated discussions

Reader lists open Discussions below unfinished Rounds, with each panelist's role and
assigned sources. Explicit list requests prompt once about including completed entries
unless the user has already specified the scope. Selecting a D number opens the shared
report for reading. To create or moderate
a discussion, use `$keystone-discuss` in Codex or `/keystone-discuss` in Claude Code. For example,
“Compare the two forecast Rounds using their existing evidence. Pause after each turn.”
Guided moderation proceeds within the approved scope, stopping for unresolved tradeoffs
or changes to scope, access, criteria or budget. Users can pause, redirect or cancel.
The moderator owns one `discussions/d001-topic/key-discussion.md` per discussion.
One to three fixed panelists read the same version, check how their positions were represented
and respond. The moderator revises it after each turn and closes it as the final report.
Set the panel size and describe each person's personality and role first. Then assign
Rounds, Works, previous Discussion reports or standards. Each panelist records progress
and supporting references under `participants/<id>/`. A replacement can check the last
saved step and the moderator's receipt before continuing the same assignment.
See the [record formats and state commands](skills/keystone-discuss/references/records.md).

## Local Installation

### Claude Code

The Keystone installer supports macOS and Linux with Python 3.9 or later. If you
need the Claude Code CLI, follow [Anthropic's installation guide](https://code.claude.com/docs/en/setup#install-claude-code).

From the root of this repository, install or update all eleven Keystone skills:

```bash
python3 hosts/claude-code/install.py
```

The installer places the skills in `~/.claude/skills/`. If you use a custom
Claude profile, set `CLAUDE_CONFIG_DIR` to the same value for installation and
when starting Claude Code.

Open a terminal in the project where you want to use Keystone and run `claude`.
Complete sign-in if prompted. In the new session, use `/context` to confirm that
the eleven `keystone-*` skills appear. Use `/keystone-reader` to inspect an
existing Keystone project or `/keystone-init` to set up a new one.
See the [Claude Code guide](hosts/claude-code/README.md) for package layout and project guidance.

### Codex

For Codex, install or refresh all eleven skills from this checkout:

```bash
bash ./reinstall-local-keystone-skills.sh
```

The script installs into `${CODEX_HOME}/skills` when `CODEX_HOME` is set and
otherwise uses `~/.codex/skills`. It validates all eleven packages in a temporary
staging directory before replacing the same-named Keystone skill directories,
keeps replaced packages under `.keystone-backups`, records the source revision
and package version from [`VERSION`](VERSION) in `.keystone-install.json`, and
verifies the installed result before committing the replacement. Other installed skills are
not touched.

To install into a different Codex home:

```bash
CODEX_HOME=/path/to/codex-home bash ./reinstall-local-keystone-skills.sh
```

Restart Codex after installation so the updated skill definitions are loaded.

When developing shared runtime or review-guidance sources in this repository,
regenerate their package copies before reinstalling:

```bash
python3 scripts/generate_work_state_runtimes.py
python3 scripts/generate_work_state_runtimes.py --check
bash ./reinstall-local-keystone-skills.sh
```

The installer checks generated-file parity; it does not regenerate stale copies.

## Release Verification

The repository release gate runs only from a clean checkout. Its canonical plan is preflight, package
tests, shared skill tests, compileall, document and repository readiness, Work State, repository graph
validation, installer staging/parity/rollback, and postflight. List the planned phases without executing
them with:

```bash
/bin/sh scripts/run_release_gate.sh --profile rc --list
```

Use the shell launcher for release checks. It starts the gate with an isolated Python runtime and a
minimal environment. Neither RC nor production requires an external evidence directory, reviewer key,
HMAC receipt, agent-evaluation result file, or current finalization manifest. Historical finalization,
Coordinator v2/v3, and application-evidence adapters remain covered by their affected package tests;
they are not separate current release gates.

The RC and production profiles intentionally share the same mechanical plan. Promotion and Main
acceptance remain repository/process decisions outside generated gate evidence.

## Starting a Project

For a project without Keystone documents, invoke `keystone-init` directly. A
direct Init request already grants initialization consent; Init does not ask for
the same consent again. It may ask a concise built-in setup question when a
real choice remains, such as the document root. The default root is `00_docs`.

```text
$keystone-init Initialize Keystone in this project.
```

You can also start with an Author request. Author detects the missing foundation,
asks once whether to initialize, hands the request to Init, and resumes the
original writing task after initialization.

```text
$keystone-author Create the initial project standard.
```

Before Keystone exists, ordinary repository inspection—such as reading code,
README files, and configuration—belongs to the host AI's normal capabilities.
Reader does not control or replace that inspection. Once Keystone documents
exist, Reader uses them to navigate standards and recover work more reliably.

For an existing project, repository evidence can feed R000 and Author. For an
empty project, Init and Author use only explicit user input and verified facts;
Clarify is used when project purpose, policy, terminology, or authority requires
an actual user decision.

For an initialized project, start with read-only orientation or explicitly request execution:

```text
$keystone-reader Show the current Rounds and recover the next executable Step.
$keystone-coordinator Proceed with the selected Round within its approved scope.
```

Reader does not create or execute work. Creating a Round or accepting its plan does
not by itself authorize implementation; request execution explicitly, either with
creation or afterward.

## Work Structure and Review Timing

Round and Step are the basic work units. Work and Task are optional:

```text
Round — one goal; creation is decided by the user
  Work — optional grouping of tasks within the goal
    Step — required execution stage; AI drafts it and the user can adjust it
      Task — optional execution detail managed by AI
```

A simple Round can contain Steps directly. A user may also create child Rounds
for separately bounded work; child Rounds are not nested further. AI may propose
that split and may create Works within an existing Round after explaining why and
what they cover. Each unit does not require its own file.

Durable implementation starts with standards alignment and ends with verification
that the standards, implementation, and work results agree. Existing standards may
remain unchanged when they already express the intended behavior. A material
change in requirements calls for renewed alignment before affected implementation
continues.

At initialization, or the first relevant Round creation/closure when no mode is
configured, Keystone explains the structure and asks for a review mode:

| Mode | Review timing |
|---|---|
| General (`일반형`) | Check each Round's scope at closure; offer a full connection review after every five accumulated Round closures, including child Rounds. |
| Sprint (`스프린트형`) | Check child Round scopes and plan a full connection review at the top-level sprint's end. |

These checks examine whether work changes are reflected in standards and whether
documents connect correctly to code and other artifacts. Application behavior
tests remain a separate verification responsibility. Ordinary Reader orientation
does not repeat the mode question or trigger a review.

The full explanation appears as an ordinary assistant message. A selection UI,
when used, contains only a short question and the two mode choices. The mode can
be changed later by explicit choice.

A full review uses a committed snapshot in a separate review worktree, then
integrates findings into the current sources. Completion clears only the reviewed
closure occurrences; newer closures remain pending. Declining a review preserves
the pending list. When a review is deferred for named Rounds, reminders wait for
those Rounds to close and then resume at each Round closure until review completes.

## Current State and Work History

Keystone supports an explicitly adopted managed backend alongside the legacy
document-based backend. Installing updated skills does not migrate a project.

| Backend | Current-state authority | Work history |
|---|---|---|
| Managed | One `{document_root}/state/current.json` file, grouping Round/Work/Step entries by execution state | Dated creation, update, closure, and reopening events in the owning Work Order |
| Legacy | Existing owning Progress and Round documents | Existing work and progress records |

Managed mode is selected by `{document_root}/state/manifest.json` containing
`{"schema_version":1,"mode":"managed"}` after an explicit adoption. Creating a
directory or updating skills alone does not select it. Invalid managed state is
reported as an error rather than silently replaced with legacy status.

Execution, approval, and finalization are separate. Completed work remains listed
until it is explicitly closed; closure removes it from current state while keeping
its Work Order history. Task details are not separate managed-state entries.
Review mode and pending review lists share the same current-state file.

Routine state listing reads current state; execution recovery additionally reads
the relevant plans and exact dependencies. Historical work is loaded only as
needed. Existing projects retain their legacy behavior until migration is
explicitly authorized and completed.

## Bootstrap Document Model

Init creates only the bounded foundation scaffold and does not invent or approve
project meaning:

```text
.keystone/
  config.yaml
00_docs/                       # configurable; this is the default
  key-context-map.md
  standards/
    00_key-index.md
  works/
    00_key-index.md
    key-decisions.md
    r000-project-foundation/
      00_key-index.md
      project-foundation/
        00_key-index.md
        key-work-project-foundation.md
        key-progress.md
```

Author creates the initial `standards/01_key-project-standard.md`. Init reaches
`ready` only after the project standard is accepted and the work state is
recoverable. Existing files are preserved; partial initialization is repaired
by adding only missing, non-conflicting scaffold files.

Ordinary work rounds start at `R001`, and steps start at `S01`. `R000` is
reserved for the exceptional Project Foundation round before standards exist.

## Operating Boundaries

- Source documents own project meaning, and the selected backend owns current work state;
  internal handoff payloads are hidden
  unless they are needed for audit, debugging, or verification.
- Stable source-owned IDs and refs provide the default lookup path. Routine discovery
  starts from known sources and follows selected relations within explicit budgets.
  Linker reconstructs artifact context when needed; full audits are reserved for
  requested audits, release verification, or scope conflicts. A disposable cache is
  optional and never a permission prerequisite.
- Freshness covers worktree identity, the sorted discovery path set, and raw file
  bytes. Cache loss, staleness, corruption, or contention falls back to source
  discovery and never makes the cache authoritative.
- Linker is source-write-free and may be used without separate permission. It is the sole canonical
  graph mutation decision owner; Author, Main, or a permitted Coordinator recheck baselines and apply
  patches only on their own source surfaces. Current apply does not use HMAC owner receipts.
- Coordinator always requires user permission for its work scope. Directly
  invoking `keystone-coordinator` counts as that permission.
- Without an external coding skill, Coordinator may execute bounded repository work directly. With an
  external skill, that worker owns implementation while Coordinator owns context provisioning and
  Keystone closure supervision through Linker and Author.
- Ordinary implementation does not require a fixed worktree, concurrency, or delegation
  strategy. The user, host, or injected worker contract chooses the execution
  environment. Full connection reviews use the snapshot worktree described above.
- Missing optional cache or historical trust material produces a source-backed partial/structural
  result, not an external-folder permission request. It never becomes a fake authority pass.

## Repository Status and Sources

The authoritative current work and acceptance state remain in the selected backend, so README status
does not become a competing authority. Runtime packages include lean current closure plus read-only
historical compatibility adapters and Artifact Graph synchronization contracts; consult these sources
for current status:

- [`00_docs/key-context-map.md`](00_docs/key-context-map.md)
- [`00_docs/standards/01_key-project-standard.md`](00_docs/standards/01_key-project-standard.md)
- [`00_docs/standards/bootstrap/key-standard-bootstrap.md`](00_docs/standards/bootstrap/key-standard-bootstrap.md)
- [`00_docs/works/00_key-index.md`](00_docs/works/00_key-index.md)
- [`00_docs/standards/key-standard-managed-work-state.md`](00_docs/standards/key-standard-managed-work-state.md)
- [`00_docs/standards/key-standard-management-review.md`](00_docs/standards/key-standard-management-review.md)
- [`skills/keystone-init/references/work-structure-and-review-mode.ko.md`](skills/keystone-init/references/work-structure-and-review-mode.ko.md)

The older `work-package-doc-architect` and `subagent-work-coordinator` projects
remain historical prototype references, not runtime dependencies.

## License

Licensed under the Apache License, Version 2.0. See [LICENSE](LICENSE).
