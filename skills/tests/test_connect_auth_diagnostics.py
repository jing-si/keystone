"""Safe diagnostics and authentication reuse; no real credentials or network."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'scripts'))
import github_workflow as github
import standards_runtime as standards


class ConnectAuthDiagnosticsTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / '.keystone').mkdir()
        (self.root / '.keystone/standards.json').write_text(json.dumps({
            'schema_version': 1, 'document_root': '00_docs', 'bundles': [{
                'id': 'common', 'path': '00_docs/standards/common', 'role': 'common',
                'entrypoint': 'key-standard.md', 'remote': 'https://github.com/example/docs',
                'branch': 'main'}]}))
        self.request = dict(task='test', approved_task='test', bundle='common', operation='login')
        self.env = {'GCM_CREDENTIAL_STORE': 'keychain', 'GIT_CONFIG_VALUE_0': 'fixture',
                    'GH_TOKEN': 'SECRET_SENTINEL'}

    def test_keychain_symptom_does_not_claim_sandbox_cause_or_leak_output(self):
        result = subprocess.CompletedProcess([], 1, 'SECRET_SENTINEL',
                                             'Keychain SecItemCopyMatching -50 SECRET_SENTINEL')
        with patch.object(subprocess, 'run', return_value=result):
            with self.assertRaises(standards.StandardsError) as caught:
                github.run(['git'], cwd=self.root, env={}, stage='credential_read')
        body = standards.envelope(error=caught.exception)
        self.assertEqual(body['diagnostics'][0]['code'], 'github_operation_failed')
        details = body['diagnostics'][0]['details']
        self.assertEqual(details['stage'], 'credential_read')
        self.assertEqual(details['exit_code'], 1)
        self.assertIn('credential_store', details['signals'])
        self.assertEqual(details['cause'], 'undetermined')
        self.assertNotIn('SECRET_SENTINEL', json.dumps(body))

    def test_missing_gcm_subcommand_is_not_an_authentication_failure(self):
        failure=subprocess.CompletedProcess([],1,'SECRET_SENTINEL',
            "git: 'credential-manager' is not a git command. See 'git --help'.")
        with patch.object(subprocess,'run',return_value=failure):
            with self.assertRaises(standards.StandardsError) as caught:
                github.run(['git','credential-manager','--version'],cwd=self.root,env={},
                           stage='tool_gcm')
        diagnostic=standards.envelope(error=caught.exception)['diagnostics'][0]
        self.assertEqual(diagnostic['code'],'github_operation_failed')
        self.assertEqual(diagnostic['details']['failure_kind'],'not_found')
        self.assertNotIn('SECRET_SENTINEL',json.dumps(diagnostic))

    def test_unknown_gcm_failure_is_not_assumed_to_be_missing_or_sandboxed(self):
        for text in ['failed with code 1', 'Keychain error -50', 'operation not permitted']:
            error=standards.execution_error('github_operation_failed','tool_gcm',
                                           returncode=1,stderr=text)
            self.assertEqual(error.details['failure_kind'],'command_failed')
            self.assertEqual(error.details['cause'],'undetermined')

    def test_missing_subcommand_pattern_is_scoped_to_gcm_tool_probe(self):
        error=standards.execution_error('github_operation_failed','github_api',returncode=1,
            stderr="git: 'credential-manager' is not a git command.")
        self.assertEqual(error.details['failure_kind'],'command_failed')

    def test_tool_absence_timeout_and_permission_denial_are_distinct(self):
        cases = [(FileNotFoundError(2, 'SECRET_SENTINEL'), 'not_found'),
                 (PermissionError(13, 'SECRET_SENTINEL'), 'permission_denied'),
                 (subprocess.TimeoutExpired('SECRET_SENTINEL', 1), 'timed_out')]
        for error, kind in cases:
            with self.subTest(kind=kind), patch.object(subprocess, 'run', side_effect=error):
                with self.assertRaises(standards.StandardsError) as caught:
                    github.run(['gh'], cwd=self.root, env={}, stage='tool_check')
                result = standards.envelope(error=caught.exception)
                self.assertEqual(result['diagnostics'][0]['details']['failure_kind'], kind)
                self.assertNotIn('SECRET_SENTINEL', json.dumps(result))

    def test_git_failure_preserves_safe_diagnostics(self):
        result = subprocess.CompletedProcess([], 128, b'SECRET_SENTINEL',
                                             b'Could not resolve host: SECRET_SENTINEL')
        with patch.object(subprocess, 'run', return_value=result):
            with self.assertRaises(standards.StandardsError) as caught:
                standards.git(self.root, ['fetch', 'origin'])
        details = caught.exception.details
        self.assertEqual(str(caught.exception), 'git_failed')
        self.assertIn('network', details['signals'])
        self.assertNotIn('SECRET_SENTINEL', json.dumps(details))

    def test_old_envelope_is_unchanged_without_details(self):
        self.assertEqual(standards.envelope(error='old_code')['diagnostics'],
                         [{'code': 'old_code', 'severity': 'error'}])

    def test_login_reads_saved_credential_in_new_noninteractive_process(self):
        fresh = dict(self.env, GH_TOKEN='FRESH_SECRET')
        with patch.object(github, 'check_tools'), \
                patch.object(github, 'credential', side_effect=[self.env, fresh]) as auth, \
                patch.object(github, 'gh_json', return_value={'login': 'fixture'}) as api:
            result = github.execute(self.root, self.request)
        self.assertEqual(auth.call_count, 2)
        self.assertTrue(auth.call_args_list[0].kwargs['interactive'])
        self.assertFalse(auth.call_args_list[1].kwargs['interactive'])
        self.assertEqual(auth.call_args_list[1].kwargs['account'], 'fixture')
        self.assertEqual(api.call_args.args[2]['GH_TOKEN'], 'FRESH_SECRET')
        self.assertTrue(result['credential_reuse_verified'])
        self.assertEqual(result['git_transport'], 'not_checked')
        self.assertNotIn('SECRET', json.dumps(result))

    def test_failed_reuse_never_reports_login_success(self):
        with patch.object(github, 'check_tools'), \
                patch.object(github, 'credential', side_effect=[self.env,
                             standards.StandardsError('github_operation_failed')]) as auth, \
                patch.object(github, 'gh_json') as api:
            with self.assertRaises(standards.StandardsError):
                github.execute(self.root, self.request)
            self.assertEqual(auth.call_count, 2)
            api.assert_not_called()

    def test_auth_check_is_noninteractive_and_works_before_clone(self):
        with patch.object(github, 'check_tools'), \
                patch.object(github, 'credential', return_value=self.env) as auth, \
                patch.object(github, 'gh_json', return_value={'login': 'fixture'}):
            result = github.execute(self.root, dict(self.request, operation='auth-check'))
            self.assertEqual(result['status'], 'authenticated')
            self.assertFalse(auth.call_args.kwargs['interactive'])
            self.assertEqual(auth.call_count, 1)
        self.assertFalse((self.root / '00_docs').exists())

    def test_api_account_mismatch_does_not_pass(self):
        with patch.object(github, 'check_tools'), \
                patch.object(github, 'credential', return_value=self.env), \
                patch.object(github, 'gh_json', return_value={'login': 'another'}):
            with self.assertRaisesRegex(standards.StandardsError, 'account_mismatch'):
                github.execute(self.root, dict(self.request, operation='auth-check'))

    def test_tool_check_does_not_touch_credentials_or_return_tool_output(self):
        with patch.object(github, 'run', return_value='SECRET_SENTINEL') as run:
            result = github.check_tools(self.root, {})
            self.assertIsNone(result)
            self.assertEqual([c.args[0] for c in run.call_args_list],
                             [['git', '--version'], ['git', 'credential-manager', '--version'],
                              ['gh', '--version']])


if __name__ == '__main__':
    unittest.main()
