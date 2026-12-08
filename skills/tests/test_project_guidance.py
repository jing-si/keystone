# keystone: id=key.test.project-guidance kind=output_artifact artifact_kind=test locator.symbol=ProjectGuidanceTest verifies=key.runtime.project-guidance
"""File behavior tests; these do not establish fresh-agent compliance."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).parents[1] / "keystone-init/scripts/project_guidance.py"
SPEC = importlib.util.spec_from_file_location("project_guidance", SCRIPT)
guidance = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = guidance
SPEC.loader.exec_module(guidance)


class ProjectGuidanceTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.target = self.root / "AGENTS.md"

    def apply(self, document_root="docs/project"):
        plan = guidance.plan_guidance(self.root, document_root)
        return guidance.apply_guidance(plan, semantic_reviewed=True)

    def test_absent_and_idempotent_custom_root(self):
        self.assertEqual(self.apply(), "updated")
        first = self.target.read_bytes()
        self.assertIn(b"docs/project/standards/00_key-index.md", first)
        self.assertNotIn(b"00_docs", first)
        self.assertEqual(self.apply(), "no_change")
        self.assertEqual(first, self.target.read_bytes())
        self.assertEqual([p.name for p in self.root.iterdir()], ["AGENTS.md"])

    def test_append_preserves_non_utf8_and_missing_final_newline(self):
        original = b"# User rules\r\nNo automatic Superpowers.\xff"
        self.target.write_bytes(original)
        self.apply()
        self.assertTrue(self.target.read_bytes().startswith(original + b"\n"))
        self.assertEqual(self.apply(), "no_change")

    def test_new_and_preexisting_guidance_include_work_order_decision(self):
        prefix, suffix = b"# Team rules\n", b"\n# Local policy\n"
        for existing in (False, True):
            with self.subTest(existing=existing):
                if existing:
                    self.target.write_bytes(prefix + guidance.START + b"\nOld guidance\n"
                                            + guidance.END + suffix)
                self.assertEqual(self.apply(), "updated")
                content = self.target.read_bytes()
                block = b" ".join(content.split(guidance.START)[1].split(guidance.END)[0].split())
                for rule in (
                    b"Before asking to edit code or configuration", b"before the first edit",
                    b"Tell the user which path applies and why", b'bare "yes" during a review',
                    b"reuse that review", b"finding from a feature check",
                    b"existing Step record", b"reason no standard revision is needed",
                    b"report the code result and the outstanding record separately",
                    b"verify against it", b"no functional impact can proceed without a work order",
                    b"prepare the work order before editing code", b"propose a new Round",
                    b"outside the approved scope before writing documents or code",
                    b"already approved together",
                    b"`keystone-coordinator` section `Standards Realignment During Implementation`",
                    b"additional alignment Step a prerequisite", b"verification and Main acceptance",
                    b"before the affected production edit",
                ):
                    self.assertIn(rule, block)
                if existing:
                    self.assertTrue(content.startswith(prefix))
                    self.assertTrue(content.endswith(suffix))
                self.assertEqual(self.apply(), "no_change")

    def test_realignment_section_is_available_in_the_coordinator_package(self):
        coordinator = SCRIPT.parents[2] / "keystone-coordinator/SKILL.md"
        self.assertIn("## Standards Realignment During Implementation",
                      coordinator.read_text(encoding="utf-8").splitlines())

    def test_replace_preserves_prefix_suffix_exactly(self):
        prefix, suffix = b"# User\r\nKeep this\r\n", b"\r\n# Other\nPreserve me\xff"
        old = guidance.render_guidance("old_docs").rstrip(b"\n")
        self.target.write_bytes(prefix + old + suffix)
        self.apply()
        self.assertEqual(self.target.read_bytes(), prefix + guidance.render_guidance(
            "docs/project").rstrip(b"\n") + suffix)

    def test_malformed_marker_cases_never_write(self):
        start, end = guidance.START, guidance.END
        cases = [start, end, end+b"\n"+start, start+b"\n"+start+b"\n"+end,
                 start+b"\n"+end+b"\n"+end, b"inline "+start+b"\n"+end,
                 start+b"same line\n"+end, start+b"\n"+end+b"suffix",
                 start+b"\n"+end+b"\rgarbage",
                 start+b"\n"+end+b"\n<!-- keystone:project-guidance:unknown -->",
                 b"<!-- keystone:project-guidance:unknown -->"]
        for original in cases:
            with self.subTest(original=original):
                self.target.write_bytes(original)
                with self.assertRaises(guidance.GuidanceConflict):
                    self.apply()
                self.assertEqual(self.target.read_bytes(), original)

    def test_review_required_preserves_conflicting_instructions(self):
        original = b"Do not use Keystone or change this file.\n"
        self.target.write_bytes(original)
        plan = guidance.plan_guidance(self.root, "00_docs")
        # Init, not the helper, classifies semantic conflict and withholds this flag.
        with self.assertRaisesRegex(guidance.GuidanceConflict, "semantic_review_required"):
            guidance.apply_guidance(plan, semantic_reviewed=False)
        self.assertEqual(self.target.read_bytes(), original)

    def test_stale_plan_and_file_created_since_plan(self):
        for original in (None, b"original\n"):
            with self.subTest(original=original):
                if original is not None:
                    self.target.write_bytes(original)
                plan = guidance.plan_guidance(self.root, "00_docs")
                self.target.write_bytes(b"another editor\n")
                with self.assertRaisesRegex(guidance.GuidanceConflict, "stale_baseline"):
                    guidance.apply_guidance(plan, semantic_reviewed=True)
                self.assertEqual(self.target.read_bytes(), b"another editor\n")

    def test_redirect_and_directory_rejected(self):
        outside = self.root / "outside"
        outside.write_bytes(b"untouched")
        self.target.symlink_to(outside)
        with self.assertRaisesRegex(guidance.GuidanceConflict, "unsafe_target"):
            self.apply()
        self.assertEqual(outside.read_bytes(), b"untouched")
        self.target.unlink()
        self.target.mkdir()
        with self.assertRaisesRegex(guidance.GuidanceConflict, "unsafe_target"):
            self.apply()

    def test_invalid_root_text_does_not_write(self):
        for root in ("", "docs\nother instruction", "docs`injection", "docs\x00"):
            with self.subTest(root=root), self.assertRaises(guidance.GuidanceConflict):
                guidance.plan_guidance(self.root, root)
        self.assertFalse(self.target.exists())

    def cli(self, *extra):
        process = subprocess.run([sys.executable, "-B", str(SCRIPT), "--project-root",
                                  str(self.root), "--document-root", "custom docs", *extra],
                                 capture_output=True, text=True)
        return process.returncode, json.loads(process.stdout)

    def test_cli_preview_apply_and_stale_digest(self):
        code, preview = self.cli()
        self.assertEqual(code, 0)
        self.assertFalse(self.target.exists())
        code, result = self.cli("--apply", "--semantic-reviewed", "--expected-baseline",
                                preview["summary"]["baseline"])
        self.assertEqual((code, result["summary"]["outcome"]), (0, "updated"))
        first = self.target.read_bytes()
        code, result = self.cli("--apply", "--semantic-reviewed", "--expected-baseline", "absent")
        self.assertEqual((code, result["diagnostics"][0]["code"]), (1, "stale_baseline"))
        self.assertEqual(self.target.read_bytes(), first)

    def test_preview_identifies_managed_change_without_writing(self):
        current = guidance.render_guidance("custom docs")
        prefix, suffix = b"# Team rules\n", b"\n# Other rules\n"
        old = guidance.START + b"\nRetired guidance\n" + guidance.END
        for before, change in ((None, "add"), (prefix, "add"),
                               (prefix + old + suffix, "replace"),
                               (prefix + current.rstrip(b"\n") + suffix, "no_change")):
            with self.subTest(change=change, absent=before is None):
                if before is not None:
                    self.target.write_bytes(before)
                code, preview = self.cli()
                self.assertEqual(code, 0)
                self.assertEqual(preview["summary"]["change"], change)
                self.assertEqual(guidance.read_target(self.target), before)
                if change == "replace":
                    self.cli("--apply", "--semantic-reviewed", "--expected-baseline",
                             preview["summary"]["baseline"])
                    self.assertEqual(self.target.read_bytes(), prefix + current.rstrip(b"\n") + suffix)


if __name__ == "__main__":
    unittest.main()
