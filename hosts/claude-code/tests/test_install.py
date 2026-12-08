# keystone: id=key.r031.claude.install-tests kind=output_artifact artifact_kind=test verifies=key.r031.claude.installer
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch


HOST = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("claude_install", HOST / "install.py")
installer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(installer)


class ClaudeInstallTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.config = self.root / "claude profile"
        self.skills = self.config / "skills"
        self.pointer = self.config / installer.STORE / "current"
        self.env = dict(os.environ, CLAUDE_CONFIG_DIR=str(self.config),
                        CODEX_HOME=str(self.root / "unused-codex"))

    def run_package(self, role, *args):
        return subprocess.check_output(
            [sys.executable, "-B", *args], cwd=self.skills / ("keystone-" + role) / "scripts",
            env=self.env, text=True,
        )

    def test_fresh_install_and_upgrade(self):
        installer.install(self.config)
        first = self.pointer.resolve()
        (self.skills / "personal-skill").mkdir()
        installer.install(self.config)
        self.assertNotEqual(first, self.pointer.resolve())
        self.assertTrue((self.skills / "personal-skill").is_dir())
        for role, required in installer.REQUIRED_FILES.items():
            package = self.skills / f"keystone-{role}"
            self.assertIn(f"name: keystone-{role}\n", (package / "SKILL.md").read_text())
            self.assertIn("CONTRACT.md", (package / "SKILL.md").read_text())
            self.assertTrue((package / "CONTRACT.md").is_file())
            self.assertTrue(all((package / file).is_file() for file in required))
        self.assertFalse((self.skills / "keystone-reader/scripts/keystone_session_title.py").exists())

    def test_round_title_hook_from_installed_project_settings(self):
        project = self.root / "project"
        settings = project / ".claude/settings.local.json"
        settings.parent.mkdir(parents=True)
        original = {"permissions": {"allow": ["Read"]}, "hooks": {"Stop": []}}
        settings.write_text(json.dumps(original))
        docs = project / "custom docs"
        (docs / "state").mkdir(parents=True)
        (docs / "state/manifest.json").write_text('{"schema_version":1,"mode":"managed"}')
        path = "custom docs/works/r031/order.md"
        order = project / path
        order.parent.mkdir(parents=True)
        event = {"event": "created", "at": "2026-12-08", "ref": "R031", "note": "fixture"}
        order.write_text("# R031 알림 설정 개선\n<!-- keystone-work-event " + json.dumps(event) + " -->\n")
        (docs / "state/current.json").write_text(json.dumps({
            "schema_version": 2, "states": {"in_progress": [
                {"ref": "R031", "kind": "round", "parent": None, "order_path": path,
                 "approval": "pending", "finalization": None}]}}))
        state_path = docs / "state/current.json"
        current = json.loads(state_path.read_text())
        child = dict(current["states"]["in_progress"][0], ref="R031-A")
        current["states"]["in_progress"].append(child)
        state_path.write_text(json.dumps(current))
        with order.open("a") as output:
            output.write("<!-- keystone-work-event " + json.dumps(dict(event, ref="R031-A")) + " -->\n")
        for _ in range(2):
            subprocess.run([sys.executable, "-B", str(HOST / "install.py"),
                            "--title-project", str(project), "--document-root", "custom docs"],
                           env=self.env, check=True, capture_output=True)
        config = json.loads(settings.read_text())
        self.assertEqual(original["permissions"], config["permissions"])
        self.assertEqual([], config["hooks"]["Stop"])
        group, = config["hooks"]["UserPromptSubmit"]
        hook, = group["hooks"]

        def submit(prompt, session="s1", **extra):
            payload = dict(hook_event_name="UserPromptSubmit", session_id=session,
                           cwd=str(project), prompt=prompt, **extra)
            result = subprocess.run(hook["command"], shell=True, cwd=project, env=self.env,
                                    input=json.dumps(payload), capture_output=True, text=True, check=True)
            return json.loads(result.stdout)

        def titled(topic):
            return {"hookSpecificOutput": {"hookEventName": "UserPromptSubmit",
                                           "sessionTitle": "R031:" + topic}}

        self.assertEqual({}, submit("/keystone-reader"))
        self.assertEqual({}, submit("R031", session="other"))
        self.assertEqual(titled("알림설정"), submit("R031"))
        self.assertEqual({}, submit("R031"))
        self.assertEqual(titled("세션제목"), submit("R031 세션 제목 작업을 진행하죠"))
        self.assertEqual(titled("알림설정"), submit("그럼 R031을 시작하죠"))
        self.assertEqual(titled("login"), submit("start R031 login"))
        self.assertEqual({"hookSpecificOutput": {"hookEventName": "UserPromptSubmit",
                                               "sessionTitle": "R031-A:상태표시"}},
                         submit("R031-A 상태 표시 작업을 진행하죠"))
        for text in ("R031 진행 상황을 확인해 주세요", "R031 진행해도 될까요?",
                     "R031 진행하지 마세요", "R031 상태 검토를 진행해 주세요", "R031과 R032를 진행하죠", "R999 작업을 시작하죠"):
            self.assertEqual({}, submit(text), text)
        self.assertEqual({}, submit("R031 진행해 주세요", session_title="사용자 제목"))

    def test_title_settings_conflicts_leave_user_file_intact(self):
        self.root.joinpath(".claude").mkdir()
        settings = self.root / ".claude/settings.local.json"
        for invalid in ('{', '{"hooks": []}', '{"hooks": {"UserPromptSubmit": {}}}'):
            settings.write_text(invalid)
            with self.assertRaises(ValueError):
                installer.enable_title(self.root, "00_docs")
            self.assertEqual(invalid, settings.read_text())

    def test_refuses_existing_user_skill(self):
        custom = self.skills / "keystone-reader"
        custom.mkdir(parents=True)
        (custom / "SKILL.md").write_text("personal")
        with self.assertRaisesRegex(ValueError, "not managed"):
            installer.install(self.config)
        self.assertEqual((custom / "SKILL.md").read_text(), "personal")
        self.assertFalse(self.pointer.exists())
        self.assertEqual(list(self.skills.iterdir()), [custom])

    def test_failed_update_and_retry(self):
        installer.install(self.config)
        previous = self.pointer.resolve()
        with patch.object(installer.os, "replace", side_effect=OSError("switch failed")):
            with self.assertRaisesRegex(OSError, "switch failed"):
                installer.install(self.config)
        self.assertEqual(self.pointer.resolve(), previous)
        self.assertTrue((self.skills / "keystone-init/CONTRACT.md").is_file())
        installer.install(self.config)
        self.assertNotEqual(self.pointer.resolve(), previous)

    def test_installed_entrypoints_in_a_claude_only_project(self):
        installer.install(self.config)
        project = self.root / "project"
        docs = project / "project-docs"
        docs.mkdir(parents=True)
        agents = project / "AGENTS.md"
        agents.write_text("User policy\n")
        args = ["project_guidance.py", "--project-root", str(project), "--document-root",
                "project-docs"]
        plan = json.loads(self.run_package("init", *args))
        self.run_package("init", *args, "--apply", "--semantic-reviewed",
                         "--expected-baseline", plan["summary"]["baseline"])
        self.assertTrue(agents.read_text().startswith("User policy\n"))
        self.assertIn("project-docs/key-context-map.md", agents.read_text())
        self.assertEqual(json.loads(self.run_package("init", *args))["summary"]["change"], "no_change")
        for role, entry in [
            ("reader", "work_state_runtime.py"), ("author", "validate_finalization.py"),
            ("coordinator", "validate_closure.py"), ("connect", "github_workflow.py"),
        ]:
            self.assertIn("usage:", self.run_package(role, entry, "--help"))
        self.assertEqual(json.loads(self.run_package("ideas", "ideas.py", "--doc-root",
                                                    str(docs)))["summary"]["total"], 0)
        (docs / "policy.md").write_text("<!-- key: id=key.test.policy -->\n")
        request = {"repository_root": str(project), "document_root": "project-docs",
                   "initiator": "reader", "discovery_mode": "audit"}
        self.run_package("linker", "-m", "graph_runtime.readiness_cli", "--request-json",
                         json.dumps(request))
        self.assertTrue(list((self.config / "cache/keystone").glob("*/reference-index.sqlite3")))
        self.assertFalse((self.root / "unused-codex").exists())
