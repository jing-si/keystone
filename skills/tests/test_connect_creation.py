"""Remote creation/recovery contracts with no network or credential-store writes."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'scripts'))
import github_workflow as github
from standards_runtime import StandardsError


class ConnectCreationTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / '.keystone').mkdir()
        (self.root / '.keystone/standards.json').write_text(json.dumps({
            'schema_version': 1, 'document_root': '00_docs', 'bundles': [{
                'id': 'common', 'path': '00_docs/standards/common', 'role': 'common',
                'entrypoint': 'key-standard.md', 'remote': 'https://github.com/example/standards.git',
                'branch': 'main'}]}))
        self.request = dict(task='setup', approved_task='setup', bundle='common',
                            operation='repo-create', owner_type='user', visibility='private')
        self.response = dict(full_name='example/standards', default_branch='main', private=True)

    def perform(self, request=None, response=None):
        with patch.object(github, 'credential', return_value={}), \
                patch.object(github, 'gh_json', side_effect=[{'login': 'example'},
                             response or self.response]) as api:
            result = github.execute(self.root, request or self.request)
            return result, api.call_args_list

    def test_personal_creation_has_initial_commit_without_local_head(self):
        result, calls = self.perform()
        self.assertEqual(result['status'], 'created')
        self.assertFalse(result['standards_ready'])
        args = calls[-1].args[1]
        self.assertIn('user/repos', args)
        self.assertIn('auto_init=true', args)
        self.assertIn('private=true', args)
        self.assertFalse((self.root / '00_docs').exists())

    def test_organization_creation_and_public_visibility_are_explicit(self):
        req = dict(self.request, owner_type='organization', visibility='public')
        with patch.object(github, 'credential', return_value={}), \
                patch.object(github, 'gh_json', return_value=dict(self.response, private=False)) as api:
            result = github.execute(self.root, req)
            self.assertEqual(result['visibility'], 'public')
            self.assertEqual(api.call_count, 1)
            self.assertIn('orgs/example/repos', api.call_args.args[1])
            self.assertIn('private=false', api.call_args.args[1])

    def test_mismatched_owner_never_posts(self):
        with patch.object(github, 'credential', return_value={}), \
                patch.object(github, 'gh_json', return_value={'login': 'another'}) as api:
            with self.assertRaisesRegex(StandardsError, 'repository_owner_mismatch'):
                github.execute(self.root, self.request)
            self.assertEqual(api.call_count, 1)

    def test_scope_failures_precede_authentication(self):
        for changes in ({'visibility': None}, {'owner_type': 'guess'},
                        {'approved_task': 'other'}, {'bundle': 'local'}):
            with self.subTest(changes=changes), patch.object(github, 'credential') as auth:
                with self.assertRaises(StandardsError):
                    github.execute(self.root, dict(self.request, **changes))
                auth.assert_not_called()

    def test_branch_and_visibility_mismatch_report_created_but_needs_review(self):
        for change, status in [({'default_branch': 'master'}, 'created_needs_branch_review'),
                               ({'private': False}, 'created_needs_visibility_review')]:
            result, _ = self.perform(response=dict(self.response, **change))
            self.assertEqual(result['status'], status)
            self.assertFalse(result['standards_ready'])

    def test_creation_failure_does_not_retry_or_rollback(self):
        with patch.object(github, 'credential', return_value={}), \
                patch.object(github, 'gh_json', side_effect=[{'login': 'example'},
                             StandardsError('github_operation_failed')]) as api:
            with self.assertRaises(StandardsError):
                github.execute(self.root, self.request)
            self.assertEqual(api.call_count, 2)

    def test_recovery_status_without_clone_is_read_only(self):
        with patch.object(github, 'credential', return_value={}), \
                patch.object(github, 'gh_json', return_value=self.response) as api:
            result = github.execute(self.root, dict(self.request, operation='repo-status'))
            self.assertEqual(result['status'], 'observed')
            self.assertEqual(api.call_args.args[1], ['api', 'repos/example/standards'])

    def test_response_identity_must_match(self):
        with self.assertRaisesRegex(StandardsError, 'invalid_github_response'):
            self.perform(response=dict(self.response, full_name='other/repo'))

    def test_package_executes_without_repository_imports(self):
        package = Path(__file__).resolve().parents[1] / 'keystone-connect/scripts'
        for script in ['github_workflow.py', 'standards_runtime.py']:
            copied = self.root / script
            copied.write_bytes((package / script).read_bytes())
        for script in ['github_workflow.py', 'standards_runtime.py']:
            result = subprocess.run([sys.executable, '-I', str(self.root / script), '--help'],
                                    cwd=self.root, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == '__main__':
    unittest.main()
