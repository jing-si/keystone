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
