# keystone: id=key.test.mission.records kind=output_artifact artifact_kind=test locator.test_name=test_explicit_decisions_and_reentry verifies=key.standard.skill.mission key.code.mission.records
"""Behavior of a standalone installed mission helper on isolated documents."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "mission.py"


class MissionTest(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.docs = Path(temporary.name) / "custom docs"
        self.docs.mkdir()
        self.root = self.docs / "missions"

    def call(self, *args, body="", error=None):
        result = subprocess.run(
            [sys.executable, "-IB", str(SCRIPT), "--docs", str(self.docs), *args],
            input=body, cwd=self.docs, capture_output=True, text=True, check=False,
        )
        self.assertEqual(result.returncode, int(error is not None), result.stdout + result.stderr)
        data = json.loads(result.stdout)
        self.assertEqual(data["schema_version"], 1)
        if error:
            self.assertEqual(error, data["diagnostics"][0]["code"])
        return data["result"]

    def create(self, slug="welcome", title="첫 주문"):
        return self.call("create", "--slug", slug, "--title", title,
                         body="### 목표\n신규 회원 g1의 첫 주문, 과거 회수는 제외한다.")

    def apply(self, item, action, *args, **kwargs):
        return self.call(action, item["id"], "--expected", item["digest"], *args, **kwargs)

    def test_empty_and_recovery_without_round(self):
        self.assertEqual(self.call("list")["missions"], [])
        self.assertFalse(self.root.exists())
        item = self.create()
        self.assertEqual((item["id"], item["state"], item["refs"]), ("M001", "draft", []))
        self.assertFalse((self.docs / "works").exists())
        self.assertFalse((self.docs / "state").exists())
        second = self.create("checkout", "결제")
        self.assertEqual(second["id"], "M002")
        self.assertEqual(self.call("list", "--query", "주문")["missions"], [item])
        index = self.root / "00_key-index.md"
        index.unlink()
        self.assertFalse(self.call("show", "m001")["index_current"])
        self.assertFalse(index.exists())
        self.call("reindex")
        self.assertTrue(self.call("show", "M001")["index_current"])
        self.assertIn("m002-checkout/key-mission.md", index.read_text())

    def test_handoff_reads_only_the_requested_mission(self):
        item = self.create()
        other = self.create("other", "주문 취소")
        (self.docs / other["path"]).write_text("damaged")
        opened = self.call("show", "m001")
        self.assertEqual(opened["digest"], item["digest"])
        self.assertTrue(opened["index_current"])
        self.call("list", error="malformed_record")
        self.call("reindex", error="malformed_record")
        duplicate = self.root / "m001-duplicate"
        duplicate.mkdir()
        (duplicate / "key-mission.md").write_bytes((self.docs / item["path"]).read_bytes())
        self.call("show", "M001", error="duplicate_id")

    def test_explicit_decisions_and_reentry(self):
        item = self.create()
        self.apply(item, "review", body="premature", error="invalid_transition")
        self.apply(item, "accept", "--decision", "OK", error="invalid_transition")
        self.apply(item, "confirm", "--decision", "  ", error="invalid_text")
        item = self.apply(item, "confirm", "--decision", "사용자 목표 확인")
        item = self.apply(item, "note", body="g0만 확인. g1은 미확인.")
        self.assertEqual(item["state"], "confirmed")
        self.assertIn("미확인", self.call("show", "M001")["entries"][0]["text"])
        item = self.apply(item, "review", body="g1 증거 제출")
        self.assertEqual(item["state"], "review")
        self.apply(item, "links", "--clear", error="invalid_transition")
        item = self.apply(item, "return", body="검수자 요청. 미소진 증거 보완")
        self.assertEqual(item["state"], "confirmed")
        item = self.apply(item, "review", body="g1 계산 원장과 미소진 조회")
        item = self.apply(item, "accept", "--decision", "개발자 수락")
        self.assertEqual(item["state"], "accepted")
        self.apply(item, "note", body="x", error="invalid_transition")
        changed = self.apply(item, "revise", "--reason", "표본 변경", body="g2만 인정")
        self.assertEqual((changed["state"], changed["revision"]), ("draft", 2))
        current = self.call("show", "M001")["entries"]
        self.assertEqual(len(current), 1)
        self.assertIn("표본 변경", current[0]["text"])
        history = self.call("show", "M001", "--history")["entries"]
        self.assertEqual(history[1]["action"], "accept")
        self.assertIn("g1", history[-1]["text"])

    def test_references_never_create_or_modify_work(self):
        works = self.docs / "works"
        works.mkdir()
        order = works / "00_key-index.md"
        order.write_bytes(b"unchanged\n")
        item = self.create()
        linked = self.apply(item, "links", "--ref", "R001-A/W01", "--ref", "R002/S03")
        self.assertEqual(linked["refs"], ["R001-A/W01", "R002/S03"])
        replaced = self.apply(linked, "links", "--ref", "R001-AA/S01-B")
        self.assertEqual(replaced["refs"], ["R001-AA/S01-B"])
        self.apply(replaced, "links", "--ref", "R002-A-A", error="invalid_ref")
        self.apply(replaced, "links", "--ref", "R002", "--ref", "R002", error="duplicate_ref")
        detached = self.apply(replaced, "links", "--clear")
        self.assertEqual(detached["refs"], [])
        linked = self.apply(detached, "links", "--ref", "R003")
        revised = self.apply(linked, "revise", "--reason", "scope", body="new outcome")
        self.assertEqual(revised["refs"], [])
        self.assertEqual(list(works.iterdir()), [order])
        self.assertEqual(order.read_bytes(), b"unchanged\n")

    def test_links_preserve_legacy_and_managed_source_ids(self):
        item = self.create()
        refs = ["R010-a", "R010-b/S01", "R001/w02", "R001-AA/S03-B"]
        self.apply(item, "links", *(part for ref in refs for part in ("--ref", ref)))
        opened = self.call("show", "M001")
        self.assertEqual(opened["refs"], refs)
        self.apply(opened, "links", "--ref", "R001-ab", error="invalid_ref")
        self.apply(opened, "links", "--ref", "R001/W02-S03", error="invalid_ref")

    def test_stale_writers_and_injected_entries(self):
        item = self.create()
        fresh = self.apply(item, "note", body="첫 기록")
        self.apply(item, "note", body="stale", error="stale_source")
        self.apply(fresh, "note", body="x\n## 2026-01-01 · accept\n\ny",
                   error="reserved_heading")
        self.call("create", "--slug", "../bad", "--title", "bad", body="bad",
                  error="invalid_slug")
        self.call("create", "--slug", "b", "--title", "bad\nnext", body="bad",
                  error="invalid_text")
        (self.root / ".mission-write").mkdir()
        self.apply(fresh, "note", body="busy", error="writer_busy")
        self.assertEqual(fresh["digest"], self.call("show", "M001")["digest"])

    def test_foreign_index_and_damaged_sources(self):
        item = self.create()
        index = self.root / "00_key-index.md"
        index.write_text("unmanaged notes")
        self.call("reindex", error="foreign_index")
        self.assertEqual(index.read_text(), "unmanaged notes")
        source = self.docs / item["path"]
        source.write_text("unknown")
        self.call("show", "M001", error="malformed_record")
        self.assertEqual(source.read_text(), "unknown")

    def test_symlinks_do_not_escape_root(self):
        unrelated = self.docs.parent / "other"
        unrelated.mkdir()
        self.root.symlink_to(unrelated, target_is_directory=True)
        self.call("create", "--slug", "a", "--title", "new", body="test",
                  error="unsafe_path")
        self.assertEqual(list(unrelated.iterdir()), [])


if __name__ == "__main__":
    unittest.main()
