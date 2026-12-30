# keystone: id=key.artifact.r034.discussion-tests kind=output_artifact artifact_kind=test verifies=key.artifact.r034.discussion
"""Exercise the installed-style CLI across independent moderator processes."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "discussion.py"
ROSTER = ["R023-J", "R023-K", "R023-S"]


class DiscussionTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.docs = Path(temporary.name)
        self.state = self.docs / "state" / "discussions.json"
        self.rev = 0

    def call(self, *args, event=None, error=None):
        old = self.state.read_bytes() if self.state.is_file() else None
        result = subprocess.run(
            [sys.executable, "-IB", str(SCRIPT), "--docs", str(self.docs), *args],
            input=json.dumps(event), text=True, capture_output=True,
        )
        self.assertEqual(1 if error else 0, result.returncode, result.stderr or result.stdout)
        payload = json.loads(result.stdout)
        if error:
            self.assertEqual(error, payload["diagnostics"][0]["code"])
        if error or args[0] != "apply":
            self.assertEqual(old, self.state.read_bytes() if self.state.is_file() else None)
        return payload["result"]

    def apply(self, action, error=None, **fields):
        result = self.call("apply", "D001", "--revision", str(self.rev),
                           event=dict(fields, action=action), error=error)
        if not error:
            self.rev += 1
            self.assertEqual(self.rev, result["revision"])
        return result

    def create(self, mode="guided", limit=6):
        self.apply("create", title="상품 수요", participants=ROSTER, mandate="자료 비교",
                   mode=mode, limit=limit)

    def open_turn(self, roles, **kwargs):
        return self.apply("start", kind="opening", participants=roles, prompt="기준선", **kwargs)

    def reply(self, who, turn="T01", result="submitted", error=None):
        return self.apply("reply", turn=turn, participant=who, result=result,
                          evidence="turns/{}.md#{}".format(turn, who), error=error)

    def test_empty_list_is_read_only_and_work_state_is_untouched(self):
        self.assertEqual([], self.call("list")["discussions"])
        self.assertFalse(self.state.parent.exists())
        self.state.parent.mkdir()
        work = self.state.with_name("current.json")
        work.write_bytes(b"unrelated work data")
        self.create()
        self.assertEqual(b"unrelated work data", work.read_bytes())

    def test_three_participants_per_discussion_across_turns(self):
        self.apply("create", title="갱신", participants=ROSTER + ["R023-Q"],
                   mandate="검토", mode="guided", limit=6, error="participant_limit")
        self.assertFalse(self.state.exists())
        self.create()
        self.open_turn(ROSTER + ["R023-Q"], error="participant_limit")
        self.open_turn(ROSTER)
        self.reply("R023-Q", error="unknown_participant")
        self.reply(ROSTER[1])
        self.reply(ROSTER[1], error="duplicate_reply")
        self.reply(ROSTER[0], result="failed")
        self.apply("finish", turn="T01", summary="partial", error="missing_reply")
        self.reply(ROSTER[2], result="unavailable")
        self.apply("finish", turn="T01", summary="J failed, S missing")
        self.open_turn(["R023-J", "R023-Q"], error="unknown_participant")
        self.assertEqual(ROSTER[1:], self.open_turn(ROSTER[1:])["dispatchable"])

    def test_legacy_candidates_stay_in_history_without_making_new_slots(self):
        self.create(mode="each_turn")
        self.open_turn(ROSTER)
        for who in ROSTER:
            self.reply(who)
        self.apply("finish", turn="T01", summary="Q와 R을 부를까요?")
        data = json.loads(self.state.read_text())
        data["discussions"]["D001"][0]["participants"] += ["R023-Q", "R023-R"]
        self.state.write_text(json.dumps(data))
        self.apply("answer", decision="decline", instruction="세 명까지만")
        state = self.call("show", "D001")
        self.assertEqual("paused", state["execution"])
        self.assertEqual(5, len(state["history"][0]["participants"]))
        self.assertEqual(ROSTER, state["participants"])
        self.apply("resume", instruction="세 명만 계속")
        self.open_turn(["R023-Q"], error="unknown_participant")
        self.assertEqual(ROSTER, self.open_turn(ROSTER)["dispatchable"])

    def test_legacy_oversized_turn_is_readable_but_never_dispatched(self):
        self.create()
        self.open_turn(ROSTER)
        data = json.loads(self.state.read_text())
        for event in data["discussions"]["D001"]:
            event["participants"].append("R023-Q")
        self.state.write_text(json.dumps(data))
        self.assertEqual([], self.call("show", "D001")["dispatchable"])
        self.reply("R023-Q", error="participant_limit")
        self.apply("cancel", instruction="중단")

    def test_pause_preserves_partial_turn_and_only_missing_work_resumes(self):
        self.create()
        self.open_turn(ROSTER[:2])
        self.reply(ROSTER[0])
        self.apply("pause", instruction="잠시 중단")
        state = self.call("show", "D001")
        self.assertEqual([], state["dispatchable"])
        self.reply(ROSTER[1], error="paused")
        state = self.apply("resume", instruction="그대로 계속")
        self.assertEqual([ROSTER[1]], state["dispatchable"])

    def test_optional_decline_preserves_receipts_and_budget(self):
        self.people(("A", "B", "C"))
        self.open_turn(["A", "B", "C"])
        for who in "ABC":
            self.record(1, who=who)
            self.record(2, "progress" if who == "C" else "ready", who=who)
        self.submit("A")
        self.apply("ask", reason="access", question="추가 자료?")
        self.apply("answer", decision="decline", instruction="기존 자료만")
        restored = self.call("show", "D001")
        self.assertEqual(["C"], restored["dispatchable"])
        self.assertEqual("ready", restored["speakers"]["B"]["status"])
        self.assertEqual("received", restored["speakers"]["A"]["status"])
        self.assertEqual(1, restored["count"])
        self.submit("B")
        self.submit("B", error="duplicate_reply")
        self.record(3, "ready")
        self.submit("C")
        self.digest = self.synthesize("T01")["report_sha256"]
        self.open_turn(["B"])
        self.record(3, who="B", turn="T02")
        self.record(4, "ready", who="B", turn="T02")
        self.submit("B", "T02", "confirmed", reply_to=["T01/A"])

    def test_decline_with_pause_is_one_event_and_does_not_grant_protocol(self):
        self.create(limit=1)
        self.open_turn(ROSTER[:1])
        self.apply("ask", reason="budget", protocol="E2", question="추가 실험?")
        self.apply("answer", decision="continue", instruction="잘못된 조합",
                   on_decline="pause", error="invalid_decline")
        self.apply("answer", decision="decline", instruction="실험은 빼고 잠시 중지",
                   on_decline="pause")
        s = self.call("show", "D001")
        self.assertEqual((4, "paused", None, [], []),
                         (s["revision"], s["execution"], s["question"],
                          s["dispatchable"], s["protocols"]))
        self.reply(ROSTER[0], error="paused")
        self.apply("resume", instruction="계속")
        self.reply(ROSTER[0])
        self.apply("finish", turn="T01", summary="완료")
        self.apply("conclude", summary="결론")

    def test_paused_decline_keeps_receipts_ready_returns_and_open_turn(self):
        self.people(("A", "B", "C"))
        self.open_turn(["A", "B", "C"])
        for who in "AB":
            self.record(1, who=who)
            self.record(2, "ready", who=who)
        self.submit("A")
        self.apply("ask", reason="budget", protocol="E2", question="추가 실험?")
        self.apply("pause", instruction="잠시 정지")
        self.apply("answer", decision="decline", instruction="실험은 빼고 정지는 유지")

        state = self.call("show", "D001")
        self.assertEqual(("paused", None, [], []),
                         (state["execution"], state["question"],
                          state["protocols"], state["dispatchable"]))
        self.assertEqual(["pause", "answer"], [e["action"] for e in state["history"][-2:]])
        self.assertEqual("decline", state["history"][-1]["decision"])
        self.assertEqual("keep", state["history"][-1]["on_decline"])
        brief = self.call("show", "D001", "--brief")
        self.assertEqual("user_resume", brief["next_action"])
        self.assertEqual(["B"], brief["ready"])
        self.assertFalse(self.call("handoff", "D001", "C")["can_work"])
        self.record(1, who="C", error="paused")
        self.reply("B", result="unavailable", error="paused")
        self.apply("answer", decision="continue", instruction="중복", error="no_question")

        resumed = self.apply("resume", instruction="기존 조건에서 재개")
        self.assertEqual(("T01", {"A": "submitted"}, ["C"]),
                         (resumed["turn"]["ref"], resumed["turn"]["replies"],
                          resumed["dispatchable"]))
        self.submit("B")
        self.submit("B", error="duplicate_reply")

    def test_paused_decline_of_optional_work_preserves_the_turn_without_a_protocol(self):
        self.create(limit=1)
        self.open_turn(ROSTER[:1])
        self.apply("ask", reason="budget", question="추가 비교에 더 시간을 쓸까요?")
        self.apply("pause", instruction="정지")
        self.apply("answer", decision="decline", instruction="추가 비교는 생략")
        state = self.call("show", "D001")
        self.assertEqual("paused", state["execution"])
        self.assertEqual(ROSTER[:1], self.apply("resume", instruction="재개")["dispatchable"])
        self.assertEqual("keep", state["history"][-1].get("on_decline"))

    def test_paused_approval_does_not_start_or_resume_an_experiment(self):
        self.create()
        self.apply("ask", reason="budget", protocol="E2", question="추가 실험?")
        self.apply("pause", instruction="정지")
        self.apply("answer", decision="continue", instruction="E2만 허용, 계속 정지")
        state = self.call("show", "D001")
        self.assertEqual(("paused", None, ["E2"], 0),
                         (state["execution"], state["question"], state["protocols"], state["count"]))
        trial = dict(kind="simulation", participants=ROSTER[:1], prompt="합성 실험")
        self.apply("start", **trial, protocol="E2", error="paused")
        self.open_turn(ROSTER, error="paused")
        self.apply("resume", instruction="재개")
        self.apply("start", **trial, protocol="E3", error="protocol_not_authorized")
        self.assertEqual("T01", self.apply("start", **trial, protocol="E2")["turn"]["ref"])

    def test_paused_answer_can_reject_experiment_and_change_premise(self):
        self.create()
        self.open_turn(ROSTER[:2])
        self.reply(ROSTER[0])
        self.apply("ask", reason="budget", protocol="E2", question="추가 실험?")
        self.apply("pause", instruction="정지")
        correction = "실험은 빼고 비교 대상을 기존 사용자로 바꾸세요"
        self.apply("answer", decision="redirect", instruction=correction)
        state = self.call("show", "D001")
        self.assertEqual(("paused", None, None, []),
                         (state["execution"], state["question"], state["turn"], state["protocols"]))
        self.assertEqual(correction, state["instruction"])
        self.assertEqual(ROSTER[0], state["history"][2]["participant"])
        self.open_turn(ROSTER, error="paused")
        self.apply("resume", instruction="재개")
        self.assertEqual("T02", self.open_turn(ROSTER[1:2])["turn"]["ref"])
        self.reply(ROSTER[1], turn="T01", error="wrong_turn")

    def test_paused_redirect_does_not_answer_a_separate_question(self):
        self.create()
        self.open_turn(ROSTER)
        self.apply("ask", reason="access", question="추가 자료 열람?")
        self.apply("pause", instruction="정지")
        self.apply("redirect", instruction="대상만 정정, 자료 열람은 결정 보류")
        state = self.call("show", "D001")
        self.assertEqual("paused", state["execution"])
        self.assertIsNone(state["turn"])
        self.assertEqual("추가 자료 열람?", state["question"]["question"])
        self.assertEqual("waiting_user", self.apply("resume", instruction="재개")["execution"])
        self.open_turn(ROSTER, error="user_input_required")

    def test_paused_stop_answer_is_terminal(self):
        self.create()
        self.apply("ask", reason="scope", question="검토 계속?")
        self.apply("pause", instruction="정지")
        self.apply("answer", decision="stop", instruction="논의 취소")
        self.assertEqual("closed", self.call("show", "D001", "--brief")["next_action"])
        self.assertEqual("cancelled", self.call("show", "D001")["execution"])
        self.apply("resume", instruction="재개", error="discussion_closed")

    def test_legacy_access_decline_still_abandons_the_turn(self):
        self.create()
        self.open_turn(ROSTER[:1])
        self.apply("ask", reason="access", question="더 읽을까요?")
        data = json.loads(self.state.read_text())
        data["discussions"]["D001"].extend([
            dict(action="answer", decision="decline", instruction="생략"),
            dict(action="start", kind="opening", participants=ROSTER, prompt="기존 T02"),
        ])
        self.state.write_text(json.dumps(data))
        self.assertEqual("T02", self.call("show", "D001")["turn"]["ref"])

    def test_user_question_survives_pause_resume_and_stale_session(self):
        self.create()
        self.open_turn(ROSTER[:2])
        question = "평균 오차보다 편향을 우선할까요?"
        self.apply("ask", reason="tradeoff", question=question)
        self.apply("pause", instruction="보류")
        self.apply("resume", instruction="논의 재개")
        state = self.call("show", "D001")
        self.assertEqual(question, state["question"]["question"])
        self.assertEqual([], state["dispatchable"])
        self.reply(ROSTER[1], error="user_input_required")
        self.apply("conclude", summary="결정", error="user_input_required")
        self.apply("answer", decision="continue", instruction=" ", error="invalid_text")
        self.call("apply", "D001", "--revision", "2", error="stale_revision",
                  event=dict(action="answer", decision="continue", instruction="진행"))
        self.apply("answer", decision="redirect", instruction="편향 우선")
        self.open_turn(ROSTER[:2])
        self.reply(ROSTER[1], error="wrong_turn")
        self.reply(ROSTER[1], turn="T02")

    def test_checkpoint_and_explicit_budget_extension(self):
        self.create(mode="each_turn", limit=1)
        self.open_turn(ROSTER[:1])
        self.reply(ROSTER[0])
        state = self.apply("finish", turn="T01", summary="반론을 들어볼까요?")
        self.assertEqual("waiting_user", state["execution"])
        self.open_turn(ROSTER, error="user_input_required")
        self.apply("answer", decision="continue", instruction="추가 논의 희망")
        self.open_turn(ROSTER, error="turn_limit")
        self.apply("ask", reason="budget", question="한 차례 추가할까요?")
        self.apply("answer", decision="continue", instruction="한 차례만", limit=2)
        self.open_turn(ROSTER)

    def test_protocol_requires_specific_authorization_and_refusal_drops_proposal(self):
        self.create()
        simulation = dict(kind="simulation", participants=ROSTER[:2], prompt="실험")
        self.apply("start", **simulation, error="missing_protocol")
        self.apply("start", **simulation, protocol="E1", error="protocol_not_authorized")
        self.apply("ask", reason="access", question="실데이터?", protocol="E1")
        self.apply("answer", decision="decline", instruction="실데이터 금지")
        self.apply("start", **simulation, protocol="E1", error="protocol_not_authorized")
        self.apply("ask", reason="authority", question="합성?", protocol="E2")
        self.apply("answer", decision="continue", instruction="합성만")
        self.apply("start", **simulation, protocol="E2")
        self.apply("redirect", instruction="기간 변경")
        self.apply("start", **simulation, protocol="E3", error="protocol_not_authorized")

    def test_terminal_states_and_isolation(self):
        self.create()
        self.open_turn(ROSTER[:1])
        self.reply(ROSTER[0])
        self.apply("finish", turn="T01", summary="근거 부족")
        result = self.apply("conclude", summary="보류")
        self.assertEqual("concluded", result["execution"])
        self.open_turn(ROSTER, error="discussion_closed")
        self.call("apply", "D002", "--revision", "0", event=dict(
            action="create", title="다른 논의", participants=["R"], mandate="test",
            mode="guided", limit=2))
        self.assertEqual(2, len(self.call("list")["discussions"]))

    def test_cancel_during_hold_prevents_new_calls(self):
        self.create()
        self.open_turn(ROSTER)
        self.apply("pause", instruction="중단")
        result = self.apply("cancel", instruction="취소")
        self.assertEqual("cancelled", result["execution"])
        self.assertFalse(result["dispatchable"])
        self.apply("resume", instruction="계속", error="discussion_closed")

    def test_invalid_state_and_busy_writer_fail_closed(self):
        self.create()
        self.open_turn(["J", "J"], error="duplicate_participant")
        self.open_turn(["unknown"], error="unknown_participant")
        self.apply("answer", decision="continue", instruction="yes", error="no_question")
        lock = self.state.with_name(".discussions.lock")
        lock.mkdir()
        self.open_turn(ROSTER, error="busy")
        lock.rmdir()
        self.state.write_text('{"schema_version":2}')
        self.open_turn(ROSTER, error="invalid_state")

    def test_redirected_storage_is_rejected(self):
        target = self.docs / "outside"
        target.mkdir()
        self.state.parent.symlink_to(target, target_is_directory=True)
        self.call("list", error="redirected_state")

    def test_change_cadence_does_not_clear_checkpoint_or_fake_an_agent(self):
        self.create()
        self.open_turn(ROSTER[:1])
        self.apply("set_mode", mode="each_turn", instruction="매 차례 확인")
        self.reply(ROSTER[0], result="source_review")
        self.apply("finish", turn="T01", summary="다음 비교를 진행할까요?")
        state = self.apply("set_mode", mode="guided", instruction="이후 기본값")
        self.assertEqual("waiting_user", state["execution"])
        self.apply("answer", decision="decline", instruction="다음 비교는 하지 마세요")
        self.open_turn(ROSTER, error="paused")
        history = self.call("show", "D001")["history"]
        self.assertEqual("source_review", history[3]["result"])

    def test_parallel_trial_uses_one_version_and_recovers_before_tradeoff(self):
        self.apply("create", title="회복과 성장", participants=ROSTER, mode="guided",
                   mandate="합성 비교", limit=2, protocols=["E001-v1"])
        self.apply("start", kind="simulation", protocol="E001-v1",
                   participants=ROSTER[:2], prompt="36~63일 각 기준선과 대조")
        self.reply(ROSTER[1])
        self.reply(ROSTER[0])
        self.apply("finish", turn="T01", summary="일시 상승과 지속 성장의 결과가 다름")
        self.apply("ask", reason="tradeoff", question="어느 위험을 먼저 줄일까요?")
        self.open_turn(ROSTER, error="user_input_required")
        self.assertEqual("waiting_user", self.call("show", "D001")["execution"])

    def make_report(self):
        self.relative = "discussions/d001-demand/key-discussion.md"
        self.report = self.docs / self.relative
        self.report.parent.mkdir(parents=True)
        self.report.write_text(
            "---\ndoc_type: discussion\nkey:\n  id: key.discussion.d001\n"
            "  kind: source_document\n---\n# D001 수요 갱신\n", encoding="utf-8")
        self.digest = hashlib.sha256(self.report.read_bytes()).hexdigest()

    def register_report(self, **options):
        return self.apply("create", title="수요 갱신", participants=ROSTER, mode="each_turn",
                          mandate="기존 근거", limit=4, report=self.relative, **options)

    def create_panels(self, panels, error=None):
        return self.apply("create", title="수요 갱신", panels=panels, mode="guided",
                          mandate="근거 검토", limit=4, report=self.relative,
                          continuity=True, error=error)

    def test_creation_and_inspection_leave_first_turn_unstarted(self):
        self.make_report()
        self.create_panels([{"id": "A", "label": "기획자", "persona": "현장 적용을 검토한다."}])

        def snapshot():
            return {p: p.read_bytes() if p.is_file() else None for p in self.docs.rglob("*")}

        registered = snapshot()
        listed = self.call("list")["discussions"]
        self.assertEqual(["D001"], [item["ref"] for item in listed])
        brief = self.call("show", "D001", "--brief")
        self.assertEqual(("ready", 0, None, []),
                         (brief["execution"], brief["count"], brief["turn"], brief["dispatchable"]))
        self.assertFalse(self.call("handoff", "D001", "A")["can_work"])
        history = self.call("show", "D001")["history"]
        self.assertEqual(["create"], [event["action"] for event in history])
        self.assertEqual(registered, snapshot())

        started = self.open_turn(["A"])
        self.assertEqual(("T01", ["A"]), (started["turn"]["ref"], started["dispatchable"]))
        self.assertTrue(self.call("handoff", "D001", "A")["can_work"])

    def test_panel_setup_preserves_person_before_sources_and_adds_knowledge(self):
        self.make_report()
        sources = {"R023-K": "works/r023-model/r023-K/00_key-index.md",
                   "D002": "discussions/d002-first/key-discussion.md",
                   "기준서(데이터)": "standards/data.md"}
        for label, relative in sources.items():
            path = self.docs / relative
            path.parent.mkdir(parents=True)
            header = "---\nkey:\n  id: key.discussion.d002\n---\n" if label == "D002" else ""
            path.write_text(header + f"# {label}\n", encoding="utf-8")
        initial = self.create_panels([
            {"id": "A", "label": "교수", "persona": "작은 오차도 검증한다.", "sources": sources},
            {"id": "B", "label": "기획자", "persona": "현장 적용을 중시한다."},
        ])
        self.assertEqual(["A", "B"], initial["participants"])
        self.assertEqual("ready", initial["execution"])
        self.assertNotIn("panels", self.call("show", "D001")["history"][0])
        handoff = self.call("handoff", "D001", "A")
        self.assertFalse(handoff["can_work"])
        profile = self.docs / handoff["folder"] / "key-participant.md"
        text = profile.read_text()
        self.assertIn("# A · 패널 · 교수", text)
        self.assertLess(text.index("작은 오차"), text.index("## 지식"))
        for label, relative in sources.items():
            self.assertIn(f"[{label}](../../../../{relative})", text)
            self.assertIn(hashlib.sha256((self.docs / relative).read_bytes()).hexdigest(), text)
        (self.docs / "standards/00_key-index.md").write_text("# 기준서\n")
        self.call("profile", "D001", "A", event={
            "previous_sha256": handoff["profile_sha256"],
            "sources": {"기준서(전체)": "standards/00_key-index.md"}})
        self.assertTrue(profile.read_text().startswith(text))
        self.assertIn("기준서(전체)", profile.read_text())
        self.assertEqual(["B"], self.open_turn(["B"])["dispatchable"])

    def test_challenge_invites_only_c_without_replacing_a(self):
        self.make_report()
        self.create_panels([
            {"id": "A", "label": "기획자", "persona": "새 사용자의 경험을 살핀다."},
            {"id": "C", "label": "분석가", "persona": "표본 구성과 한계를 확인한다."},
        ])
        self.open_turn(["A", "C"])
        for who in ("A", "C"):
            self.record(1, who=who)
            self.record(2, "ready", who=who)
            self.submit(who)
        self.digest = self.synthesize("T01")["report_sha256"]
        previous = self.call("handoff", "D001", "A")

        for outsider in ("B", "D"):
            self.open_turn([outsider], error="unknown_participant")
        state = self.apply("start", kind="challenge", participants=["C"],
                           prompt="A의 주장이 전체 표본에서도 성립하나요?")
        self.assertEqual(["A", "C"], state["participants"])
        self.assertEqual(["C"], state["dispatchable"])
        self.record(3, who="A", turn="T02", error="unknown_participant")
        self.record(3, who="C", turn="T02")
        self.record(4, "ready", who="C", turn="T02")
        self.submit("C", "T02", "confirmed", reply_to=["T01/A"])
        self.synthesize("T02")

        current = self.call("handoff", "D001", "A")
        for field in ("profile_sha256", "last_receipt", "step"):
            self.assertEqual(previous[field], current[field])
        self.assertEqual("T01", current["last_receipt"]["turn"])
        self.assertEqual("T02", self.call("handoff", "D001", "C")["last_receipt"]["turn"])

    def test_invalid_panel_setup_publishes_no_partial_profiles(self):
        self.make_report()
        wrong = "works/r023-model/r023-K/00_key-index.md"
        (self.docs / wrong).parent.mkdir(parents=True)
        (self.docs / wrong).write_text("# R023-K\n")
        (self.docs / "standards").symlink_to(self.docs / "works", target_is_directory=True)
        first = dict(id="A", label="교수", persona="검산한다.")
        second = dict(id="B", label="개발자", persona="구현을 살핀다.")
        for panels, error in [
            ([], "invalid_participants"),
            ([dict(first, id=who) for who in "ABCD"], "participant_limit"),
            ([first, dict(second, id="a")], "duplicate_participant"),
            ([first, dict(second, label="현장 개발자")], "invalid_panel_label"),
            ([first, dict(second, persona=" ")], "invalid_text"),
            ([first, dict(second, sources={"R023-K": "../outside.md"})], "invalid_source"),
            ([first, dict(second, sources={"R023-J": wrong})], "invalid_source"),
            ([first, dict(second, sources={
                "기준서(데이터)": wrong.replace("works/", "standards/")})], "invalid_source"),
            ([first, dict(second, sources={"D001": self.relative})], "invalid_source"),
            ([first, dict(second, sources={"D003": self.relative})], "invalid_source"),
            ([first, dict(second, sources={"기준서(전체)": "standards/data.md"})], "invalid_source"),
        ]:
            with self.subTest(panels=panels):
                self.create_panels(panels, error)
                self.assertFalse((self.report.parent / "participants").exists())
        self.create_panels([first])
        self.assertEqual(["A"], self.open_turn(["A"])["dispatchable"])

    def test_old_profile_progress_and_checkpoint_survive_panel_terminology(self):
        self.people()
        folder = self.people_dir / "c"
        profile = folder / "key-participant.md"
        progress = folder / "key-progress.md"
        for path in (profile, progress):
            path.write_text(path.read_text().replace("패널", "화자"))
        self.open_turn(["C"])
        self.record(1)
        reference = folder / "references/t01-0001.md"
        old = reference.read_bytes()
        legacy = old.replace("패널".encode(), "화자".encode())
        reference.write_bytes(legacy)
        progress.write_text(progress.read_text().replace(
            hashlib.sha256(old).hexdigest(), hashlib.sha256(legacy).hexdigest()))
        self.assertEqual(1, self.call("handoff", "D001", "C")["step"])
        self.record(2, "ready")
        self.assertEqual(legacy, reference.read_bytes())
        self.assertIn("[패널]", (folder / "references/t01-0002.md").read_text())
        self.submit("C")

    def submit(self, who, turn="T01", review="initial", **options):
        log = self.report.parent / f"turns/{turn.lower()}.md"
        log.parent.mkdir(exist_ok=True)
        if not log.exists() or f"## {who}\n" not in log.read_text():
            with log.open("a", encoding="utf-8") as out:
                out.write(f"\n## {who}\n\n{turn}/{who} 의견\n")
        return self.apply("reply", turn=turn, participant=who, result="submitted",
                          evidence=f"turns/{turn.lower()}.md#{who}", review=review,
                          report_sha256=self.digest, **options)

    def synthesize(self, turn):
        rel = f"turns/{turn.lower()}.md"
        log = self.report.parent / rel
        log.parent.mkdir(exist_ok=True)
        with log.open("a", encoding="utf-8") as out:
            out.write("\n[논의서](../key-discussion.md)\n")
        with self.report.open("a", encoding="utf-8") as out:
            out.write(f"\n[{turn}]({rel}) · 반론 검토 보류\n")
        return self.apply("finish", turn=turn, summary="다음 검토를 진행할까요?")

    def test_new_receipt_requires_real_speaker_section_and_initial_review(self):
        self.people(("B",))
        self.open_turn(["B"])
        self.record(1, who="B")
        self.record(2, "ready", who="B")
        log = self.report.parent / "turns/t01.md"
        log.parent.mkdir()

        def send(link, error):
            self.apply("reply", turn="T01", participant="B", result="submitted",
                       evidence=link, report_sha256=self.digest, review="initial", error=error)

        send("turns/t01.md#b", "missing_turn_record")
        log.symlink_to(self.report)
        send("turns/t01.md#b", "missing_turn_record")
        log.unlink()
        for link in ("turns/t02.md#b", "turns/t01.md#a", "../turns/t01.md#b"):
            send(link, "invalid_evidence")
        for section in ("", "# B\n답", "## B\n", "## B\n하나\n## B\n둘", "~~~\n## B\n답\n~~~"):
            log.write_text("## A\n의견\n" + section)
            send("turns/t01.md#b", "invalid_evidence")
        log.write_text("## B\n내 의견\n")
        self.submit("B", review="confirmed", error="initial_review_required")
        self.assertEqual("ready", self.call("handoff", "D001", "B")["status"])
        send("./turns/t01.md#b", None)
        self.submit("B", error="duplicate_reply")
        log.write_text("## A\n다른 의견\n")
        self.report.write_text(self.report.read_text() + "\n[검토](turns/t01.md)\n")
        self.apply("finish", turn="T01", summary="누락", error="invalid_evidence")

    def test_old_receipt_replays_without_inventing_evidence_or_review(self):
        self.make_report()
        self.register_report()
        self.open_turn(ROSTER)
        data = json.loads(self.state.read_text())
        data["discussions"]["D001"].append(dict(
            action="reply", turn="T01", participant=ROSTER[0], result="submitted",
            evidence="old.md", review="confirmed", report_sha256=self.digest))
        self.state.write_text(json.dumps(data))
        result = self.call("show", "D001")
        self.assertEqual(ROSTER[1:], result["missing"])
        self.assertEqual("confirmed", result["history"][-1]["review"])

    def test_source_change_holds_only_affected_work_until_exact_review(self):
        self.make_report()
        relative = "works/r023-model/00_key-index.md"
        source = self.docs / relative
        source.parent.mkdir(parents=True)
        source.write_text("월 1%\n")
        self.create_panels([
            dict(id="B", label="검증", persona="검산", sources={"R023": relative}),
            dict(id="C", label="실무", persona="운영")])
        self.open_turn(["B", "C"])
        self.record(1, who="B")
        source.write_text("월 10%\n")
        state = self.call("show", "D001")
        self.assertEqual(["C"], state["dispatchable"])
        brief = self.call("show", "D001", "--brief")
        self.assertEqual("moderator_check_panel", brief["next_action"])
        self.assertEqual(["R023"], brief["issues"]["B"]["source_changed"])
        self.assertFalse(self.call("handoff", "D001", "B")["can_work"])
        self.record(2, "ready", who="B", error="source_changed")
        self.assertEqual(1, self.call("handoff", "D001", "B")["step"])
        source.write_text("월 1%\n")
        self.record(2, "ready", who="B")
        source.write_text("월 1% \n")
        self.submit("B", error="source_changed")
        check = dict(turn="T01", participant="B", label="R023", reason="공백만 달라 계산 동일")
        self.apply("confirm_source", **check, source_sha256="bad", error="invalid_source_digest")
        self.apply("confirm_source", **check, source_sha256="0"*64, error="source_changed")
        sha = hashlib.sha256(source.read_bytes()).hexdigest()
        self.apply("pause", instruction="대기")
        self.apply("confirm_source", **check, source_sha256=sha, error="paused")
        self.apply("resume", instruction="재개")
        self.apply("confirm_source", **check, source_sha256=sha)
        source.write_text("월 10%\n")
        self.submit("B", error="source_changed")
        source.unlink()
        self.submit("B", error="source_changed")
        self.apply("confirm_source", **check, source_sha256=sha, error="source_changed")
        source.write_text("월 1% \n")
        self.submit("B")
        self.reply("C", result="unavailable")
        source.write_text("월 10%\n")
        self.report.write_text(self.report.read_text() + "\n[검토](turns/t01.md)\n")
        self.apply("finish", turn="T01", summary="판본 불일치", error="source_changed")
        source.write_text("월 1%  \n")
        sha = hashlib.sha256(source.read_bytes()).hexdigest()
        self.apply("confirm_source", **check, source_sha256=sha)
        self.apply("finish", turn="T01", summary="확인 완료")
        self.assertEqual([], self.open_turn(["B"])["dispatchable"])
        self.apply("redirect", instruction="변경된 자료로 다시 검토")
        profile = self.call("handoff", "D001", "B")["profile_sha256"]
        self.call("profile", "D001", "B", event={
            "previous_sha256": profile, "sources": {"R023": relative}})
        self.assertEqual(["B"], self.open_turn(["B"])["dispatchable"])

    def test_brief_preserves_ready_received_and_who_must_act(self):
        self.people(("A", "B", "C"))
        self.open_turn(["A", "B", "C"])
        for who in "AB":
            self.record(1, who=who)
            self.record(2, "ready", who=who)
        self.submit("A")

        def brief():
            return self.call("show", "D001", "--brief")

        before = {p: p.read_bytes() for p in self.docs.rglob("*") if p.is_file()}
        state = brief()
        self.assertNotIn("history", state)
        self.assertEqual(["C"], state["dispatchable"])
        self.assertEqual(["B"], state["ready"])
        self.assertEqual({"A": "submitted"}, state["turn"]["replies"])
        self.assertEqual(before, {p: p.read_bytes() for p in self.docs.rglob("*") if p.is_file()})
        self.apply("ask", reason="access", question="자료 추가?")
        self.assertEqual("user_answer", brief()["next_action"])
        self.apply("pause", instruction="보류")
        self.assertEqual("user_resume", brief()["next_action"])
        self.apply("resume", instruction="계속")
        self.apply("answer", decision="decline", instruction="거절")
        self.report.write_text(self.report.read_text() + "\n변경\n")
        self.assertEqual("moderator_check_report", brief()["next_action"])
        self.assertEqual(["B"], brief()["ready"])
        self.assertEqual([], brief()["dispatchable"])

    def test_shared_report_review_and_closure(self):
        self.make_report()
        self.register_report()
        first = self.open_turn(ROSTER)
        self.assertEqual(self.digest, first["report_sha256"])
        self.submit(ROSTER[2])
        self.submit(ROSTER[1], reply_to=["T01/R023-S"], error="unreviewed_contribution")
        self.submit(ROSTER[1])
        self.apply("finish", turn="T01", summary="중간", error="missing_reply")
        self.reply(ROSTER[0], result="unavailable")
        self.apply("finish", turn="T01", summary="누락", error="report_unchanged")
        with self.report.open("a", encoding="utf-8") as out:
            out.write("한 차례 종합\n")
        self.apply("finish", turn="T01", summary="근거 누락", error="missing_turn_link")
        checkpoint = self.synthesize("T01")
        self.assertEqual("waiting_user", checkpoint["execution"])
        self.assertNotEqual(self.digest, checkpoint["report_sha256"])
        self.open_turn(ROSTER, error="user_input_required")
        self.apply("answer", decision="continue", instruction="교차 검토")
        current = self.apply("start", kind="cross_review", participants=ROSTER[1:],
                             prompt="이전 요약과 S의 반론을 검토")
        self.assertEqual(checkpoint["report_sha256"], current["report_sha256"])
        self.submit(ROSTER[1], "T02", "confirmed", error="report_mismatch")
        self.digest = current["report_sha256"]
        self.submit(ROSTER[1], "T02", "initial", error="prior_review_required")
        self.submit(ROSTER[1], "T02", "confirmed", reply_to=["T01/R023-J"],
                    error="unreviewed_contribution")
        self.submit(ROSTER[1], "T02", "confirmed", reply_to=["T01/R023-S"])
        self.submit(ROSTER[2], "T02", "correction")
        self.synthesize("T02")
        self.apply("answer", decision="continue", instruction="논의 종료")
        self.apply("conclude", summary="종료", error="report_unchanged")
        with self.report.open("a", encoding="utf-8") as out:
            out.write("최종 판단 · 적용 보류\n")
        self.apply("conclude", summary="적용 보류")
        closed = self.call("show", "D001")
        self.assertEqual("concluded", closed["execution"])
        self.assertEqual("correction", closed["history"][-4]["review"])
        self.assertEqual(hashlib.sha256(self.report.read_bytes()).hexdigest(),
                         closed["report_sha256"])
        self.assertEqual([self.report], list(self.docs.rglob("key-discussion.md")))
        self.assertFalse(list(self.docs.rglob("key-conclusion.md")))

    def test_shared_report_drift_pauses_dispatch_even_after_reload(self):
        self.make_report()
        self.register_report()
        self.open_turn(ROSTER)
        self.reply(ROSTER[0], error="report_mismatch")
        self.submit(ROSTER[0])
        self.apply("pause", instruction="중단")
        before = self.report.read_bytes()
        self.report.write_bytes(before + b"edited")
        self.assertEqual([], self.apply("resume", instruction="재개")["dispatchable"])
        now = self.call("show", "D001")
        self.assertEqual("report_changed", now["report_issue"])
        self.assertEqual([], now["dispatchable"])
        self.submit(ROSTER[1], error="report_changed")
        self.report.write_bytes(before)
        self.assertEqual(ROSTER[1:], self.call("show", "D001")["dispatchable"])
        self.submit(ROSTER[1], review="accepted", error="invalid_review")
        self.submit(ROSTER[1])
        self.reply(ROSTER[2], result="failed")
        self.synthesize("T01")

    def test_report_binding_is_local_unique_and_can_upgrade_between_legacy_turns(self):
        self.make_report()
        self.relative = "../outside/key-discussion.md"
        self.register_report(error="invalid_report_path")
        self.relative = self.report.relative_to(self.docs).as_posix()
        self.create()
        self.open_turn(ROSTER[:1])
        self.reply(ROSTER[0])
        self.apply("finish", turn="T01", summary="기존 논의")
        self.open_turn(ROSTER, report=self.relative)
        self.assertEqual(self.relative, self.call("show", "D001")["report"])
        other = self.report.parents[1] / "d001-other"
        other.mkdir()
        (other / self.report.name).write_bytes(self.report.read_bytes())
        self.submit(ROSTER[0], "T02", error="ambiguous_report")
        self.apply("cancel", instruction="중복 정리 전 취소")

    def test_symlink_or_missing_report_is_not_read(self):
        self.make_report()
        original = self.report.rename(self.report.with_name("old.md"))
        self.register_report(error="missing_report")
        self.report.symlink_to(original)
        self.register_report(error="redirected_report")

    def test_next_turn_uses_published_version_unless_redirected(self):
        self.make_report()
        self.register_report()
        self.open_turn(ROSTER[:1])
        self.submit(ROSTER[0])
        self.synthesize("T01")
        self.apply("answer", decision="continue", instruction="한 번 더")
        with self.report.open("a", encoding="utf-8") as out:
            out.write("변경된 전제\n")
        self.assertEqual("report_changed", self.call("show", "D001")["report_issue"])
        self.open_turn(ROSTER, error="report_changed")
        self.apply("redirect", instruction="변경된 전제로 진행")
        changed = self.open_turn(ROSTER)
        self.assertEqual(hashlib.sha256(self.report.read_bytes()).hexdigest(),
                         changed["report_sha256"])

    def test_abandoned_and_single_session_results_cannot_be_peer_replies(self):
        self.make_report()
        self.register_report()
        self.open_turn(ROSTER)
        self.submit(ROSTER[0])
        self.apply("redirect", instruction="첫 질문 폐기")
        self.open_turn(ROSTER[1:2])
        self.reply(ROSTER[1], "T02", result="source_review")
        self.synthesize("T02")
        self.apply("answer", decision="continue", instruction="한 번 더")
        self.open_turn(ROSTER[2:])
        self.digest = hashlib.sha256(self.report.read_bytes()).hexdigest()
        for target in ("T01/R023-J", "T02/R023-K"):
            self.submit(ROSTER[2], "T03", reply_to=[target], error="unreviewed_contribution")
        self.submit(ROSTER[2], "T03")
        (self.report.parent / "turns/t03.md").unlink()
        with self.report.open("a", encoding="utf-8") as out:
            out.write("[질답](turns/t03.md#s)\n")
        self.apply("finish", turn="T03", summary="누락된 질답", error="missing_turn_record")

    def people(self, roster=("B", "C")):
        self.make_report()
        self.apply("create", title="근무표", participants=list(roster), mode="guided",
                   mandate="교체 시험", limit=4, report=self.relative, continuity=True)
        self.people_dir = self.report.parent / "participants"
        for person in roster:
            self.call("profile", "D001", person, event={
                "persona": "작은 실험을 선호하는 기획자" if person == "C" else "근무표 담당자",
                "knowledge": "R023-K S14 직접 열람", "experience": "B의 추가 근무 우려"})

    def record(self, step, stage="started", who="C", turn="T01", error=None, **options):
        data = dict(stage=stage, report_sha256=self.digest, note="2주 차 지원팀 교육",
                    next="주별 부족분 비교", details="실제 95, 기준 100, 후보 87")
        data.update(options)
        return self.call("checkpoint", "D001", who, turn, "--step", str(step),
                         event=data, error=error)

    def test_continuity_across_processes_reuses_inputs_and_acknowledges_once(self):
        self.people()
        self.open_turn(["B", "C"])
        self.record(1)
        self.record(1, who="B")
        self.record(2, "progress", note="WAPE 검산", details="K 14.75%, 후보 4.50%")
        folder = self.people_dir / "c"
        progress = folder / "key-progress.md"
        before = progress.read_bytes()
        state = self.call("handoff", "D001", "C")
        self.assertEqual("in_progress", state["status"])
        self.assertEqual(2, state["step"])
        self.assertEqual("주별 부족분 비교", state["last"]["next"])
        source = folder / state["last"]["reference"]
        original = source.read_bytes()
        self.assertEqual(hashlib.sha256(original).hexdigest(), state["last"]["sha256"])
        self.assertIn("14.75%", original.decode())
        self.assertEqual(1, self.call("handoff", "D001", "B")["step"])
        self.submit("C", error="speaker_not_ready")
        self.record(2, "progress", error="stale_step")
        self.record(3, "ready", note="교육 주 증가", details="B 씨, 0건에서 8건입니다.",
                    next="사회자 접수")
        self.assertTrue(progress.read_bytes().startswith(before))
        self.assertEqual(original, source.read_bytes())
        pending = self.call("show", "D001")
        self.assertEqual(["B"], pending["dispatchable"])
        self.assertEqual(["B", "C"], pending["missing"])
        self.assertEqual("ready", pending["speakers"]["C"]["status"])
        self.record(4, "ready", error="already_ready")
        self.submit("C")
        received = self.call("handoff", "D001", "C")
        self.assertEqual("received", received["status"])
        self.assertEqual("submitted", received["receipt"])
        self.assertFalse(received["can_work"])
        self.submit("C", error="duplicate_reply")
        self.record(4, error="duplicate_reply")
        self.reply("B", result="unavailable")
        published = self.synthesize("T01")
        self.digest = published["report_sha256"]
        finished = self.call("handoff", "D001", "C")
        self.assertEqual({"turn": "T01", "result": "submitted", "evidence": "turns/t01.md#C"},
                         finished["last_receipt"])
        self.assertFalse(finished["can_work"])
        self.call("profile", "D001", "C", event={
            "previous_sha256": state["profile_sha256"], "knowledge": "R023-Q 추가",
            "experience": "T01/B의 질문을 반영했다."})
        profile = (folder / "key-participant.md").read_text()
        for fact in ("기획자", "R023-K", "R023-Q", "T01/B"):
            self.assertIn(fact, profile)
        self.call("profile", "D001", "C", event={
            "previous_sha256": state["profile_sha256"], "knowledge": "중복"},
            error="profile_changed")
        second = self.open_turn(["C"])
        self.assertEqual("assigned", second["speakers"]["C"]["status"])
        self.record(4, "progress", turn="T02", error="invalid_stage")
        self.record(4, turn="T02")
        self.record(5, "ready", turn="T02")
        self.submit("C", turn="T02", review="confirmed")
        self.assertEqual(2, len([event for event in self.call("show", "D001")["history"]
                                 if event["action"] == "reply" and event["participant"] == "C"]))

    def test_unindexed_reference_requires_explicit_verification_before_resume(self):
        self.people()
        self.open_turn(["C"])
        self.record(1)
        progress = self.people_dir / "c" / "key-progress.md"
        previous = progress.read_bytes()
        result = self.record(2, "progress")
        # Simulate a stop between publishing the immutable evidence and the index.
        complete = progress.read_bytes()
        progress.write_bytes(previous)
        recovered = self.call("handoff", "D001", "C")
        self.assertEqual("unindexed", recovered["status"])
        self.assertEqual(result["last"], recovered["pending"])
        self.assertEqual([], self.call("show", "D001")["dispatchable"])
        self.record(2, "progress", error="unindexed_reference")
        self.call("reconcile", "D001", "C", "--sha256", "f"*64, error="reference_changed")
        self.assertEqual(previous, progress.read_bytes())
        repaired = self.call("reconcile", "D001", "C", "--sha256", result["last"]["sha256"])
        self.assertEqual(complete, progress.read_bytes())
        self.assertTrue(repaired["can_work"])
        self.record(3, "ready")
        self.submit("C")

    def test_changed_or_missing_evidence_blocks_only_affected_speaker(self):
        self.people()
        self.open_turn(["B", "C"])
        state = self.record(1)
        self.record(2, "ready")
        evidence = self.people_dir / "c" / state["last"]["reference"]
        original = evidence.read_bytes()
        evidence.write_bytes(original + b"altered")
        view = self.call("show", "D001")
        self.assertEqual("reference_changed", view["speakers"]["C"]["issue"])
        self.assertEqual(["B"], view["dispatchable"])
        self.submit("C", error="reference_changed")
        evidence.write_bytes(original)
        (self.people_dir / "c" / "references" / "t01-0002.md").unlink()
        self.call("handoff", "D001", "C", error="missing_reference")
        self.reply("C", result="failed")

    @unittest.skipUnless(os.name == "posix", "Directory lock is released by the POSIX kernel")
    def test_worker_exit_after_writing_final_return_never_restarts_work(self):
        self.people()
        self.open_turn(["C"])
        self.record(1)
        # End a real writer after publishing evidence, before updating its progress.
        probe = """
import os, sys
sys.path.insert(0, sys.argv.pop(1))
import discussion, participants
publish = participants.publish
def interrupted(path, text, **options):
    publish(path, text, **options)
    if path.parent.name == "references":
        os._exit(17)
participants.publish = interrupted
sys.exit(discussion.main())
"""
        result = subprocess.run(
            [sys.executable, "-IB", "-c", probe, str(SCRIPT.parent), "--docs", str(self.docs),
             "checkpoint", "D001", "C", "T01", "--step", "2"],
            input=json.dumps(dict(stage="ready", report_sha256=self.digest, note="답변 준비",
                                  next="접수", details="교육 주에는 부족분이 늘었다.")),
            text=True, capture_output=True)
        self.assertEqual(17, result.returncode, result.stderr or result.stdout)
        state = self.call("handoff", "D001", "C")
        self.assertFalse(state["can_work"])
        self.assertEqual("ready", state["pending"]["stage"])
        self.submit("C", error="speaker_not_ready")
        restored = self.call("reconcile", "D001", "C", "--sha256", state["pending"]["sha256"])
        self.assertEqual("ready", restored["status"])
        self.assertEqual([], self.call("show", "D001")["dispatchable"])
        self.submit("C")
        self.submit("C", error="duplicate_reply")

    def test_worker_state_follows_moderation_and_never_edits_shared_files(self):
        self.people()
        self.open_turn(["C"])
        self.record(1, who="B", error="unknown_participant")
        self.record(1, report_sha256="f"*64, error="report_mismatch")
        self.record(1, stage="done", error="invalid_stage")
        self.record(1, note="a\nb", error="invalid_text")
        self.call("profile", "D001", "C", event={}, error="turn_in_progress")
        self.record(1)
        self.apply("pause", instruction="잠시 중단")
        self.record(2, "progress", error="paused")
        self.assertFalse(self.call("handoff", "D001", "C")["can_work"])
        self.apply("resume", instruction="계속")
        self.apply("ask", reason="criteria", question="기준 변경?")
        self.record(2, "ready", error="user_input_required")
        self.apply("answer", decision="redirect", instruction="새 기준")
        self.open_turn(["C"])
        self.record(2, "ready", error="wrong_turn")
        self.record(2, turn="T02")
        self.assertEqual(self.digest, hashlib.sha256(self.report.read_bytes()).hexdigest())
        self.report.write_bytes(self.report.read_bytes() + b"new version")
        self.record(3, "ready", turn="T02", error="report_changed")
        self.assertFalse(self.call("handoff", "D001", "C")["can_work"])
        self.apply("cancel", instruction="종료")
        self.record(3, "ready", turn="T02", error="discussion_closed")

    def test_profile_isolation_and_legacy_records(self):
        self.make_report()
        create = dict(title="시험", mode="guided", limit=1, mandate="승계", report=self.relative)
        for roster, error in [(["A", "a"], "duplicate_participant"),
                              (["../b"], "invalid_participant_id")]:
            self.apply("create", participants=roster, continuity=True, error=error, **create)
        self.apply("create", participants=["C"], continuity="true",
                   error="invalid_continuity", **create)
        self.apply("create", participants=["C"], continuity=True, **create)
        self.open_turn(["C"], error="missing_profile")
        self.call("profile", "D001", "D", event={"persona": "x"}, error="unknown_participant")
        base = self.report.parent / "participants"
        base.mkdir()
        (base / "c").symlink_to(self.docs, target_is_directory=True)
        self.call("profile", "D001", "C", event={"persona": "x"}, error="redirected_participant")
        self.assertFalse((self.docs / "key-participant.md").exists())
        self.call("apply", "D002", "--revision", "0", event=dict(
            action="create", title="이전 논의", participants=["R023-K"], mandate="자료 비교",
            mode="guided", limit=1))
        self.call("handoff", "D002", "R023-K", error="continuity_disabled")
