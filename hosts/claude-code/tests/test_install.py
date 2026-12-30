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

    def test_discuss_conversion_permission_link_resolves_in_installed_entry(self):
        installer.install(self.config)
        package = self.skills / "keystone-discuss"
        records = (package / "references/records.md").read_text(encoding="utf-8")
        entry = (package / "SKILL.md").read_text(encoding="utf-8")
        anchor = "permission-to-create-and-proceed"
        self.assertIn(f"(../SKILL.md#{anchor})", records)
        headings = [line.lstrip("# ").lower().replace(" ", "-")
                    for line in entry.splitlines() if line.startswith("#")]
        self.assertIn(anchor, headings)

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

    def choice(self, project, host, action, *extra):
        if host == "codex":
            helper = installer.REPO / "skills/keystone-init/scripts/title_choice.py"
        else:
            helper = self.skills / "keystone-init/scripts/claude_title_setup.py"
        proc = subprocess.run([sys.executable, "-I", "-B", str(helper), action,
                               "--project", str(project), *extra], capture_output=True, text=True)
        result = json.loads(proc.stdout)
        if proc.returncode:
            raise ValueError(result["diagnostics"][0]["message"])
        return result["summary"]["choice"]

    def test_each_host_asks_once_and_respects_the_other_choice(self):
        installer.install(self.config)
        for first, second in [("claude", "codex"), ("codex", "claude")]:
            for answer, other in [("no", "yes"), ("yes", "no"), ("yes", "yes"), ("no", "no")]:
                with self.subTest(first=first, answer=answer, other=other):
                    project = self.root / f"{first}-{answer}-{other}"
                    project.mkdir()
                    self.assertEqual("ask", self.choice(project, first, "status"))
                    self.assertEqual([], list(project.iterdir()))
                    states = {"yes": "enabled", "no": "declined"}
                    self.assertEqual(states[answer], self.choice(project, first, answer))
                    self.assertEqual("ask", self.choice(project, second, "status"))
                    self.assertFalse((project / ("." + second)).exists())
                    self.assertEqual(states[other], self.choice(project, second, other))
                    for host, response in ((first, answer), (second, other)):
                        self.assertEqual(states[response], self.choice(project, host, "status"))
                        filename = "config.toml" if host == "codex" else "settings.local.json"
                        self.assertEqual(response == "yes",
                                         (project / ("." + host) / filename).exists())
                    for host, response in ((first, answer), (second, other)):
                        if response == "no":
                            self.assertEqual("enabled", self.choice(project, host, "yes"))
                            marker = project / ("." + host) / "keystone-title.declined"
                            self.assertFalse(marker.exists())
                    for host in ("claude", "codex"):
                        self.assertEqual("enabled", self.choice(project, host, "status"))

    def test_installed_init_uses_the_same_question_in_both_hosts(self):
        installer.install(self.config)
        question = "이 프로젝트에서 Round를 선택하면 현재 도구의 세션 제목을 `R031:스킬이식` 형식으로 표시할까요? (yes/no)"
        for entry in (installer.REPO / "skills/keystone-init/SKILL.md",
                      self.skills / "keystone-init/SKILL.md"):
            self.assertIn(question, entry.read_text())
            self.assertIn("bare Init in a ready project", entry.read_text())

    def test_existing_codex_config_is_preserved(self):
        directory = self.root / ".codex"
        directory.mkdir()
        config = directory / "config.toml"
        config.write_text("# user preferences\n")
        self.assertEqual("patch_required", self.choice(self.root, "codex", "yes"))
        self.assertEqual("# user preferences\n", config.read_text())
        # Init performs the existing bounded TOML edit when requested by the helper.
        with config.open("a") as output:
            output.write((installer.REPO / ".codex/config.toml").read_text())
        self.assertEqual("enabled", self.choice(self.root, "codex", "status", "--codex-hook-verified"))
        self.assertTrue(config.read_text().startswith("# user preferences\n"))

    def test_title_settings_conflicts_leave_user_file_intact(self):
        installer.install(self.config)
        self.root.joinpath(".claude").mkdir()
        settings = self.root / ".claude/settings.local.json"
        for invalid in ('{', '{"hooks": []}', '{"hooks": {"UserPromptSubmit": {}}}'):
            settings.write_text(invalid)
            with self.assertRaises(ValueError):
                self.choice(self.root, "claude", "yes")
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
        entry = (self.skills / "keystone-init/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("CLAUDE.md", entry)
        self.assertIn("scripts/project_guidance.py", entry)
        self.assertNotIn("managed AGENTS.md block", entry)
        project = self.root / "project"
        docs = project / "project-docs"
        docs.mkdir(parents=True)
        claude = project / "CLAUDE.md"
        agents = project / "AGENTS.md"
        args = ["project_guidance.py", "--project-root", str(project), "--document-root",
                "project-docs"]
        plan = json.loads(self.run_package("init", *args))
        self.assertEqual(Path(plan["summary"]["target"]), claude.resolve())
        self.assertFalse(claude.exists())
        self.assertFalse(agents.exists())
        self.run_package("init", *args, "--apply", "--semantic-reviewed",
                         "--expected-baseline", plan["summary"]["baseline"])
        self.assertFalse(agents.exists())
        self.assertIn("project-docs/key-context-map.md", claude.read_text())
        self.assertNotIn("@AGENTS.md", claude.read_text())
        self.assertIn("Do not bundle implementation", claude.read_text())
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

    def test_guidance_review_cannot_cross_hosts_even_with_identical_files(self):
        installer.install(self.config)
        project = self.root / "project"
        project.mkdir()
        codex = installer.REPO / "skills/keystone-init/scripts/project_guidance.py"
        claude = self.skills / "keystone-init/scripts/project_guidance.py"
        args = ["--project-root", str(project), "--document-root", "docs"]
        for before in (None, b"User rules\r\n"):
            if before is not None:
                for name in ("AGENTS.md", "CLAUDE.md"):
                    (project / name).write_bytes(before)
            for source, target in ((codex, claude), (claude, codex)):
                with self.subTest(before=before, source=source):
                    preview = json.loads(self.run_package("init", str(source), *args))
                    result = subprocess.run(
                        [sys.executable, "-IB", str(target), *args, "--apply",
                         "--semantic-reviewed", "--expected-baseline",
                         preview["summary"]["baseline"]],
                        env=self.env, capture_output=True, text=True,
                    )
                    self.assertEqual(result.returncode, 1)
                    self.assertEqual(json.loads(result.stdout)["diagnostics"][0]["code"],
                                     "stale_baseline")
                    for name in ("AGENTS.md", "CLAUDE.md"):
                        path = project / name
                        self.assertEqual(path.read_bytes() if path.exists() else None, before)

    def test_claude_replaces_only_its_block_and_preserves_import(self):
        installer.install(self.config)
        project = self.root / "mixed"
        project.mkdir()
        agents = project / "AGENTS.md"
        claude = project / "CLAUDE.md"
        old = (b"<!-- keystone:project-guidance:start -->\nRetired\n"
               b"<!-- keystone:project-guidance:end -->")
        prefix, suffix = b"@AGENTS.md\r\n# Team\r\n", b"\r\n# Local\nKeep this."
        agents.write_bytes(old)
        stamp = agents.stat().st_mtime_ns
        claude.write_bytes(prefix + old + suffix)
        args = ["project_guidance.py", "--project-root", str(project), "--document-root", "docs"]
        plan = json.loads(self.run_package("init", *args))["summary"]
        self.assertEqual(Path(plan["target"]), claude.resolve())
        self.assertEqual(plan["change"], "replace")
        self.assertEqual(claude.read_bytes(), prefix + old + suffix)
        self.run_package("init", *args, "--apply", "--semantic-reviewed",
                         "--expected-baseline", plan["baseline"])
        block = plan["proposed_block"].encode().rstrip(b"\n")
        self.assertEqual(claude.read_bytes(), prefix + block + suffix)
        self.assertEqual(agents.read_bytes(), old)
        self.assertEqual(agents.stat().st_mtime_ns, stamp)
        self.assertEqual(json.loads(self.run_package("init", *args))["summary"]["change"],
                         "no_change")
