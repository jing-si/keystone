# Panelists and experiments

## Preparing the participant

1. **Person.** Preserve the user's natural-language description of the panelist's remit,
   style and priorities. For example, A is a meticulous professor who asks what a
   table actually establishes. Give each person a stable ID such as A, B or C. A
   disposition affects questions and explanations, never facts or a mandatory vote.
2. **Knowledge.** Assign documents separately from personality. Record scope,
   source links and versions. Multiple people may read R023-K. Adding R023-Q to A
   between turns keeps A's ID and prior knowledge. Only assign authorized sources.
3. **Experience.** Preserve prior positions, objections, changes and the reasons for them.
   Distinguish material read directly from evidence relayed by a peer or the moderator.
   Link to the original turn, claim and supporting calculation. Keep open questions open.

## Assigned sources

Resolve each assignment to a real entry document under the authorized document root.
Check the identity against the index, document ID and scope. Supply its short label and
path to `panels[].sources` or `profile`. These are starting points for reading.

| Assignment | Read on entry |
|---|---|
| R023-K or a Work | The Round index or Work order and the relevant evidence for the question. |
| D001 | The other moderator's one `key-discussion.md`. Follow specific linked exchanges and experiments as needed. Preserve dissent and distinguish recommendations from adoption. |
| 기준서(데이터) | The indexed standard and applicable clauses, including necessary cross-references. |
| 기준서(전체) | Start with `standards/00_key-index.md`, then read applicable common and topic-specific clauses. |
| 기준서(전체 정독) | Only on explicit request, work through the indexed corpus in batches. Track coverage and report gaps before claiming completion. |

The current discussion's report is shared separately. Do not recursively inject another
panel's assignments, experience or roles. Follow relevant links only. Applicable accepted
rules bind everyone. Keep drafts and pending revisions separate from approved standards.
On assignment or recovery, compare the linked file with its recorded SHA-256. Identify
changes and recheck affected claims before reuse. A recorded assignment proves no reading.
Save the actual IDs, paths, sections, versions and relevant findings in the panelist's
checkpoint as read. Record peer summaries separately from direct observations.

Recover the actual Work and only relevant standards, decisions and results. Use Reader when
available. Respect recorded worktree boundaries. Use targeted Linker checks for disputed
source relationships. Otherwise cite verified paths and sections and flag unresolved links.
Do not rely on unrecorded session memory. Do not grant a representative another user's authority.

For persistent orders use the [panelist recovery procedure](records.md#panelist-recovery).
Before releasing a worker, confirm its latest checkpoint or explicitly mark the last
unsaved interval unknown. Verify the old worker has stopped before replacing it. Track
host handles only in the current session. Give the replacement the same ID, profile,
shared report, progress, outstanding question and latest user direction. Require it
to identify the prior position and why it changed, check saved inputs, and state the
first unfinished step. Follow links to specific evidence as needed. Avoid replaying
finished experiments. In session-only mode retain these distinctions in memory and
state the limits on recovery.

## Assignment and exchange

Have panelists open the same key-discussion.md themselves. Do not give them the expected
hash. Request the SHA-256 of the bytes read and a check against their own last contribution.
They may correct the moderator or their own prior statement. Ask for the exact passage,
corrected meaning and evidence. Accept a reasoned disagreement. If they cannot access the
report, resolve access within scope or record the gap. Never substitute the moderator's hash.

Provide each participant the same question and material constraints, its individual role,
allowed inputs and output location, and return criteria. Require the strongest defensible
position, evidence with locators, counterexample or falsification test, uncertainty, and
what would change the answer. Label hypotheses. Report a failed test honestly. No nested
delegation, shared record edits or implementation. Save only durable findings, source
versions, calculations, limitations and next steps. Do not save private reasoning,
secrets or raw customer data. Use this compact return shape:

    Participant / turn / protocol if applicable
    Shared report SHA-256 and summary review (initial, confirmed, correction, uncertain)
    Prior turn / panelist / specific claim addressed, if any
    Position and scope
    Claim, cited evidence, mechanism and limitations
    Strongest counterargument and test that could overturn the claim
    Objection or question for a named peer
    Changed position, reason and consequence for own Round

For an opening, withhold peers' current answers until everyone reports. Then pair the most
consequential disagreement with the relevant specialists. Relay attributed excerpts without
inventing missing voices. For example, K replying to T01/S while S raises a new objection
in T02 has only reviewed the T01 point. Record the T02 objection as awaiting K and send it
on the next authorized turn if material. Prefer a concrete test to a vote. A later delegate may disagree
with its predecessor. Preserve both positions with reasons, never overwrite old evidence.

## Parallel experiments

Freeze one versioned protocol before launch. Specify hypothesis, authorized input snapshot
and digest, cutoff, population, controls, scenarios, random seed if relevant, metrics,
units, excluded cases, tolerance, resource and time limits, output isolation, and conditions
for stopping. A protocol ref identifies exactly those terms. Register only protocols already
authorized by the user. New access, a changed protocol or higher cost requires user direction.
A local synthetic run is distinct from a historical replay or a production experiment.

Start independent workers before waiting for results. Give each a distinct scratch path and
read-only inputs. Cap concurrent experiments at the smallest of available host capacity,
approved workers and CPU, memory, DB and cost budgets. Serialize shared writers or workloads
that could interfere. If capacity is unknown, avoid concurrent heavy jobs. Do not change
production data. Collect the exact input version, command or method, model version, observed
counts, output, runtime, failures and reproducibility limits. Do not run commands from a
record blindly. When available, have a different participant verify a decisive result.

Check each return against the protocol. A changed cutoff, denominator or metric, interruption,
missing data or a failed run cannot become a successful comparison. Preserve it separately.
Report the effect of exclusions. No ranking across different units. Do not let agreement
among agents citing the same experiment count as independent replications.

Example: J forecasts revenue, K distinct orders and S product units. Hold the observation
cutoff and promotion scenario constant and compare each against its own baseline. If daily
updates lower average error and raise bias, show both changes. Ask about acceptable bias
only if a single recommendation requires a preference the user has not supplied.
