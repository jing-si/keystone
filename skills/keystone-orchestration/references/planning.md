<!-- keystone: id=key.skill.orchestration.planning kind=output_artifact artifact_kind=skill_source produced_from=key.work.r035-c.w01.order governed_by=key.standard.skill.orchestration -->

# Dependency planning

Draw the smallest remaining network that explains each handoff. Name the artifact and source
for each edge, including any required sign-off. Keep estimates and their basis with the plan.
Use a sketch for a simple sequence. The calculator takes a temporary planning input prepared
by the orchestrator. It never contacts sessions, edits files or reads the project.

When signup W01 appears to require issuance, and issuance appears to require W01, ask which
input is consumed. If the accepted contract and retry example in signup S02 are sufficient,
the real sequence can be S02 → issuance → signup S03 → integrated review. Keep W02 out.
If the whole Work really must be accepted first, surface the cycle. Do not remove a gate to
make scheduling easier.

## Calculate the remaining critical path

From the skill directory run `python3 -IB scripts/cpm.py` with JSON on standard input.
Use the installed script's absolute path from another directory. For example, with illustrative
estimates in minutes and independent preparation for review, use the following input.

```json
{
  "unit": "min",
  "tasks": [
    {"id":"signup/S02", "remaining":2},
    {"id":"issue", "after":["signup/S02"], "remaining":5},
    {"id":"signup/S03", "after":["issue"], "remaining":1},
    {"id":"prepare", "remaining":4},
    {"id":"review", "after":["signup/S03","prepare"], "remaining":1}
  ]
}
```

- Each unique ID represents remaining work. List direct predecessors in `after`. Remove a
  delivered node **and** its incoming and outgoing edges only after verifying all required
  evidence and approvals. A sender's “done” by itself does not retire a dependency.
- Use `hold` with a short reason such as “awaiting developer” for an unavailable actor, unknown
  permission, an unresolved conflict or a required external decision. Omit unknown durations.
  Use a common integer time unit with a basis for each estimate. Zero is a known milestone.
- `ready` means no remaining input or explicit hold. `waiting` names remaining inputs.
  `order` is one topological order, independent tasks can overlap. `held` includes descendants.
  A missing dependency or cycle returns nonzero with diagnostics. Investigate `unresolved`
  nodes, which may depend on a cycle. Only independently verified unaffected branches can proceed.
- A complete network yields early/late starts and finishes, total float, all critical tasks
  and one longest path. The example takes nine minutes with four minutes of float on preparation.
  The result assumes no extra resource contention. Account for shared staff and shared writes
  before dispatch. Any hold, unresolved input or missing estimate suppresses whole-network CPM.
  Never promise a completion time from those partial data.
