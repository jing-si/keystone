# Discussion records and state CLI

The moderator owns the report, index, profiles, official turns and state log. Each
panelist may write checkpoints only in its own directory. Apply Author's source conventions
to the report. The moderator judges evidence and checks the meaning of links.

## Hand off a Talk result

Use the user's latest instruction to identify what may be saved. Talk itself writes
nothing. Pass only the requested content and its limits to the responsible workflow.

- **Idea note.** For “아이디어로만 저장”, give `keystone-ideas` the proposal, why it
  mattered and any relevant caveat. Let Ideas check for duplicates and save the note.
  This creates no Round, Work Order, Discussion or implementation task.
- **Work Order.** For “작업서로 정리”, give `keystone-author` the authorized target,
  goal, constraints, evidence, recommendation, actual decisions and open questions.
  Use real sources when available. A Talk needs no intermediate note or Discussion.
  Respect the user's choice of Round and the Author rules for creation. Stop after
  the requested document work unless execution is explicitly authorized too.
- **Discussion.** Only explicit permission to create a Discussion permits conversion.
  A request for a summary or future recall alone stays in chat. If the intended
  destination is unclear, ask before writing. A handoff never expands permissions.

## Consult an existing Discussion

When a D number is given as evidence, use [read-only inspection](#state-commands)
and the index to locate the moderator's report. Check the ID and status. Read the
relevant section and follow only needed links to original exchanges or experiments.
Keep the source's objections, limits and adoption status clear. Do not transfer its
panel or authority. If the source or version cannot be verified, flag the gap.

Leave its report, index entry, profiles, turns and events intact, even for a paused
or closed order. A reference grants no permission to resume it or create another.
For an explicit continuation of an open order use its existing ID and
[recovery rules](#actions-and-recovery). Never reopen a closed order.

## Convert a Talk to Discussion

Check [creation and first-turn permission](../SKILL.md#permission-to-create-and-proceed)
before allocating an ID or writing anything. If conversion is declined, keep the
permitted review in Talk. Do not register the refusal or repeat the same proposal.

1. Reuse the goal, latest directions, constraints, agreed cadence, fixed panel IDs,
   roles and authorized sources. Carry over the whole roster even when only a subset
   spoke last. Resolve only missing required choices. Keep holds and access limits.
2. In the [single report](#one-report-from-opening-through-closure), label the prior
   exchange as Talk background. Separate attributable words available in chat from
   the moderator's summary. Preserve the recommendation, objections, unresolved
   questions and any actual user decisions. Cite verified sources and versions only.
   Mark gaps explicitly. Never reconstruct a missing quotation, vote or version.
3. Register one new Discussion using the ordinary index, report and
   [panel setup](#before-a-turn). The shared report carries the Talk background.
   Create no retrospective turns, receipts, checkpoints or experiment logs. Keep
   Talk out of the official turn count. Check the registered ID and roster before
   proceeding. On interruption inspect existing files and state before retrying.
4. “정식 논의로 전환” stops at registration. “정식 논의로 전환하고 바로 이어가세요”
   also permits T01 within the agreed scope. Start with the outstanding question.
   Acknowledge exposure to the Talk background. Only real Discussion contributions
   can be cited as official replies.

## Markdown under the resolved document root

- discussions/00_key-index.md maps ID, title and related Rounds to the one key-discussion.md.
  Pick the next D number after both existing orders and registered state, at least three
  digits. Never reuse an ID. Use discussions/d001-topic/ for D001. Link from the order to
  the original Work sections. Registration does not start or approve any Round.
- key-discussion.md owns the mandate, current synthesis and final judgment. Replace stale
  conclusions in place and explain substantive changes. Link to the participant profiles
  and turn logs. Do not give each panelist a report copy.
- participants/c/key-participant.md contains the person, assigned knowledge and accumulated
  experience. key-progress.md links each saved step to its own immutable references/*.md.
  Keep all three under the stable participant ID. See [panelist recovery](#panelist-recovery).
- turns/t01.md contains D/T/P IDs, purpose, roster, source versions, prior contributions,
  shared and individual prompts, protocol, each attributed contribution (e.g. T01-J),
  missing responses, objections, revisions, decision points and next agenda. Record the
  user's actual instruction separately from the moderator's interpretation. Cite durable
  evidence, not private reasoning. Preserve the reviewed excerpts, the original reactions,
  correction requests and explicit links to earlier arguments. Link back to the report.
  Save a section before registering the corresponding event.
- experiments/e001/key-experiment.md fixes protocol version, limits and criteria. Separate
  participant result.md and reproduce.md under e001/<participant>/ and a comparison.md.
  Keep raw data and disposable scratch outside the records. Never copy secrets into prompts.

## One report from opening through closure

Use this example's field layout. Replace the example ID, date, references and text with
actual values in the project language. Use stable section IDs for independently reusable
findings. Resolve key.refs to real owners and include readable links to their local sources.

```markdown
---
doc_type: discussion
created_at: "2026-12-15"
document_lifecycle: active
approval: {state: pending}
key:
  id: key.discussion.d001
  kind: source_document
  refs: [key.work.order-count-forecast]
---

# D001 When should a demand spike affect the forecast?

[Discussion index](../00_key-index.md) · Through T02 · Awaiting user input

## Moderator assessment

Keep the current baseline for now. In four simulated weeks the candidate cut mean
absolute error from 8 to 6 orders per week but raised average overprediction from
1 to 4 orders per week. The team has yet to set a tolerable bias. These figures
cannot establish store accuracy.

## Goal and boundaries

Compare the update rules for orders (K) and products (S) using the existing local study.
P01 checks repeated events. Compare absolute error and bias. Stop after six turns or
once the tradeoff is clear. Ask after each turn. No product changes.

## Initial panel settings (2)

| Panelist | Personality and role | Assigned sources |
|---|---|---|
| [K Professor](participants/k/key-participant.md) | Checks the assumptions behind every comparison. | R023-K |
| [S Operator](participants/s/key-participant.md) | Looks for practical effects of promotions. | R023-S |

<!-- key: id=key.discussion.d001.growth refs=key.work.order-count-forecast -->
## Which observations support growth?

[T01](turns/t01.md) found cancellation in average error. [K's T02 reply](turns/t02.md#k)
addresses that finding. [S's new objection](turns/t02.md#s) about a two-week promotion
still awaits K. [Comparison](experiments/e001/comparison.md)

## Decisions and remaining questions

No rule adopted. Next, ask K whether the new counterexample changes its recommendation.
```

- Before T01 record the user's goal, roles, sources, constraints, criteria, resources,
  cadence and stopping conditions. Leave positions open. Include only existing links.
  Preserve the neutral question in the opening log. When the original wording reveals a
  preference, retain it in the user's message until independent returns are collected,
  then append the exact wording with attribution before synthesis. If the original must
  be shared up front or is already visible, record the exposure. Never reconstruct a
  missing quote or withhold authority, safety, scope or stop instructions.
- From the first synthesis through closure, make the opening paragraph useful on its own.
  Give the goal, recommendation and decisive comparison. Include why a close alternative
  lost, what could reverse the advice and any relevant user decision. If the choice is
  unresolved, say what to investigate first and why.
  Even when deferring judgment, put the size of the observed problem and any relevant
  limit on the proposal's effect **in that paragraph**. Keep a conditional bound with
  its premise, e.g. "If … stays fixed, this change can add at most …". Keep both when
  shortening the text. Cut secondary detail first. Match comparison groups, denominators,
  periods and calculations to the source. Distinguish upper bounds from expected gains.
  Aggregate counts alone cannot establish group overlap or causation. Use the existing
  report structure and turn.
- Summarize progress by issue, distinguishing observations, assumptions, panelist positions,
  moderator judgments and explicit user choices. Link each important change or unresolved
  challenge to its evidence.
  Link a new option to the original proposals, the objection it addresses and the person
  who proposed the revision. Identify a moderator inference even when it draws on several
  panelists' ideas. Preserve their individual positions.
  Keep one line per consequential open objection in the report under `## 미해결 쟁점`
  (or `## Open objections` in English). Use a bullet with the questioner, target, specific
  claim and evidence needed. Move resolved points to the synthesis with a link to the
  reply. Retain the original exchange in its turn log. A correct summary can still
  describe a disagreement. Record the status of each claim separately from summary review.
- At closure keep this path and ID. Record the last completed turn, reason for ending,
  material dissent, limitations, recommendations and affected Round refs. Link the user's
  answer separately. Cancellation leaves a partial report. Neither closure nor document
  approval grants policy adoption or authorizes a new Round. Keep creation date stable.
  Document lifecycle and approval are independent of execution. Changed meaning resets
  approval to pending until explicitly accepted under project rules.
- For older records, keep existing paths, original turns and any legacy key-conclusion.md
  as history. Do not rewrite closed discussions on inspection. On authorized continuation
  bring the existing report into this format between turns and supply report on start
  once to bind the old log. Never invent prior digest checks or panelist confirmations.

## State commands

Run the installed scripts/discussion.py with Python 3.9+. Use the resolved absolute document
root in place of DOCS. It must already exist. List and show never create storage. They are
moderator commands. Delegated panelists use [handoff](#panelist-recovery) directly.

    python3 -IB scripts/discussion.py --docs DOCS list
    python3 -IB scripts/discussion.py --docs DOCS show D001
    python3 -IB scripts/discussion.py --docs DOCS show D001 --brief
    python3 -IB scripts/discussion.py --docs DOCS apply D001 --revision 0

Use `--brief` on selection for outstanding work and the next actor. Read material
objections in the report. Ready and received describe saved work even during a hold.
Check `issues`, `report_issue` and the current user direction before any action.
The v1 reader keeps historical events as recorded. New decline dispositions and
source confirmations require the updated runtime for all writers and readers of state.
Keep support for unmarked histories while v1 records exist.

Apply accepts one JSON object on stdin. Use revision 0 only for creation, then the exact
revision just read for this discussion. Examples below are alternatives, never a script
to replay. Never manufacture a user response. Do not print raw state by default.

    {"action":"create","title":"Forecast updates","panels":[{"id":"B","label":"교수","persona":"통계적 근거를 꼼꼼히 검토한다.","sources":{"R023-K":"works/r023-model/r023-K/00_key-index.md"}},{"id":"C","label":"운영자","persona":"운영 부담과 예외를 살핀다.","sources":{"기준서(전체)":"standards/00_key-index.md"}}],"mandate":"Compare existing evidence only","mode":"guided","limit":6,"continuity":true,"report":"discussions/d001-forecast/key-discussion.md"}
    {"action":"start","kind":"opening","participants":["B","C"],"prompt":"P01 — Give independent baselines and limitations"}
    {"action":"reply","turn":"T01","participant":"B","result":"submitted","evidence":"turns/t01.md#b","report_sha256":"<panelist's SHA-256>","review":"initial"}
    {"action":"reply","turn":"T01","participant":"C","result":"unavailable","evidence":"turns/t01.md#missing-c"}
    {"action":"finish","turn":"T01","summary":"Insufficient K coverage. Next, review J only."}
    {"action":"start","kind":"cross_review","participants":["C"],"prompt":"Review B's counterexample"}
    {"action":"reply","turn":"T02","participant":"C","result":"submitted","evidence":"turns/t02.md#c","report_sha256":"<panelist's SHA-256>","review":"initial","reply_to":["T01/B"]}
    {"action":"ask","reason":"tradeoff","question":"Should lower bias take priority over lower mean error?"}
    {"action":"answer","decision":"redirect","instruction":"Prioritize bias. Recompare both baselines."}
    {"action":"answer","decision":"decline","on_decline":"keep","instruction":"No extra data. Use the existing sample."}
    {"action":"answer","decision":"decline","on_decline":"pause","instruction":"Skip the trial and hold the discussion."}
    {"action":"set_mode","mode":"each_turn","instruction":"Wait for me after each round of replies."}
    {"action":"pause","instruction":"Hold while I check the sample."}
    {"action":"resume","instruction":"Continue with the same sample."}
    {"action":"redirect","instruction":"Exclude partial days. Reopen the comparison."}
    {"action":"cancel","instruction":"Stop this discussion."}
    {"action":"conclude","summary":"No adoption decision. See key-discussion.md."}

## Panelist recovery

For new persistent discussions set `"continuity":true` on create. Existing v1 orders
without the flag retain their original workflow and flat briefs. Inspect those in place.
Never backfill profile versions or checkpoints from memory. The commands below use the
same `python3 -IB scripts/discussion.py --docs DOCS` prefix as apply. They leave the
moderator revision unchanged. Profile and checkpoint read one JSON object from stdin.

### Before a turn

For a new order supply the complete `panels` array on create. Its length is the panel
count (1–3). Give each member an `id`, one-word `label` and natural-language `persona`.
Use ASCII letters, digits, hyphens and underscores for IDs, starting with a letter
or digit. Folder names are lowercase and must be unique. Use real paths in place of
example paths. Do not pre-create the participants directory. The CLI stages all profiles
and derives the v1 `participants` list. Do not submit both fields. Existing v1 orders
remain readable without migration. Keep the separate `profile` command for older orders
missing a profile and for knowledge or experience additions between turns.

Omit `sources` for a panelist with no individual assignments. An empty object
causes `invalid_source`. A reference used by the moderator does not automatically
become an assignment. For assigned sources, map labels to Markdown paths relative
to DOCS. Use `works/` for Rounds or Works, the corresponding moderator report for
another D number and `standards/` for named standards. Both 전체 and 전체 정독
start at the standards index.
See [reading scopes](participation.md#assigned-sources). Each link and assignment
digest is stored in the profile. Use optional Markdown `knowledge` for section IDs,
scope and caveats. Keep actual experience in the panelist's own records.

    {"label":"교수","persona":"C tests ideas using small counterexamples.","sources":{"D002":"discussions/d002-model/key-discussion.md","기준서(데이터)":"standards/06_key-data-standard.md"},"knowledge":"Review only the monthly distribution and data consistency clauses."}

Between turns append new knowledge or experience with the same command and the
`profile_sha256` from `handoff D001 C`. Cite turn and source links, including the
reason for an opinion change. Never replace the person. Preserve unassigned panelists.

    {"previous_sha256":"<current profile digest>","knowledge":"R023-Q via A in [T02](../../turns/t02.md#a).","experience":"B's staffing question led me to compare shortfalls separately."}

### Save during work

Run `python3 -IB scripts/discussion.py --docs DOCS handoff D001 C` to read the latest
saved step, the current turn, receipt and
permission to work. The panelist reads the actual report and computes its own SHA-256.
Use `checkpoint D001 C T02 --step 1` for the first save. Always take the next integer
after the returned `step`, across turns for this panelist. The first step of each assigned
turn is started. Use progress whenever a relevant source, assumption, experiment input,
result, failure or position changes. Save assumptions before computing. Finish with
ready and the complete attributable response including review, evidence and reply target.

    {"stage":"started","report_sha256":"<own digest>","note":"B asks about staffing","next":"Compare weekly totals","details":"[T01/B](../../../turns/t01.md#b). Week 2 was marked before observing orders."}
    {"stage":"progress","report_sha256":"<own digest>","note":"Inputs and WAPE saved","next":"Calculate weekly shortfalls","details":"Include the four rows, source versions, formula and results here."}
    {"stage":"ready","report_sha256":"<own digest>","note":"Return prepared","next":"Moderator receipt","details":"Full response to T01/B including review and links to the earlier evidence."}

Use one line for note and next. The details field accepts multiline Markdown. The CLI
publishes a new reference, then atomically updates the progress index. Never edit either
by hand. Use the approved experiment directory for larger results and link them here.
When a panelist lacks write access, the moderator may record that panelist's actual
intermediate returns. Never invent a panelist's version check. No background autosave.

### Recover and deliver

1. The moderator checks `show D001`, `handoff D001 C` and outstanding host jobs. Obey
   stops, pending questions, redirects and changed input versions before retrying.
   Confirm the old worker has stopped. Do not send another panelist's notes or the
   expected digest to a replacement. Use the same person and current turn.
2. For `assigned` start the new turn. For `in_progress` read the profile, shared report,
   original question, progress and linked evidence. Verify inputs, state what survived
   and continue at the first unfinished step. A prior turn's last entry is history.
3. For `unindexed` stop. Read the pending file and compare the inputs, note, next step
   and actual bytes. Only after verification use `reconcile D001 C --sha256 DIGEST`
   with its independently checked digest. This indexes a saved file without rerunning
   the work or submitting a reply. A changed, missing or conflicting record requires
   inspection and recovery of the original. Never bless an altered record.
4. For `ready` collect the saved response from `last.reference` under the participant
   directory. Check it against the original question, preserve it once in the turn
   and register one submitted reply. A ready return is still missing from the official
   log, but is excluded from dispatch. On `received` consult the receipt and skip
   delivery. After finish, handoff retains `last_receipt` with its turn and evidence.
   Compare its turn ID before acting on an earlier receipt. Failed and unavailable
   returns are never converted into completed statements.
5. Link the attributed return and supporting references. When relevant, invite the
   original questioner to check the answer in a later turn. Keep actual findings,
   synthetic examples and unresolved decisions distinct.

### Version checks for persistent discussions

1. Write the report first. Always specify its document-root-relative path on create.
   Unbound v1 events remain readable for compatibility. Never omit the binding for a new
   persisted discussion. The path must match the D number and stay fixed.
2. Start records the report's raw-byte SHA-256. Read show before dispatch. On report_issue
   stop dispatching and reconcile the saved input. Never silently reuse a changed version.
   The next turn must start from the published digest. Record ordinary checkpoint answers
   in the turn log and state, passing the direction alongside the unchanged report. If the
   user changes a premise, redirect explicitly before revising it. Preserve partial results.
   Keep the report binding across redirects and never use redirection to bypass a conflict.
3. Before dispatch, checkpoint, receipt and synthesis check the assigned entry documents.
   A changed or missing pin appears under the affected panelist's `source_changes`.
   Compare the exact passages, dependent claims and calculation. Stop that work if the
   file is unavailable or impact remains unclear. Never clear a change just because
   it is called a typo. If meaning and conclusions are unaffected, record the reason
   and observed digest with apply, for this panelist, source and turn only. For example,

       {"action":"confirm_source","turn":"T01","participant":"B","label":"R023-K","source_sha256":"<observed lowercase SHA-256>","reason":"Only heading spacing changed. Counts and cited calculation match."}

   A second change requires fresh verification. For a changed premise preserve the
   earlier returns, redirect within authority and reassess the affected claims in a
   new turn. Between turns append the verified source with the same label using
   profile to supersede its pin for future work. Keep the previous assignment intact.
4. For submitted results use the panelist's own lowercase digest and review of their prior
   representation. Use initial for a first contribution, confirmed for an accurate summary,
   correction for a specific correction, uncertain for an unresolved reading. None implies
   endorsement. A mismatch requires a reread or an explicit failure. For replies to panelists,
   include reply_to entries as Tnn/participant for submitted contributions from completed
   earlier turns. Identify the exact claim in Markdown. For a moderator proposal cite the
   relevant report passage instead. Omit review fields on other result types.
   Before receipt save the complete response under a unique heading such as `## B`
   in turns/t01.md. Give evidence relative to the report, e.g. `turns/t01.md#b`.
   In personal records resolve relative links from their own locations. Compare the
   actual text and attribution with the ready return. A valid heading alone proves
   neither. Repair a bad link and collect once without rerunning the panelist.
5. Once all replies are recorded, update the report with a relative Markdown link to the
   nonempty turns/tNN.md file (lowercase, e.g. turns/t02.md). Finish records the changed
   report digest. If interrupted after writing, check show and the saved report before
   retrying finish. Do not reassign completed panelists. At closure update the same report
   before conclude. Only reply accepts an externally supplied report digest. A matching digest
   verifies version consistency, not the panelist's understanding. Check the substance too.

### Actions and recovery

- Kinds: opening, information, cross_review, challenge, clarification, proposal, simulation,
  verification, revision, synthesis, conclusion. Use a subset of registered participants.
  A discussion has 1–3 fixed participant refs, excluding the moderator. The limit field
  controls turns only. Earlier orders with more than three candidates retain their original
  history. Use the roster returned by show, which keeps previously assigned representatives.
  If more than three remain, new assignments and replies are blocked (participant_limit).
  Do not select a subset silently or split a roster across turns to bypass the cap.
  Use submitted for actual delegate returns, unavailable or failed
  for missing returns, and source_review for the moderator's own single-session reading.
  A source_review is never an independent vote or a simulated participant quotation.
  For example, when only K's document is available, cite it and use result source_review.
- Guided proceeds inside the mandate. With each_turn, finish creates a checkpoint.
  Include a proposed next step and one question in that summary. Wait even before closing.
  Use set_mode on a user's explicit direction to change cadence without dismissing
  a pending question. Declining a checkpoint pauses the session until explicit resumption.
  Reasons for ask: scope, criteria, access, budget, tradeoff, checkpoint, authority.
  Do not count a question or pause as a new turn.
- Simulation starts also require protocol, e.g. "E001-v1". Include already explicitly
  authorized versions in create's optional protocols array. Otherwise ask with a protocol
  field and the exact scope/cost in the question, then wait for explicit agreement.
  Only answer with decision continue adds that proposed version. Never repurpose an ID.
- Answer decisions: continue on unchanged terms or approval of the stated proposal, redirect
  when premises change, decline to drop the proposal and replan within existing terms, stop
  to cancel. Only attach a new limit or mode on explicit user direction. Add representatives
  outside the roster via a new, approved discussion. When the user defers, leave ask pending.
  [Handle answers and corrections during a pause](#input-during-a-pause) without
  resuming. Preserve previous submissions as historical evidence.
- For new non-checkpoint declines, use `on_decline: keep` to refuse only the proposal
  and keep the same turn, receipts, ready returns and budget. During a turn this is
  the default for access and protocol refusals, and for any non-checkpoint refusal
  while paused. If the user also requests a hold, or the refused input is indispensable,
  use `on_decline: pause` in the same answer. Do not write keep
  then pause. Resume only on instruction and recheck prerequisites. A declined checkpoint
  always pauses without this field. Never approve a protocol on refusal. Old v1 declines
  without the field retain their original turn-ending behavior on replay.
- The helper validates transitions, not the authenticity of consent. Only live user input
  can authorize an answer, scope, protocol or extension. Session IDs have no place in state.
  State is a versioned log at state/discussions.json, independent of state/current.json.
  Show derives a current view including question, active turn, missing, dispatchable and
  ordered history. On conflict, missing record, dangling evidence or incomplete write,
  inspect state and the last saved section together before any retry. Never infer acceptance
  or blindly repeat an experiment. On busy or stale_step reread the handoff and state
  before retrying a save. Never delete another writer's lock or resubmit a saved step.

### Input during a pause

Record a hold with `pause`. For a simultaneous refusal and hold, use the single
decline-and-pause answer above. For approval or a correction together with a new
hold, record the hold first. Use the current revision and preserve the user's
direction in `instruction` for each action. Never temporarily resume to register a
decision. A status check uses `show` only. Do not dispatch, collect replies, start
experiments or advance turns while paused.

| User input | Action while paused |
|---|---|
| Decline the optional experiment | Answer the pending question with `decision: decline` and `on_decline: keep`. The question closes and the unfinished turn stays on hold. |
| Allow the proposed experiment | Answer with `decision: continue`. This authorizes only the proposed protocol. The hold remains. |
| Decline and change the premise in the same answer | Use one `answer` with `decision: redirect` and both instructions. Close the question without granting the protocol. Retire the old turn. |
| Correct a premise without answering a question | Use `redirect`. Preserve any separate pending question. |
| Defer a decision | Keep the question open. Use `pause` with the new instruction if the user adds a constraint. |
| Cancel | Use `cancel`, or `decision: stop` for an answer. The order is closed. |

On explicit resumption recover the decisions from full `show` history, then
use `resume` and check the resulting state. Never repeat a settled question or
infer an answer from resumption. With unchanged premises continue the unfinished
turn, collecting ready returns once. After a correction, preserve prior evidence and
recheck only affected claims in a new turn. Never carry a late reply into that turn.
Use updated Discuss and Reader together to replay these v1 event sequences.
