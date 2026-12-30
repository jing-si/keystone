#!/usr/bin/env python3
# keystone: id=key.code.orchestration.cpm kind=output_artifact artifact_kind=code locator.symbol=plan produced_from=key.work.r035-c.w01.order governed_by=key.standard.skill.orchestration
"""Read a remaining-work network on stdin. Compute dependencies and optional CPM only."""
from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass
from graphlib import CycleError, TopologicalSorter
from typing import Optional


@dataclass(frozen=True)
class Task:
    name: str
    after: tuple[str, ...]
    remaining: Optional[int]
    hold: Optional[str]


def unique_object(pairs: list[tuple[str, object]]) -> dict:
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Repeated field: {key}")
        result[key] = value
    return result


def label(value: object) -> str:
    if not isinstance(value, str) or not value or value.strip() != value:
        raise ValueError("Expected a non-empty label without surrounding whitespace.")
    return value


def inputs(data: object) -> tuple[dict[str, Task], Optional[str]]:
    if not isinstance(data, dict) or data.keys() - {"tasks", "unit"}:
        raise ValueError("Expected tasks and an optional time unit.")
    rows = data.get("tasks")
    if not isinstance(rows, list) or not rows:
        raise ValueError("Supply at least one remaining task.")
    unit = label(data["unit"]) if "unit" in data else None
    tasks = {}
    for row in rows:
        if not isinstance(row, dict) or row.keys() - {"id", "after", "remaining", "hold"}:
            raise ValueError("Unknown task format or field.")
        name = label(row.get("id"))
        if name in tasks:
            raise ValueError(f"Repeated task: {name}")
        deps = row.get("after", [])
        if not isinstance(deps, list):
            raise ValueError(f"Expected an array of prerequisites for {name}")
        after = tuple(label(d) for d in deps)
        if len(set(after)) != len(after):
            raise ValueError(f"Repeated dependency for {name}")
        duration = row.get("remaining")
        if duration is not None:
            if type(duration) is not int or duration < 0 or not unit:
                raise ValueError("Estimates require nonnegative integer ticks and a shared unit.")
        hold = label(row["hold"]) if "hold" in row else None
        tasks[name] = Task(name, after, duration, hold)
    return tasks, unit


def timing(order: list[str], tasks: dict[str, Task], unit: str) -> dict:
    """Forward and backward passes with a common finish for all sinks."""
    early = {}
    finish = {}
    parent = {}
    for name in order:
        task = tasks[name]
        predecessor = max(task.after, key=finish.get, default=None)
        parent[name] = predecessor
        early[name] = finish[predecessor] if predecessor is not None else 0
        finish[name] = early[name] + task.remaining

    last = max(order, key=finish.get)
    duration = finish[last]
    latest_finish = dict.fromkeys(order, duration)
    times = {}
    for name in reversed(order):
        task = tasks[name]
        start = latest_finish[name] - task.remaining
        times[name] = dict(early_start=early[name], early_finish=finish[name],
                           late_start=start, late_finish=latest_finish[name],
                           total_float=start - early[name])
        for dep in task.after:
            latest_finish[dep] = min(latest_finish[dep], start)
    path = []
    while last is not None:
        path.append(last)
        last = parent[last]
    return dict(unit=unit, duration=duration, critical_path=path[::-1],
                critical_tasks=[n for n in order if times[n]["total_float"] == 0],
                times=times)


def plan(tasks: dict[str, Task], unit: Optional[str]) -> tuple[dict, list[dict]]:
    """Return independent candidates even if another branch has a missing input or cycle."""
    diagnostics = []
    graph = TopologicalSorter()
    for task in tasks.values():
        graph.add(task.name, *(p for p in task.after if p in tasks))
        for dep in task.after:
            if dep not in tasks:
                diagnostics.append(dict(code="missing_dependency", task=task.name, missing=dep))
    try:
        graph.prepare()
    except CycleError as exc:
        diagnostics.append(dict(code="dependency_cycle", cycle=exc.args[1]))
    order = []
    held = {}
    while graph.is_active():
        batch = sorted(graph.get_ready())
        for name in batch:
            task = tasks[name]
            unavailable = [p for p in task.after if p not in tasks or p in held]
            if task.hold or unavailable:
                held[name] = dict(reason=task.hold, dependencies=unavailable)
            else:
                order.append(name)
        graph.done(*batch)

    unresolved = sorted(tasks.keys() - set(order) - held.keys())
    missing_time = [t.name for t in tasks.values() if t.remaining is None]
    cpm = None
    if unit and not (diagnostics or held or missing_time):
        cpm = timing(order, tasks, unit)
    return dict(order=order, ready=[n for n in order if not tasks[n].after],
                waiting={n: tasks[n].after for n in order if tasks[n].after},
                held=held, unresolved=unresolved, missing_time=missing_time, cpm=cpm), diagnostics


def main() -> int:
    argparse.ArgumentParser(description=__doc__).parse_args()
    try:
        data = json.load(sys.stdin, object_pairs_hook=unique_object)
        result, diagnostics = plan(*inputs(data))
    except (ValueError, RecursionError) as exc:
        diagnostics = [dict(code="invalid_network", message=str(exc))]
        result = {}
    print(json.dumps(dict(schema_version=1, status="fail" if diagnostics else "pass",
                          diagnostics=diagnostics, summary=dict(errors=len(diagnostics)),
                          result=result), ensure_ascii=False))
    return int(bool(diagnostics))


if __name__ == "__main__":
    sys.exit(main())
