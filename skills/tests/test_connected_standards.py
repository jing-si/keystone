# keystone: id=key.test.connected-standards kind=output_artifact artifact_kind=test locator.symbol=ConnectedStandardsTest produced_from=key.work.r029-c.implementation.order verifies=key.runtime.standards-runtime key.runtime.github-workflow key.runtime.connected-standards key.runtime.connected-links
"""Executable local Git and mocked authentication boundaries; no live network."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'scripts'))
sys.path.insert(1, str(ROOT / 'skills/keystone-linker/scripts'))
import standards_runtime as standards
import github_workflow as github
import connected_standards as connected


def command(root, *args):
    p = subprocess.run(['git', '-C', str(root), *args], check=True,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return p.stdout.decode().strip()


def initialize(path):
    path.mkdir(parents=True, exist_ok=True)
    command(path, 'init', '-b', 'main')
    command(path, 'config', 'user.email', 'fixture@example.invalid')
    command(path, 'config', 'user.name', 'Fixture')


def commit(path):
    command(path, 'add', '.')
    command(path, 'commit', '-m', 'fixture')


class ConnectedStandardsTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name).resolve()
        initialize(self.root)
        (self.root / '.keystone').mkdir()
        (self.root / '00_docs/standards/product').mkdir(parents=True)
        (self.root / '00_docs/standards/product/key-standard.md').write_text(self.document())
        self.internal = dict(id='product', path='00_docs/standards/product', role='project',
                             entrypoint='key-standard.md')
        self.external = dict(id='common', path='00_docs/standards/common', role='common',
                             entrypoint='key-standard.md', remote='https://github.com/example/standards.git',
                             branch='main')
        self.configure([self.internal])
        commit(self.root)

    @staticmethod
    def document():
        return ('---\ndoc_type: standard\ndocument_lifecycle: active\napproval: {state: accepted}\n'
                'key:\n  id: key.standard.project\n---\n\n# Project\n\nRules.\n')

    def configure(self, bundles):
        (self.root / '.keystone/standards.json').write_text(json.dumps(
            dict(schema_version=1, document_root='00_docs', bundles=bundles)))
        return standards.load_registry(self.root)

    def external_repo(self):
        path = self.root / self.external['path']
        initialize(path)
        command(path, 'remote', 'add', 'origin', self.external['remote'])
        (path / 'key-standard.md').write_text(self.document())
        commit(path)
        return path

    def test_five_storage_combinations(self):
        self.external_repo()
        for bundles in ([self.internal], [dict(self.external, role='project')],
                        [self.external, self.internal],
                        [dict(self.external, role='project'), self.internal]):
            r = self.configure(bundles)
            self.assertTrue(all(x['status'] == 'available' for x in standards.inspect(r)['bundles']))
        second = dict(self.external, id='team', path='00_docs/standards/team', role='project')
        path = self.root / second['path']; initialize(path)
        command(path, 'remote', 'add', 'origin', second['remote'])
        (path / 'key-standard.md').write_text(self.document()); commit(path)
        self.assertEqual(len(standards.inspect(self.configure([self.external, second]))['bundles']), 2)

    def test_unconfigured_project_remains_compatible(self):
        (self.root / '.keystone/standards.json').unlink()
        self.assertEqual(standards.load_registry(self.root).bundles, ())

    def test_recursive_clone_preserves_parent_links_and_resumes_missing_child(self):
        child = dict(self.external, id="tax", path="00_docs/standards/tax",
                     remote="https://github.com/example/tax.git")
        with tempfile.TemporaryDirectory() as temporary:
            upstream = Path(temporary)
            parent = upstream / "parent"
            leaf = upstream / "tax"
            initialize(parent)
            (parent / ".keystone").mkdir()
            (parent / ".keystone/standards.json").write_text(json.dumps({
                "schema_version": 1, "document_root": "00_docs", "bundles": [child]}))
            (parent / "key-standard.md").write_text("[Tax](00_docs/standards/tax/key-standard.md)")
            commit(parent)
            registry = self.configure([self.external])
            real_git = standards.git

            def local_transport(root, args, **kwargs):
                if "clone" in args:
                    source = parent if args[-2] == self.external["remote"] else leaf
                    args = ["-c", "url." + source.as_uri() + ".insteadOf=" + args[-2], *args]
                return real_git(root, args, **kwargs)

            with patch.object(standards, "git", side_effect=local_transport), patch.object(
                    github, "secure_environment", return_value=dict(os.environ)):
                partial = standards.connection_tree(registry, registry.bundles, clone=True)
                self.assertEqual([row["id"] for row in partial], ["common", "common/tax"])
                self.assertEqual(partial[0]["clone"], "cloned")
                self.assertEqual(partial[1]["status"], "git_failed")
                initialize(leaf)
                (leaf / "key-standard.md").write_text(self.document())
                commit(leaf)
                resumed = standards.connection_tree(registry, registry.bundles, clone=True)
            self.assertEqual([row["clone"] for row in resumed], ["reused", "cloned"])
            self.assertEqual(standards.inspect(registry)["bundles"][1]["id"], "common/tax")
            parent_clone = self.root / self.external["path"]
            child_clone = parent_clone / child["path"]
            self.assertEqual((child_clone / "key-standard.md").read_text(), self.document())
            commit(self.root)
            (child_clone / "key-standard.md").write_text("Revised tax rule")
            self.assertEqual(command(parent_clone, "status", "--porcelain"), "")
            self.assertEqual(command(self.root, "status", "--porcelain"), "")
            self.assertIn("key-standard.md", command(child_clone, "status", "--porcelain"))
            owner, bundle = standards.resolve_bundle(registry, "common/tax")
            self.assertEqual(standards.repository_path(owner, bundle), child_clone)
            view = connected.connected_readiness(self.root, {"common/tax": ["key-standard.md"]})
            self.assertEqual(view["repositories"]["common/tax"]["repository"], str(child_clone))
            with self.assertRaisesRegex(standards.StandardsError, "source_repository_mismatch"):
                connected.connected_readiness(self.root, {
                    "common": [child["path"] + "/key-standard.md"]})

    def test_cycle_is_blocked_while_sibling_mounts_are_allowed(self):
        upstream = self.external_repo()
        command(self.root, "remote", "add", "origin", "git@github.com:example/consumer.git")
        back = dict(self.external, remote="https://github.com/EXAMPLE/consumer", branch="other")
        (upstream / ".keystone").mkdir()
        (upstream / ".keystone/standards.json").write_text(json.dumps({
            "schema_version": 1, "document_root": "00_docs", "bundles": [back]}))
        alias = dict(self.external, id="alias", path="00_docs/standards/alias")
        alias_path = self.root / alias["path"]
        initialize(alias_path)
        command(alias_path, "remote", "add", "origin", alias["remote"])
        (alias_path / "key-standard.md").write_text(self.document())
        (alias_path / ".keystone").mkdir()
        (alias_path / ".keystone/standards.json").write_text(json.dumps({
            "schema_version": 1, "document_root": "00_docs", "bundles": [self.internal]}))
        scope = alias_path / self.internal["path"]
        scope.mkdir(parents=True)
        (scope / "key-standard.md").write_text(self.document())
        commit(alias_path)
        registry = self.configure([self.external, alias])
        entries = standards.inspect(registry)["bundles"]
        self.assertEqual([r["status"] for r in entries],
                         ["available", "connection_cycle", "available", "available"])
        owner, mount = standards.resolve_git_owner(registry, "alias/product")
        self.assertEqual(standards.repository_path(owner, mount), alias_path)
        self.assertEqual(mount.remote, alias["remote"])
        self.assertEqual(mount.entrypoint, self.internal["path"] + "/key-standard.md")
        self.assertFalse((upstream / back["path"]).exists())
        with self.assertRaisesRegex(standards.StandardsError, "connection_cycle"):
            standards.resolve_bundle(registry, "common/common")

    def test_open_pr_candidates_include_renames_and_incomplete_coverage(self):
        self.external_repo()
        self.configure([self.external])
        request = dict(task="work", approved_task="work", operation="pr-changes",
                       bundle="common", sources=["rules/old.md"])
        pulls = [dict(number=i, head=str(i) * 40) for i in (1, 2, 3)]
        responses = [pulls, [dict(filename="rules/new.md", previous_filename="rules/old.md")],
                     [dict(filename="unrelated.md")], [dict(filename="elsewhere")] * 3000]
        pages = ["\n".join(json.dumps(row) for row in rows) for rows in responses]
        with patch.object(github, "credential", return_value={}), patch.object(
                github, "run", side_effect=pages) as api:
            found = github.execute(self.root, request)["open_prs"]
        self.assertEqual([pr["number"] for pr in found], [1, 3])
        self.assertEqual(found[0]["paths"], ["rules/old.md"])
        self.assertTrue(found[1]["coverage_limited"])
        for call in api.call_args_list:
            args = call.args[0]
            self.assertIn("--paginate", args)
            self.assertIn("--jq", args)
            self.assertNotIn("--slurp", args)

    def test_paged_rows_rejects_partial_or_malformed_output(self):
        for output in ('{"number": 1}\ninvalid', '[]\n'):
            with self.subTest(output=output), patch.object(github, 'run', return_value=output):
                with self.assertRaisesRegex(standards.StandardsError, 'invalid_github_response'):
                    github.paged_rows(self.root, 'endpoint', '{number}', {})

    def test_invalid_paths_and_registry(self):
        for path in ['../escape', '/absolute', 'C:/drive', 'docs\\escape', '00_docs/works/bad']:
            with self.subTest(path=path), self.assertRaises(standards.StandardsError):
                self.configure([dict(self.internal, path=path)])
        for bundles in ([self.internal, self.internal],
                        [self.internal, dict(self.internal, id='other', path=self.internal['path']+'/nested')],
                        [dict(self.external, remote='https://secret@github.com/a/b')],
                        [dict(self.external, branch='--upload-pack=bad')]):
            with self.assertRaises(standards.StandardsError): self.configure(bundles)

    def test_symlinks_rejected(self):
        link = self.root / '00_docs/standards/alias'
        try: link.symlink_to(self.root, target_is_directory=True)
        except OSError: self.skipTest('symlinks unavailable')
        with self.assertRaisesRegex(standards.StandardsError, 'symlink'):
            self.configure([dict(self.internal, path='00_docs/standards/alias')])

    def test_reuse_excludes_parent_without_altering_external(self):
        path = self.external_repo(); r = self.configure([self.external]); b = r.bundles[0]
        head = command(path, 'rev-parse', 'HEAD')
        with self.assertRaisesRegex(standards.StandardsError, 'approval_required'):
            standards.prepare_clone(r, b, approved=False)
        self.assertEqual(standards.prepare_clone(r, b, approved=True), 'reused')
        first = (self.root / '.gitignore').read_bytes()
        self.assertEqual(standards.prepare_clone(r, b, approved=True), 'reused')
        self.assertEqual(first, (self.root / '.gitignore').read_bytes())
        self.assertEqual(command(path, 'rev-parse', 'HEAD'), head)
        self.assertTrue(command(self.root, 'check-ignore', b.path))
        command(self.root, 'add', '.')
        self.assertFalse(command(self.root, 'ls-files', '--', b.path))

    def test_remote_mismatch_and_existing_files_not_overwritten(self):
        path = self.external_repo(); r = self.configure([self.external])
        command(path, 'remote', 'set-url', 'origin', 'https://github.com/other/repo')
        with self.assertRaisesRegex(standards.StandardsError, 'remote_mismatch'):
            standards.prepare_clone(r, r.bundles[0], approved=True)
        self.assertFalse((self.root / '.gitignore').exists())

    def test_internal_local_changes_deletion_and_resume(self):
        r = standards.load_registry(self.root); b = r.bundles[0]
        source = self.internal['path']+'/key-standard.md'
        first = standards.snapshot(r, b, [source], task='R1/S1')
        second = standards.snapshot(r, b, [source], task='R1/S1', previous=first)
        self.assertEqual(second['decision'], 'unchanged')
        target = self.root / source; target.write_text(self.document()+'changed\n')
        changed = standards.snapshot(r, b, [source], task='R1/S1', previous=second)
        self.assertEqual(changed['reread_paths'], [source])
        target.unlink()
        deleted = standards.snapshot(r, b, [source], task='R1/S1', previous=changed)
        self.assertEqual(deleted['reread_paths'], [source]); self.assertIsNone(deleted['applied'][source])

    def test_new_unreferenced_standard_is_review_candidate(self):
        r = standards.load_registry(self.root); b = r.bundles[0]
        first = standards.snapshot(r, b, [], task='one')
        name = self.internal['path']+'/new.md'; (self.root/name).write_text('new policy')
        new = standards.snapshot(r, b, [], task='one', previous=first)
        self.assertIn(name, new['changed_paths']); self.assertEqual(new['decision'], 'review_changes')

    def test_staged_and_worktree_edits_do_not_cancel_each_other(self):
        registry = standards.load_registry(self.root)
        bundle = registry.bundles[0]
        source = bundle.path + '/key-standard.md'
        first = standards.snapshot(registry, bundle, [source], task='edit')
        path = self.root / source
        original = path.read_bytes()
        path.write_bytes(original + b'staged change\n')
        command(self.root, 'add', source)
        path.write_bytes(original)
        new = bundle.path + '/new.md'
        (self.root / new).touch()
        result = standards.snapshot(registry, bundle, [source], task='edit', previous=first)
        self.assertEqual(result['changed_paths'], sorted([source, new]))
        self.assertEqual(result['staged_paths'], [source])
        self.assertEqual(result['unstaged_paths'], [source])
        self.assertEqual(result['untracked_paths'], [new])
        self.assertEqual(result['decision'], 'review_changes')

    def test_missing_entrypoint_blocks_repeated_checks_until_restored(self):
        repo = self.external_repo()
        self.configure([self.external])
        source = 'key-standard.md'
        other = 'other.md'
        (repo / other).write_text('Selected source\n')
        command(repo, 'rm', source)
        commit(repo)
        args = [sys.executable, str(ROOT / 'scripts/standards_runtime.py'),
                '--root', str(self.root), 'check', '--bundle', 'common', '--task', 'edit',
                '--source', other, '--allow-local-task', 'edit']
        previous = self.root / 'snapshot.json'
        for attempt in range(2):
            extra = ['--previous', str(previous)] if attempt else []
            proc = subprocess.run(args + extra, capture_output=True, text=True)
            self.assertEqual(proc.returncode, 1, proc.stdout)
            result = json.loads(proc.stdout)
            self.assertEqual(result['diagnostics'][0]['code'], 'required_source_missing')
            self.assertEqual(result['data']['missing_sources'], [source])
            previous.write_text(proc.stdout)
        (repo / source).write_text(self.document())
        restored = json.loads(subprocess.check_output(args + ['--previous', str(previous)]))
        self.assertEqual(restored['status'], 'pass')

    def test_missing_explicit_source_blocks_even_with_entrypoint_present(self):
        registry = standards.load_registry(self.root)
        bundle = registry.bundles[0]
        source = bundle.path + '/missing.md'
        result = standards.snapshot(registry, bundle, [source], task='edit')
        self.assertEqual(result['decision'], 'blocked_missing_source')
        self.assertEqual(result['missing_sources'], [source])

    def test_source_history_only_on_missing_paths(self):
        registry = standards.load_registry(self.root)
        source = self.internal['path'] + '/key-standard.md'
        with patch.object(standards, 'git', wraps=standards.git) as calls:
            ok = standards.snapshot(registry, registry.bundles[0], [source], task='read')
        self.assertFalse(any('log' in call.args[1] for call in calls.call_args_list))
        self.assertNotIn('source_history', ok)
        (self.root / source).unlink()
        first = standards.snapshot(registry, registry.bundles[0], [source], task='read')
        self.assertEqual(first['source_history'][source]['change'], 'A')
        commit(self.root)
        after = standards.snapshot(registry, registry.bundles[0], [source], task='read')
        event = after['source_history'][source]
        self.assertEqual((event['change'], event['commit']), ('D', command(self.root, 'rev-parse', 'HEAD')))
        self.assertEqual(event['committed_at'], command(self.root, 'log', '-1', '--format=%cI'))

    def test_clause_move_checks_each_reference_in_worktree_and_published_bases(self):
        owner = self.external_repo()
        self.configure([self.internal, self.external])
        (self.root / '.gitignore').write_text('/' + self.external['path'] + '/\n')
        old = owner / 'old.md'
        old.write_text('<!-- key: id=key.rule -->\n# 조건\n\n규칙\n')
        guide = self.root / self.internal['path'] / 'guide.md'
        second = guide.with_name('other.md')
        for path in (guide, second):
            path.write_text('[적용 조건](../common/old.md#조건)\n')
        commit(owner)
        commit(self.root)
        def bases():
            return {name: {'base': 'main', 'revision': command(repo, 'rev-parse', 'HEAD')}
                    for name, repo in [('local', self.root), ('common', owner)]}
        def publish(observed):
            for name, repo in [('local', self.root), ('common', owner)]:
                command(repo, 'update-ref', 'refs/remotes/origin/main', observed[name]['revision'])
            return observed
        def link(path):
            return {'repository': 'local', 'path': path.relative_to(self.root).as_posix()}
        request = {'owner': {'repository': 'common', 'id': 'key.rule', 'path': 'new.md',
                             'fragment': '조건'}, 'previous': {'path': 'old.md', 'fragment': '조건'},
                   'references': [link(guide), link(second)]}
        old_bases = bases()
        old.rename(owner / 'new.md')
        for path in (guide, second):
            path.write_text('[적용 조건](../common/new.md#%EC%A1%B0%EA%B1%B4)\n')
        commit(owner)
        local = connected.verify_links(self.root, request)
        self.assertTrue(local['consistent'])
        self.assertEqual(local['view'], 'worktree')
        reviewed = dict(request, reviewed_digest=local['owner_digest'])
        self.assertTrue(connected.verify_links(self.root, reviewed)['consistent'])
        self.assertEqual(connected.verify_links(self.root, dict(reviewed, reviewed_digest='0' * 64))
                         ['issues'][0]['code'], 'reviewed_clause_changed')
        declared = dict(request, references=[dict(link(guide), referrer_id='key.guide')])
        self.assertEqual(connected.verify_links(self.root, declared)['issues'][0]['code'],
                         'declared_reference_mismatch')
        prose = guide.read_text()
        guide.write_text('<!-- key: id=key.guide refs=key.rule -->\n# 안내\n' + prose)
        self.assertTrue(connected.verify_links(self.root, declared)['consistent'])
        guide.write_text('<!-- key: id=key.guide refs=key.rule -->\n# 안내\n\n# 기타\n' + prose)
        self.assertEqual(connected.verify_links(self.root, declared)['issues'][0]['code'],
                         'reference_missing')
        guide.write_text(prose)
        partial = connected.verify_links(self.root, request, publish(bases()))
        self.assertEqual([p['code'] for p in partial['issues']], ['reference_stale'] * 2)
        commit(self.root)
        confirmed = publish(bases())
        self.assertTrue(connected.verify_links(self.root, request, confirmed)['consistent'])
        # A published clause can still link correctly while the working rule has changed.
        new = owner / 'new.md'
        agreed = new.read_bytes()
        new.write_bytes(agreed + b'Policy amendment.\n')
        req_file = self.root / 'links.json'
        req_file.write_text(json.dumps(request))
        base_file = self.root / 'bases.json'
        base_file.write_text(json.dumps(confirmed))
        args = [sys.executable, '-IB', str(ROOT / 'skills/keystone-linker/scripts/connected_standards.py'),
                '--root', str(self.root), '--links', '--request', str(req_file), '--bases', str(base_file)]
        different = subprocess.run(args, capture_output=True)
        self.assertEqual(different.returncode, 1)
        self.assertEqual(json.loads(different.stdout)['diagnostics'][0]['code'], 'clause_content_differs')
        new.write_bytes(agreed)
        self.assertEqual(json.loads(subprocess.check_output(args))['status'], 'pass')
        for malformed in (None, {}, {'local': 'HEAD'}):
            base_file.write_text(json.dumps(malformed))
            unavailable = subprocess.run(args, capture_output=True)
            self.assertEqual(unavailable.returncode, 1)
            self.assertTrue(json.loads(unavailable.stdout)['data']['worktree']['consistent'])
        with self.assertRaisesRegex(standards.StandardsError, 'base_revision_changed'):
            connected.verify_links(self.root, request, old_bases)
        self.assertFalse(connected.verify_links(self.root, request,
                         publish(dict(bases(), common=old_bases['common'])))['consistent'])
        second.write_text(guide.read_text() + '[옛 경로](../common/old.md#조건)\n')
        self.assertEqual(connected.verify_links(self.root, request)['issues'][0]['code'],
                         'reference_stale')
        for example in ('```md\n{}\n```', '설명 ``예시\n{}\n끝``', '<!-- {} -->'):
            second.write_text(example.format(guide.read_text().strip()))
            self.assertEqual(connected.verify_links(self.root, request)['issues'][0]['code'],
                             'reference_missing')
        second.write_text(guide.read_text())
        (owner / 'new.md').write_text('<!-- key: id=key.rule -->\n# 다른 절\n\n# 조건\n')
        self.assertEqual(connected.verify_links(self.root, request)['issues'][0]['code'],
                         'owner_fragment_mismatch')
        commit(owner)
        removed = command(owner, 'rev-parse', 'HEAD')
        new.write_text(new.read_text() + 'Unrelated edit.\n')
        commit(owner)
        event = connected.verify_links(self.root, request)['issues'][0]['locator_history']
        self.assertEqual((event['status'], event['commit']), ('removed', removed))
        with self.assertRaisesRegex(standards.StandardsError, 'base_revision_required'):
            connected.verify_links(self.root, request, {'common': bases()['common']})

    def test_offline_permission_is_not_transferred_to_new_task(self):
        self.external_repo(); r = self.configure([self.external]); b=r.bundles[0]
        no = standards.snapshot(r, b, ['key-standard.md'], task='one')
        self.assertEqual(no['decision'], 'ask_local')
        yes = standards.snapshot(r, b, ['key-standard.md'], task='one', allow_local_task='one')
        self.assertNotEqual(yes['decision'], 'ask_local')
        next_task = standards.snapshot(r, b, ['key-standard.md'], task='two', previous=yes,
                                       allow_local_task='one')
        self.assertEqual(next_task['decision'], 'ask_local')
        with patch.object(github, 'secure_environment', side_effect=standards.StandardsError('failed')):
            self.assertEqual(standards.snapshot(r,b,[],task='one',fetch=True)['remote_state'],'unavailable')

    def test_failed_fetch_keeps_diagnostics_and_task_local_offline_gate(self):
        self.external_repo(); r=self.configure([self.external]); b=r.bundles[0]
        actual_git=standards.git
        def scoped_git(root,args,**kwargs):
            if 'fetch' in args:
                raise standards.execution_error('git_failed','git_command',returncode=128,
                    stderr='Keychain SecItemCopyMatching -50 SECRET_SENTINEL')
            return actual_git(root,args,**kwargs)
        with patch.object(standards,'git',side_effect=scoped_git), \
                patch.object(github,'secure_environment',return_value={}):
            result=standards.snapshot(r,b,[],task='one',fetch=True)
        self.assertEqual(result['decision'],'ask_local')
        self.assertEqual(result['remote_diagnostic']['code'],'git_failed')
        self.assertIn('credential_store',result['remote_diagnostic']['details']['signals'])
        self.assertNotIn('SECRET_SENTINEL',json.dumps(result))

    def test_related_content_reads_are_bounded(self):
        r = standards.load_registry(self.root); b=r.bundles[0]
        source=self.internal['path']+'/key-standard.md'
        other=self.root/self.internal['path']/'unrelated.md'; other.write_text('large unrelated body')
        original=Path.read_bytes; reads=[]
        def read(path):
            reads.append(path); return original(path)
        with patch.object(Path, 'read_bytes', read):
            standards.snapshot(r,b,[source],task='one')
        self.assertNotIn(other, reads)
        self.assertEqual(reads,[self.root/source])

    def test_qualified_same_ids_and_external_work_exclusion(self):
        path = self.external_repo(); self.configure([self.internal,self.external])
        view = connected.connected_readiness(self.root, {
            'product':[self.internal['path']+'/key-standard.md'], 'common':['key-standard.md']})
        self.assertEqual(connected.lookup_owner(view,'key.standard.project')['status'],'ambiguous')
        self.assertEqual(connected.lookup_owner(view,'key.standard.project','common')['status'],'unique')
        (path/'works').mkdir(); (path/'works/key-work.md').write_text(self.document())
        with self.assertRaisesRegex(standards.StandardsError,'external_work_state_excluded'):
            connected.connected_readiness(self.root, {'common':['works/key-work.md']})

    def test_repeated_mounts_compare_requested_clause_before_selecting_an_owner(self):
        first = self.external_repo()
        peer = dict(self.external, id='peer', path='00_docs/standards/peer')
        self.configure([self.external, peer])
        second = self.root / peer['path']
        initialize(second)
        command(second, 'remote', 'add', 'origin', peer['remote'])
        text = '<!-- key: id=key.rule -->\n## Rule\nOriginal\n\n## Other\nUnrelated\n'
        path = 'key-standard.md'
        (first / path).write_text(text)
        (second / path).write_text(text.replace('key.rule', 'other.rule'))
        commit(second)
        request = {'common': [path], 'peer': [path]}

        def lookup(repository=''):
            view = connected.connected_readiness(self.root, request)
            return connected.lookup_owner(view, 'key.rule', repository)

        self.assertEqual(lookup()['status'], 'review_required')
        self.assertEqual(lookup('common')['status'], 'review_required')
        self.assertEqual(lookup()['replicas'][1]['status'], 'missing')
        absent = 'key.absent'
        empty = connected.connected_readiness(self.root, request, owner_id=absent)
        self.assertEqual(connected.lookup_owner(empty, absent)['status'], 'missing')
        request_file = self.root / 'sources.json'
        request_file.write_text(json.dumps(request))
        cli = [sys.executable, '-B', connected.__file__, '--root', str(self.root),
               '--request', str(request_file), '--owner', 'key.rule']
        result = subprocess.run(cli, capture_output=True, text=True)
        self.assertEqual(result.returncode, 1)
        self.assertEqual(json.loads(result.stdout)['data']['owner_lookup'], lookup())
        (second / path).write_text(text.replace('## Other', '<!-- key: id=key.other -->\n## Other')
                                   .replace('Unrelated', 'Different sibling text'))
        self.assertEqual(lookup()['status'], 'unique')
        self.assertEqual(len(lookup()['replicas']), 2)
        self.assertEqual(json.loads(subprocess.check_output(cli))['data']['schema_version'], 2)
        (second / path).write_text(text.replace('Original', 'Changed'))
        conflict = lookup()
        self.assertEqual(conflict['status'], 'review_required')
        self.assertEqual(conflict['issues'], ['different'])
        self.assertEqual(lookup('peer')['status'], 'review_required')
        (second / path).unlink()
        self.assertEqual(lookup()['replicas'][1]['status'], 'unverified')
        (second / path).write_text(text)
        (second / 'unrelated.md').write_text('# Another file\n')
        request['peer'] = ['unrelated.md']
        self.assertEqual(lookup()['replicas'][1]['status'], 'unverified')
        (second / path).rename(second / 'relocated.md')
        request['peer'] = ['relocated.md']
        self.assertEqual(lookup()['status'], 'unique')
        detached = second.rename(second.with_name('detached'))
        self.assertEqual(lookup()['replicas'][1]['status'], 'unverified')
        detached.rename(second)
        self.configure([self.external, dict(peer, branch='release')])
        self.assertEqual(lookup()['status'], 'ambiguous')
        self.assertEqual(lookup('common')['status'], 'unique')
        different_remote = 'https://github.com/example/independent.git'
        command(second, 'remote', 'set-url', 'origin', different_remote)
        self.configure([self.external, dict(peer, remote=different_remote)])
        self.assertEqual(lookup()['status'], 'ambiguous')

    def test_secure_storage_and_no_secret_trace_on_both_os(self):
        with patch.dict(os.environ, {'GCM_CREDENTIAL_STORE':'plaintext','GCM_TRACE_SECRETS':'1',
                                     'GH_DEBUG':'api','GH_TOKEN':'do-not-use'}):
            for platform, store in [('darwin','keychain'),('win32','wincredman')]:
                env=github.secure_environment(interactive=False,platform=platform)
                self.assertEqual(env['GCM_CREDENTIAL_STORE'],store)
                self.assertEqual(env['GCM_GITHUB_AUTHMODES'],'browser')
                self.assertEqual(env['GCM_TRACE_SECRETS'],'0')
                self.assertNotIn('GH_TOKEN',env); self.assertNotIn('GH_DEBUG',env)
        with self.assertRaisesRegex(standards.StandardsError,'platform_unsupported'):
            github.secure_environment(interactive=False,platform='linux')

    def test_credential_never_returned_as_report_or_in_argv(self):
        calls=[]
        def run(args, **kwargs):
            calls.append((args,kwargs)); return 'username=fixture\npassword=private-token\n'
        with patch.object(github,'run',side_effect=run), patch.object(github,'secure_environment',return_value={}):
            env=github.credential(self.root,interactive=True,account='fixture')
        self.assertEqual(env['GH_TOKEN'],'private-token')
        self.assertTrue(all('private-token' not in str(args) for args,_ in calls))
        self.assertEqual(len(calls),2); self.assertEqual(calls[1][0][-1],'store')

    def request(self):
        path=self.external_repo(); self.configure([self.external]); command(path,'switch','-c','feature')
        return dict(task='one',approved_task='one',bundle='common',operation='merge',branch='feature',
                    expected_head=command(path,'rev-parse','HEAD'),expected_base='b'*40,pr=1,method='squash')

    def test_merge_conflict_asks_before_any_write(self):
        req=self.request(); commands=[]
        pr=dict(number=1,state='OPEN',headRefName='feature',baseRefName='main',
                headRefOid=req['expected_head'],baseRefOid='b'*40,mergeable='CONFLICTING')
        with patch.object(github,'credential',return_value={}),patch.object(github,'pr_view',return_value=pr),\
             patch.object(github,'run',side_effect=lambda *a,**k:commands.append(a)):
            with self.assertRaisesRegex(standards.StandardsError,'conflict_or_unknown'):
                github.execute(self.root,req)
        self.assertEqual(commands,[])

    def test_merged_pr_resume_is_idempotent_and_partial_not_complete(self):
        req=self.request(); pr=dict(number=1,state='MERGED',headRefName='feature',baseRefName='main',headRefOid=req['expected_head'])
        with patch.object(github,'credential',return_value={}),patch.object(github,'pr_view',return_value=pr),\
             patch.object(github,'run') as run:
            done=github.execute(self.root,req); run.assert_not_called()
        self.assertEqual(done['status'],'already_merged')
        self.assertFalse(github.completion([done,dict(status='pending',bundle='local',task='one')],task='one',expected_bundles=['common','local'])['complete'])
        self.assertTrue(github.completion([done],task='one',expected_bundles=['common'])['complete'])
        self.assertFalse(github.completion([done],task='one',expected_bundles=['common','local'])['complete'])
        self.assertFalse(github.completion([done],task='two',expected_bundles=['common'])['complete'])

    def test_approval_and_changed_head_prevent_mutation(self):
        req=self.request(); req['approved_task']='another'
        with patch.object(github,'credential') as auth:
            with self.assertRaisesRegex(standards.StandardsError,'task_approval_required'):
                github.execute(self.root,req)
            auth.assert_not_called()
        req['approved_task']='one'; req['expected_head']='c'*40
        with patch.object(github,'credential',return_value={}):
            with self.assertRaisesRegex(standards.StandardsError,'head_changed'):
                github.execute(self.root,req)

    def test_fetch_keeps_remote_revision_separate_from_applied_source(self):
        path=self.external_repo(); r=self.configure([self.external]); b=r.bundles[0]
        old=command(path,'rev-parse','HEAD')
        (path/'new.md').write_text('new policy'); commit(path)
        remote=command(path,'rev-parse','HEAD'); command(path,'switch','--detach',old)
        (path/'.git/FETCH_HEAD').write_text(remote+'\n')
        original=standards.git
        def fake_git(root,args,**kwargs):
            if 'fetch' in args: return b''
            return original(root,args,**kwargs)
        with patch.object(standards,'git',side_effect=fake_git), patch.object(github,'secure_environment',return_value={}):
            result=standards.snapshot(r,b,['key-standard.md'],task='one',fetch=True)
        self.assertEqual(result['head'],old); self.assertEqual(result['remote_head'],remote)
        self.assertEqual(result['decision'],'review_remote')
        self.assertEqual(result['remote_changed_paths'],['new.md'])
        self.assertFalse((path/'new.md').exists())

    def test_failed_clone_retains_partial_files_and_retry_does_not_overwrite(self):
        r=self.configure([self.external]); b=r.bundles[0]; target=self.root/b.path
        original=standards.git
        def fail_clone(root,args,**kwargs):
            if 'clone' in args:
                target.mkdir(parents=True); (target/'partial').write_text('preserve')
                raise standards.StandardsError('git_failed')
            return original(root,args,**kwargs)
        with patch.object(standards,'git',side_effect=fail_clone),patch.object(github,'secure_environment',return_value={}):
            with self.assertRaisesRegex(standards.StandardsError,'git_failed'):
                standards.prepare_clone(r,b,approved=True)
        self.assertEqual((target/'partial').read_text(),'preserve')
        with self.assertRaises(standards.StandardsError): standards.prepare_clone(r,b,approved=True)
        self.assertEqual((target/'partial').read_text(),'preserve')

    def test_tracked_nested_repo_requires_migration(self):
        self.external_repo(); r=self.configure([self.external]); b=r.bundles[0]
        command(self.root,'add',b.path)
        with self.assertRaisesRegex(standards.StandardsError,'tracked_path_requires_migration'):
            standards.prepare_clone(r,b,approved=True)
        self.assertFalse((self.root/'.gitignore').exists())

    def test_cli_snapshot_envelope_can_be_used_for_resume(self):
        source=self.internal['path']+'/key-standard.md'
        args=[sys.executable,str(ROOT/'scripts/standards_runtime.py'),'--root',str(self.root),
              'check','--bundle','product','--task','one','--source',source]
        first=subprocess.check_output(args)
        saved=self.root/'snapshot.json'; saved.write_bytes(first)
        second=json.loads(subprocess.check_output(args+['--previous',str(saved)]))
        self.assertEqual(second['data']['decision'],'unchanged')
        # CLI and lazy adapter must share the diagnostic type, including failed remote checks.
        import shutil
        self.external_repo(); self.configure([self.external])
        with tempfile.TemporaryDirectory() as directory:
            directory=Path(directory)
            shutil.copy2(ROOT/'scripts/standards_runtime.py',directory/'standards_runtime.py')
            (directory/'github_workflow.py').write_text(
                "from standards_runtime import StandardsError\n"
                "def secure_environment(**kwargs):\n"
                "    raise StandardsError('credential_unavailable')\n")
            value=json.loads(subprocess.check_output([sys.executable,str(directory/'standards_runtime.py'),
                '--root',str(self.root),'check','--bundle','common','--task','one','--fetch']))
            self.assertEqual(value['data']['decision'],'ask_local')
            self.assertEqual(value['data']['remote_state'],'unavailable')

    def test_registry_change_invalidates_prior_applied_context(self):
        r=standards.load_registry(self.root); source=self.internal['path']+'/key-standard.md'
        old=standards.snapshot(r,r.bundles[0],[source],task='one')
        r=self.configure([dict(self.internal,role='common')])
        new=standards.snapshot(r,r.bundles[0],[source],task='one',previous=old)
        self.assertEqual(new['reread_paths'],[source])

    def test_push_url_cannot_redirect_approved_repository(self):
        req=self.request(); req['operation']='push'
        command(self.root/self.external['path'],'remote','set-url','--push','origin',
                'https://github.com/other/repository')
        with patch.object(github,'credential') as auth:
            with self.assertRaisesRegex(standards.StandardsError,'push_remote_mismatch'):
                github.execute(self.root,req)
            auth.assert_not_called()

    def test_merge_preserves_policy_and_head_guard_without_admin_bypass(self):
        req=self.request(); pr=dict(number=1,state='OPEN',headRefName='feature',baseRefName='main',
                headRefOid=req['expected_head'],baseRefOid='b'*40,mergeable='MERGEABLE')
        with patch.object(github,'credential',return_value={}), \
             patch.object(github,'pr_view',side_effect=[pr,dict(pr,state='MERGED')]), \
             patch.object(github,'run',return_value='') as run:
            result=github.execute(self.root,req)
        self.assertEqual(result['status'],'merged')
        argv=run.call_args.args[0]
        self.assertIn('--match-head-commit',argv); self.assertNotIn('--admin',argv)
        self.assertNotIn('--delete-branch',argv)

    def test_secret_error_output_is_redacted(self):
        fake=subprocess.CompletedProcess(['gh'],1,stdout='secret-token',stderr='secret-token')
        with patch.object(subprocess,'run',return_value=fake):
            with self.assertRaisesRegex(standards.StandardsError,'github_operation_failed') as error:
                github.run(['gh'],cwd=self.root,env={})
        self.assertNotIn('secret-token',str(error.exception))

    def test_unicode_and_space_paths_and_duplicate_json_rejection(self):
        path='00_docs/standards/팀 기준'
        (self.root/path).mkdir(); (self.root/path/'key-standard.md').write_text(self.document())
        r=self.configure([dict(self.internal,path=path)])
        self.assertEqual(standards.inspect(r)['bundles'][0]['status'],'available')
        with self.assertRaisesRegex(standards.StandardsError,'duplicate_json_key'):
            standards.decode_json('{"schema_version":1,"schema_version":2}')
        with self.assertRaisesRegex(standards.StandardsError,'git_metadata_path'):
            standards.safe_path(self.root,'00_docs/standards/product/.git/config')

    def test_installed_package_helpers_are_self_contained(self):
        import shutil
        for name in ['init','reader','author','coordinator','linker']:
            with tempfile.TemporaryDirectory() as folder:
                folder=Path(folder)
                for script in ['standards_runtime.py','github_workflow.py']:
                    shutil.copy2(ROOT/('skills/keystone-'+name)/'scripts'/script,folder/script)
                result=json.loads(subprocess.check_output([sys.executable,str(folder/'standards_runtime.py'),
                    '--root',str(self.root),'inspect'],cwd=folder))
                self.assertEqual(result['status'],'pass')
                subprocess.run([sys.executable,str(folder/'github_workflow.py'),'--help'],cwd=folder,
                    check=True,stdout=subprocess.PIPE)

    def test_old_merged_pr_does_not_complete_new_local_commits(self):
        req=self.request()
        pr=dict(number=1,state='MERGED',headRefName='feature',baseRefName='main',headRefOid='d'*40)
        with patch.object(github,'credential',return_value={}),patch.object(github,'pr_view',return_value=pr):
            with self.assertRaisesRegex(standards.StandardsError,'remote_changed_review_required'):
                github.execute(self.root,req)


if __name__ == '__main__': unittest.main()
