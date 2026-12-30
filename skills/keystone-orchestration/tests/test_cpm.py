# keystone: id=key.test.orchestration.cpm kind=output_artifact artifact_kind=test locator.test_name=test_join_and_float verifies=key.standard.skill.orchestration key.code.orchestration.cpm
"""The installed planner has no authority to write or contact sessions."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "cpm.py"


class PlanningTest(unittest.TestCase):
    def run_plan(self, data, error=None):
        raw = data if isinstance(data, str) else json.dumps(data)
        with tempfile.TemporaryDirectory() as work:
            process = subprocess.run([sys.executable, "-IB", str(SCRIPT)], cwd=work,
                                     input=raw, text=True, capture_output=True)
            self.assertFalse(list(Path(work).iterdir()))
        self.assertEqual(process.returncode, int(bool(error)), process.stderr + process.stdout)
        payload = json.loads(process.stdout)
        self.assertEqual(payload["schema_version"], 1)
        self.assertEqual(payload["status"], "fail" if error else "pass")
        self.assertEqual(len(payload["diagnostics"]), payload["summary"]["errors"])
        if error:
            self.assertEqual(payload["diagnostics"][0]["code"], error)
        return payload["result"]

    def test_join_and_float(self):
        tasks = [{"id": "A", "remaining": 2},
                 {"id": "B", "after": ["A"], "remaining": 5},
                 {"id": "prepare", "remaining": 4},
                 {"id": "review", "after": ["B", "prepare"], "remaining": 1},
                 {"id": "separate", "remaining": 6}]
        result = self.run_plan({"tasks": tasks, "unit": "min"})
        self.assertEqual(result["ready"], ["A", "prepare", "separate"])
        self.assertEqual(result["waiting"]["review"], ["B", "prepare"])
        cpm = result["cpm"]
        self.assertEqual(cpm["duration"], 8)
        self.assertEqual(cpm["critical_path"], ["A", "B", "review"])
        self.assertEqual(cpm["times"]["prepare"]["total_float"], 3)
        self.assertEqual(cpm["times"]["separate"]["total_float"], 2)
        self.assertEqual(cpm["times"]["A"]["late_start"], 0)
        tasks[2]["remaining"] = 9
        changed = self.run_plan({"tasks": tasks, "unit": "min"})["cpm"]
        self.assertEqual(changed["duration"], 10)
        self.assertEqual(changed["critical_path"], ["prepare", "review"])

    def test_tied_paths_and_zero_milestone(self):
        tasks = [{"id": n, "remaining": 4} for n in ("A", "B")]
        tasks.append({"id": "approval", "remaining": 0, "after": ["A", "B"]})
        cpm = self.run_plan({"tasks": tasks, "unit": "h"})["cpm"]
        self.assertEqual(cpm["critical_tasks"], ["A", "B", "approval"])
        self.assertEqual(cpm["times"]["approval"]["early_start"], 4)

    def test_blocked_branch_and_unknown_time(self):
        tasks = [{"id": "A", "hold": "개발자 지시 답변 대기", "remaining": 2},
                 {"id": "B", "after": ["A"], "remaining": 1},
                 {"id": "prepare", "remaining": 3}]
        result = self.run_plan({"tasks": tasks, "unit": "h"})
        self.assertEqual(result["ready"], ["prepare"])
        self.assertEqual(result["held"]["B"]["dependencies"], ["A"])
        self.assertIsNone(result["cpm"])
        del tasks[0]["hold"]
        del tasks[0]["remaining"]
        partial = self.run_plan({"tasks": tasks, "unit": "h"})
        self.assertEqual(partial["missing_time"], ["A"])
        self.assertIsNone(partial["cpm"])
        self.assertEqual(partial["ready"], ["A", "prepare"])

    def test_b10_cycle_requires_verified_input_boundary(self):
        tasks = [{"id": "A/W01", "after": ["B"]}, {"id": "B", "after": ["A/W01"]},
                 {"id": "review", "after": ["B"]}, {"id": "independent"}]
        bad = self.run_plan({"tasks": tasks}, "dependency_cycle")
        self.assertEqual(bad["ready"], ["independent"])
        self.assertEqual(bad["unresolved"], ["A/W01", "B", "review"])
        fixed = [{"id": "A/S02"}, {"id": "B", "after": ["A/S02"]},
                 {"id": "A/S03", "after": ["B"]}, {"id": "review", "after": ["A/S03"]}]
        self.assertEqual(self.run_plan({"tasks": fixed})["order"],
                         ["A/S02", "B", "A/S03", "review"])
        self.assertEqual(self.run_plan({"tasks": fixed[1:]}, "missing_dependency")["ready"], [])
        del fixed[1]["after"]
        self.assertEqual(self.run_plan({"tasks": fixed[1:]})["ready"], ["B"])

    def test_bad_input_never_looks_ready(self):
        for raw in ('{"tasks":[],"tasks":[{"id":"A"}]}', "bad", {}, {"tasks": []},
                    {"tasks": [{"id": "A"}, {"id": "A"}]},
                    {"tasks": [{"id": "A", "after": "B"}]},
                    {"tasks": [{"id": "A", "depends": ["B"]}]},
                    {"tasks": [{"id": "A", "remaining": 1}]},
                    {"tasks": [{"id": "A", "remaining": True}], "unit": "m"},
                    {"tasks": [{"id": "A", "remaining": -1}], "unit": "m"}):
            with self.subTest(raw=raw):
                self.assertEqual(self.run_plan(raw, "invalid_network"), {})


if __name__ == "__main__":
    unittest.main()
