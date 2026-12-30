---
name: keystone-orchestration
description: "Direct independent work sessions toward one delegated Keystone Mission (오케스트레이션, 미션 지휘). Use for dependency planning, CPM, authorized session dialogue, handover and integrated verification. Use keystone-mission for goal authoring and keystone-coordinator for work inside one session. A plan or a mission ID alone does not authorize sending messages."
---

<!-- keystone: id=key.skill.orchestration kind=output_artifact artifact_kind=skill_source -->
<!-- keystone: produced_from=key.work.r035-c.w01.order key.work.r035-c.w02.order -->
<!-- keystone: governed_by=key.standard.project key.standard.skill.orchestration -->

# keystone-orchestration

Own the mission outcome. Each independent participant keeps its own context and handles
execution and verification. Use natural conversation in the developer's language. Do not
create a task queue or require participants to adopt a reporting schema.

**Write only the authorized Mission record through keystone-mission.** Direct the authorized
participant to use Author for orders and standards, and the project's normal process for code,
work status and closure. Never perform those writes as director or ask someone else to exceed
either party's mandate. You can schedule, review, return and request corrections within scope.

## Establish the mandate

1. Determine whether this is a plan, live direction, resumption or review. A planning request
   permits analysis. Separate authorization to contact the named participants, share material,
   delegate changes, record a handoff and close work. Respect the host's actual capabilities.
2. Read the current mission via keystone-mission or its original in the resolved document root
   (`missions/m001-{slug}/key-mission.md`). Recover the confirmed revision, constraints,
   exclusions, observable acceptance conditions and any open decisions. Ask about a consequential
   gap once. Use Mission to define or change a goal. A draft can support planning. Do not
   launch work from a draft, an unconfirmed revision or a reference alone.
3. Map the whole applicable standards structure, governing decisions and project guidance.
   Read the relevant sources and orders, their dependencies, progress, changed artifacts,
   remaining work and actual assignments. Use Reader when available. Before consequential
   directions, resumption and integrated review, recheck those versions and current authority.
   If the goal moves, retain prior evidence with its limits and revisit affected conclusions.
4. Map each condition to an existing deliverable, owner, proof and gap. Prefer one session for a
   Round with its children unless the developer assigns them separately. A single Work or Step
   can suffice. Work references never transfer ownership. Preserve unrelated work.

## Separate a missing entry from a new decision

Keep independent authorized work moving while discussing improvements with the developer.
Use Mission notes to distinguish ideas, agreements, specific permissions and changes verified
at source. When a proposal is ready, summarize the affected work, changed behavior, impact and
exact decisions needed together. Carry out only approved parts. If the goal or acceptance
conditions change, follow Mission's revision rules. Confirm the changed goal before directing
affected work. Reuse explicit decisions already given for that revision.

Compare the current standard, order, decisions and exclusions for the same case. Check both
the delegated scope and the participant's authority. A mention, another Mission's assignment
or a participant's assurance cannot grant permission.

| Finding | Direction |
|---|---|
| Both sources agree | Direct the agreed work and verification. |
| The standard settles a requirement missing from an in-scope order | Have the order owner add the missing coverage and checks without asking again. |
| The order establishes an approved behavior missing from the applicable standard | Have the authorized owner align the standard within that decision. Do not reopen the decision or generalize a local exception. |
| Sources appear to disagree or wording may be tentative | Ask the owner for the original clause, version and decision. Resolve outdated notes. If valid alternatives still conflict, hold the affected work, show the different outcomes and ask the developer to decide. |
| Neither source settles the matter, or the change expands scope | Hold only the affected change and its dependents. Request the missing decision or delegation. |

For a standards change, have the owner put an alignment Step before affected implementation.
Wait for alignment of the standard and order, verification and Main acceptance. Resume only
work already delegated for execution. A document fix alone does not prove the behavior.

Only the developer can approve new parent or child Rounds. Group concrete IDs, parentage,
purpose, need, scope and completion criteria in one proposal. Never use blanket permission or
hide new scope inside a Step. If creation alone was approved, leave execution pending. When no
participant can create it, record the granted permission and blocker, then ask only for an
authorized owner. Check for prior creation before handing off the approved items.

## Decide the next move

Start with the orders' dependencies. Ask owners about newly discovered links. Identify what
actually unblocks each consumer, including required tests and acceptances. Confirm before
changing a disputed dependency. Parallelize independent preparation. Do not direct dependent
execution until every required input has passed. Treat policy conflicts and competing writes
separately. Hold affected outputs and dependents. Use one authorized writer against the latest
shared source when edits overlap.

Use [dependency planning](references/planning.md) for joins, cycles or estimates. Run the
bundled calculator for CPM when durations are supported. Without them give the order, joins
and wait reasons. Update after a change in scope, inputs, availability or verified work.
A ready dependency does not identify an available or authorized participant.

## Direct and review

- Before contact or handoff, read [session dialogue](references/sessions.md). Recheck the
  approved route and current assignment. Check availability when uncertain. Give the developer's
  direct work priority. Separate an intermediate question, delivery and Round closure.
- Before accepting a result or passing a dependency, use [integrated review](references/review.md).
  Check the actual version, shared event, evidence and exceptions. Request just the missing
  facts. Return failures to the responsible participant within scope. Keep unknowns open.
- Report what is proven, what is pending, who acts next and why. Keep actual work progress in
  the participant's records. Use the [Mission handoff example](references/sessions.md#recover-a-mission)
  for decisions, evidence and pending actions. Do not invent a second state store. Submit a
  verified result for final review. Only the developer accepts the mission.
