# keystone: id=key.test.connected-standards-integration kind=output_artifact artifact_kind=test locator.symbol=ConnectedStandardsIntegrationTest produced_from=key.work.r029-d.integration-verification.order verifies=key.runtime.standards-runtime key.runtime.github-workflow key.runtime.connected-standards
"""macOS CLI integration with real local Git and fake GitHub/GCM responses.

No external network, credential-store writes, browser or global Git configuration.
"""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
REAL_GIT = shutil.which('git')

GIT_SHIM = r'''
import json, os, subprocess, sys
from pathlib import Path
state=json.loads(Path(os.environ['KST_SERVER']).read_text())
args=sys.argv[1:]
if 'credential-manager' in args:
    if os.environ.get('GCM_CREDENTIAL_STORE') != 'keychain': sys.exit(11)
    if os.environ.get('GCM_GITHUB_AUTHMODES') != 'browser': sys.exit(12)
    if os.environ.get('GCM_TRACE_SECRETS') != '0': sys.exit(13)
    if args[-1]=='--version': print('fixture GCM');sys.exit(0)
    if args[-1]=='get' and os.environ.get('KST_FAIL_KEYCHAIN'):
        print('Keychain SecItemCopyMatching -50 FAKE_SECRET_SENTINEL',file=sys.stderr);sys.exit(9)
    if args[-1] in {'get','store'}:
        with open(os.environ['KST_SERVER']+'.auth', 'a') as log:
            log.write(json.dumps({'pid':os.getpid(),'operation':args[-1],
                'interactive':os.environ.get('GCM_INTERACTIVE')})+'\n')
    if args[-1]=='get': print('username=fixture\npassword=FAKE_SECRET_SENTINEL')
    elif args[-1]=='store': sys.stdin.read()
    sys.exit(0)
extra=['-c','gc.auto=0','-c','maintenance.auto=false']
if not ('remote' in args and 'get-url' in args):
    extra+=['-c','protocol.file.allow=always','-c',
            'url.'+Path(state['bare']).as_uri()+'.insteadOf=https://github.com/example/standards.git']
sys.exit(subprocess.call([os.environ['KST_REAL_GIT'],*extra,*args]))
'''

GH_SHIM = r'''
import json,os,subprocess,sys
from pathlib import Path
if sys.argv[1:]==['--version']: print('fixture gh');sys.exit(0)
if os.environ.get('GH_TOKEN')!='FAKE_SECRET_SENTINEL': sys.exit(21)
p=Path(os.environ['KST_SERVER']); state=json.loads(p.read_text()); args=sys.argv[1:]
def option(name): return args[args.index(name)+1]
def rev(branch):
    return subprocess.check_output([os.environ['KST_REAL_GIT'],'--git-dir',state['bare'],
        'rev-parse','refs/heads/'+branch],text=True).strip()
if args[:2]==['api','user']:
    print(json.dumps({'login':'fixture'})); sys.exit(0)
if args[0]=='api' and 'api_responses' in state:
    paged=args[1]=='--paginate'
    endpoint=args[2] if paged else args[1]
    if endpoint not in state['api_responses']: sys.exit(27)
    data=state['api_responses'][endpoint]
    if paged:
        for row in data: print(json.dumps(row))
    else:
        print(json.dumps(data))
    sys.exit(0)
if args[:2]==['api','--paginate']:
    if '--slurp' in args and '--jq' in args: sys.exit(1)
    if state.get('pr_api_unavailable'): sys.exit(27)
    if '/files?' in args[2]:
        print(json.dumps({'filename':'key-standard.md'}))
    elif not state.get('no_open_prs'):
        print(json.dumps({'number':1,'head':rev('main')}))
    sys.exit(0)
pr=state.get('pr')
if args[:2]==['pr','list']:
    print(json.dumps([{'number':1,'url':'https://github.com/example/standards/pull/1'}]
        if pr and pr['state']=='OPEN' else []));sys.exit(0)
if args[:2]==['pr','create']:
    state['pr']={'number':1,'state':'OPEN','headRefName':option('--head'),'baseRefName':option('--base')}
    p.write_text(json.dumps(state));print('https://github.com/example/standards/pull/1');sys.exit(0)
if not pr: sys.exit(22)
if args[:2]==['pr','view']:
    print(json.dumps(dict(pr,headRefOid=rev(pr['headRefName']),baseRefOid=rev(pr['baseRefName']),
        mergeable=state.get('mergeable','MERGEABLE'),url='https://github.com/example/standards/pull/1')))
    sys.exit(0)
if args[:2]==['pr','merge']:
    if '--admin' in args or '--delete-branch' in args: sys.exit(23)
    if not state['checks_pass']: print('policy denied FAKE_SECRET_SENTINEL',file=sys.stderr);sys.exit(24)
    if option('--match-head-commit')!=rev(pr['headRefName']): sys.exit(25)
    subprocess.check_call([os.environ['KST_REAL_GIT'],'--git-dir',state['bare'],
        'update-ref','refs/heads/'+pr['baseRefName'],rev(pr['headRefName']),rev(pr['baseRefName'])])
    state['pr']['state']='MERGED';p.write_text(json.dumps(state));sys.exit(0)
sys.exit(26)
'''


@unittest.skipUnless(sys.platform == 'darwin', 'POSIX/macOS local transport fixture; not live OS auth')
class ConnectedStandardsIntegrationTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.env = dict(os.environ)
        self.env.update(GIT_CONFIG_COUNT='2', GIT_CONFIG_KEY_0='gc.auto', GIT_CONFIG_VALUE_0='0',
                        GIT_CONFIG_KEY_1='maintenance.auto', GIT_CONFIG_VALUE_1='false')
        self.bin = self.root/'bin'; self.bin.mkdir()
        for name,body in [('git',GIT_SHIM),('gh',GH_SHIM)]:
            p=self.bin/name;p.write_text('#!'+sys.executable+'\n'+body);p.chmod(0o755)
        self.server=self.root/'server.json'
        self.bare=self.root/'standards.git'
        self.env.update(PATH=str(self.bin)+os.pathsep+self.env['PATH'],KST_REAL_GIT=REAL_GIT,
                        KST_SERVER=str(self.server))
        self.seed=self.root/'seed';self.initialize(self.seed)
        (self.seed/'key-standard.md').write_text(self.standard())
        (self.seed/'nested').mkdir();(self.seed/'nested/key-extra.md').write_text(self.standard('extra'))
        (self.seed/'works/r777').mkdir(parents=True)
        (self.seed/'works/r777/00_key-index.md').write_text('---\ndoc_type: work_round\nround_status: planned\n---\n# Foreign work\n')
        self.git(self.seed,'add','.');self.git(self.seed,'commit','-m','initial')
        self.raw(self.root,'clone','--bare',str(self.seed),str(self.bare))
        self.server.write_text(json.dumps(dict(bare=str(self.bare),checks_pass=False,pr=None)))
        self.dev=self.root/'developer';self.marketer=self.root/'marketer'
        for folder in [self.dev,self.marketer]:
            self.initialize(folder);(folder/'.keystone').mkdir();(folder/'00_docs/works').mkdir(parents=True)
            config={'schema_version':1,'document_root':'00_docs','bundles':[{
                'id':'team','path':'00_docs/standards/team','role':'project',
                'entrypoint':'key-standard.md','remote':'https://github.com/example/standards.git','branch':'main'}]}
            (folder/'.keystone/standards.json').write_text(json.dumps(config))
            (folder/'00_docs/works/00_key-index.md').write_text('# Local work index\n')
            (folder/'00_docs/key-context-map.md').write_text('# Local project context\n')
            self.git(folder,'add','.');self.git(folder,'commit','-m','setup')

    @staticmethod
    def standard(suffix='project'):
        return '---\ndoc_type: standard\napproval: {state: accepted}\nkey:\n  id: key.standard.'+suffix+'\n---\n# Standard\nOriginal rule.\n'

    def raw(self,root,*args):
        return subprocess.check_output([REAL_GIT,'-C',str(root),*args],env=self.env,stderr=subprocess.PIPE).decode().strip()

    def git(self,root,*args):
        return self.raw(root,*args)

    def initialize(self,folder):
        folder.mkdir();self.raw(folder,'init','-b','main')
        self.raw(folder,'config','user.name','Fixture');self.raw(folder,'config','user.email','fixture@example.invalid')

    def cli(self,folder,script,args,success=True):
        p=subprocess.run([sys.executable,str(ROOT/script),'--root',str(folder),*args],env=self.env,
                         capture_output=True,text=True,timeout=30)
        self.assertNotIn('FAKE_SECRET_SENTINEL',p.stdout+p.stderr)
        self.assertEqual(p.returncode,0 if success else 1,p.stdout+p.stderr)
        return json.loads(p.stdout)

    def clone(self,folder):
        return self.cli(folder,'skills/keystone-init/scripts/standards_runtime.py',
                        ['clone','--bundle','team','--approved'])

    def operation(self,folder,request,success=True):
        p=self.root/'request.json';p.write_text(json.dumps(request))
        return self.cli(folder,'scripts/github_workflow.py',['--request',str(p)],success)

    def test_login_and_auth_check_use_separate_processes_without_clone(self):
        request=dict(task='auth',approved_task='auth',bundle='team',operation='login')
        result=self.operation(self.dev,request)['data']
        self.assertTrue(result['credential_reuse_verified'])
        self.assertEqual(result['git_transport'],'not_checked')
        calls=[json.loads(line) for line in Path(str(self.server)+'.auth').read_text().splitlines()]
        self.assertEqual([c['operation'] for c in calls],['get','store','get'])
        self.assertEqual([c['interactive'] for c in calls],['true','true','false'])
        self.assertEqual(len({c['pid'] for c in calls}),3)
        request['operation']='auth-check'
        self.assertEqual(self.operation(self.dev,request)['data']['status'],'authenticated')
        calls=[json.loads(line) for line in Path(str(self.server)+'.auth').read_text().splitlines()]
        self.assertEqual(len(calls),4)
        self.assertEqual(calls[-1]['operation'],'get')
        self.assertEqual(calls[-1]['interactive'],'false')
        self.assertFalse((self.dev/'00_docs/standards/team').exists())

    def test_pre_edit_check_distinguishes_open_pr_and_unavailable_api(self):
        self.clone(self.dev)
        args = ['check', '--bundle', 'team', '--task', 'code-edit', '--source',
                'key-standard.md', '--fetch', '--open-prs']
        script = 'skills/keystone-connect/scripts/standards_runtime.py'
        observed = self.cli(self.dev, script, args)['data']
        self.assertEqual(observed['remote_changed_paths'], [])
        self.assertEqual(observed['decision'], 'review_remote')
        self.assertEqual(observed['open_prs'][0]['paths'], ['key-standard.md'])
        server = json.loads(self.server.read_text())
        previous = self.root / 'observed.json'
        previous.write_text(json.dumps(observed))
        server['no_open_prs'] = True
        self.server.write_text(json.dumps(server))
        closed = self.cli(self.dev, script, args + ['--previous', str(previous)])['data']
        self.assertTrue(closed['pr_candidates_changed'])
        self.assertEqual(closed['decision'], 'review_remote')
        server['pr_api_unavailable'] = True
        self.server.write_text(json.dumps(server))
        unknown = self.cli(self.dev, script, args + ['--previous', str(previous)])['data']
        self.assertEqual((unknown['remote_state'], unknown['pr_state']), ('checked', 'unavailable'))
        self.assertEqual(unknown['decision'], 'ask_local')
        self.assertEqual(unknown['last_checked_open_prs'], observed['open_prs'])
        previous.write_text(json.dumps(unknown))
        server['pr_api_unavailable'] = False
        self.server.write_text(json.dumps(server))
        recovered = self.cli(self.dev, script, args + ['--previous', str(previous)])['data']
        self.assertEqual(recovered['decision'], 'review_remote')
        self.assertEqual(recovered['departed_prs'], [
            {key: pr[key] for key in ('repository', 'base', 'number')} for pr in observed['open_prs']])

    def test_check_reads_only_prs_on_the_connection_route(self):
        registry_file = '.keystone/standards.json'
        target_file = 'key-standard.md'
        root_registry = json.loads((self.dev / registry_file).read_text())
        leaf = root_registry['bundles'][0]
        internal = dict(id='product', path='00_docs/standards/product', role='project',
                        entrypoint=target_file)
        local_source = internal['path'] + '/' + target_file
        (self.dev / local_source).parent.mkdir(parents=True)
        (self.dev / local_source).write_text(self.standard('local'))
        parent = dict(leaf, id='a', path='00_docs/standards/a',
                      remote='https://github.com/example/parent.git')
        def registry(*bundles):
            return dict(root_registry, bundles=list(bundles))

        parent_repo = self.dev / parent['path']
        parent_repo.parent.mkdir(parents=True, exist_ok=True)
        self.initialize(parent_repo)
        self.git(parent_repo, 'remote', 'add', 'origin', parent['remote'])
        (parent_repo / registry_file).parent.mkdir()
        (parent_repo / registry_file).write_text(json.dumps(registry(leaf, internal)))
        (parent_repo / target_file).write_text(self.standard('parent'))
        self.git(parent_repo, 'add', '.')
        self.git(parent_repo, 'commit', '-m', 'parent registry')
        self.clone(parent_repo)
        (self.dev / registry_file).write_text(json.dumps(registry(parent, internal)))
        self.git(self.dev, 'remote', 'add', 'origin', 'https://github.com/example/consumer.git')
        self.git(self.dev, 'switch', '-c', 'feature')

        base, fork, relevant, unrelated = (str(i) * 40 for i in range(1, 5))
        consumer = 'repos/example/consumer'
        owner = 'repos/example/parent'
        list_prs = '/pulls?base=main&state=open&per_page=100'
        contents = '/contents/' + registry_file + '?ref='
        changed_registry = [dict(filename=registry_file)]
        responses = {
            consumer: dict(default_branch='main'),
            consumer + list_prs: [dict(number=n, base=base, head=relevant) for n in (52, 53)],
            consumer + '/pulls/52/files?per_page=100': [dict(filename=local_source)],
            consumer + '/pulls/53/files?per_page=100': [dict(filename='other.md')],
            owner + list_prs: [dict(number=41, base=base, head=relevant),
                               dict(number=42, base=base, head=unrelated)],
            owner + '/pulls/41/files?per_page=100': changed_registry,
            owner + '/pulls/42/files?per_page=100': changed_registry,
            owner + '/compare/' + base + '...' + relevant + '?per_page=1': dict(sha=fork),
            owner + '/compare/' + base + '...' + unrelated + '?per_page=1': dict(sha=fork),
            owner + contents + fork: registry(leaf, internal),
            owner + contents + relevant: registry(dict(leaf, branch='release'), internal),
            owner + contents + unrelated: registry(leaf, dict(internal, role='common')),
            'repos/example/standards' + list_prs: [],
        }
        server = json.loads(self.server.read_text())
        def check(identity, source):
            self.server.write_text(json.dumps(dict(server, api_responses=responses)))
            args = ['check', '--bundle', identity, '--task', 'edit', '--source', source,
                    '--fetch', '--open-prs']
            return self.cli(self.dev, 'skills/keystone-connect/scripts/standards_runtime.py',
                            args)['data']

        def candidates(result):
            self.assertEqual(result.get('pr_state'), 'checked', result)
            return [(pr['repository'], pr['number']) for pr in result['open_prs']]

        with self.subTest('nested'):
            self.assertEqual(candidates(check('a/team', target_file)), [('example/parent', 41)])
        with self.subTest('internal'):
            self.assertEqual(candidates(check('product', local_source)), [('example/consumer', 52)])
        with self.subTest('incomplete registry evidence'):
            other_registry = responses.pop(owner + contents + unrelated)
            result = check('a/team', target_file)
            self.assertEqual(candidates(result), [('example/parent', 41), ('example/parent', 42)])
            self.assertTrue(result['open_prs'][1]['coverage_limited'])
            responses[owner + contents + unrelated] = other_registry

        with self.subTest('same PR number in two declaring repositories'):
            responses[consumer + list_prs].append(dict(number=41, base=base, head=relevant))
            responses[consumer + '/pulls/41/files?per_page=100'] = changed_registry
            responses[consumer + '/compare/' + base + '...' + relevant + '?per_page=1'] = dict(sha=fork)
            responses[consumer + contents + fork] = registry(parent, internal)
            responses[consumer + contents + relevant] = registry(dict(parent, branch='release'), internal)
            self.assertEqual(candidates(check('a/team', target_file)),
                             [('example/consumer', 41), ('example/parent', 41)])

        with self.subTest('failed consumer lookup preserves confirmed parent candidate'):
            del responses[consumer + list_prs]
            result = check('a/team', target_file)
            self.assertEqual((result['pr_state'], result['decision']), ('unavailable', 'ask_local'))
            self.assertEqual([(pr['repository'], pr['number']) for pr in result['open_prs']],
                             [('example/parent', 41)])

    def test_cli_keychain_failure_reports_stage_without_raw_secret(self):
        self.env['KST_FAIL_KEYCHAIN']='1'
        request=dict(task='auth',approved_task='auth',bundle='team',operation='auth-check')
        result=self.operation(self.dev,request,success=False)
        diagnostic=result['diagnostics'][0]
        self.assertEqual(diagnostic['code'],'github_operation_failed')
        self.assertEqual(diagnostic['details']['stage'],'credential_read')
        self.assertEqual(diagnostic['details']['exit_code'],9)
        self.assertEqual(diagnostic['details']['cause'],'undetermined')
        self.assertIn('credential_store',diagnostic['details']['signals'])
        self.assertFalse(Path(str(self.server)+'.auth').exists())

    def test_two_roles_clone_submit_policy_failure_merge_and_sync(self):
        self.assertEqual(self.clone(self.dev)['data'],'cloned')
        self.assertEqual(self.clone(self.marketer)['data'],'cloned')
        self.assertEqual(self.clone(self.marketer)['data'],'reused')
        dev=self.dev/'00_docs/standards/team';other=self.marketer/'00_docs/standards/team'
        initial=self.git(other,'rev-parse','HEAD')
        for parent in [self.dev,self.marketer]:
            self.git(parent,'add','.')
            self.assertEqual(self.git(parent,'ls-files','--','00_docs/standards/team'),'')
            state=self.cli(parent,'skills/keystone-reader/scripts/work_state_runtime.py',[])
            self.assertNotIn('R777',json.dumps(state.get('state',{})))
        (self.dev/'code-only.txt').write_text('developer private source')
        self.assertFalse((self.marketer/'code-only.txt').exists())
        self.git(dev,'config','user.name','Fixture');self.git(dev,'config','user.email','fixture@example.invalid')
        self.git(dev,'switch','-c','feature')
        (dev/'key-standard.md').write_text(self.standard()+'Revised rule.\n')
        self.git(dev,'add','key-standard.md');self.git(dev,'commit','-m','revise rule')
        head=self.git(dev,'rev-parse','HEAD')
        request=dict(task='work-1',approved_task='work-1',bundle='team',operation='push',
                     branch='feature',expected_head=head)
        self.assertEqual(self.operation(self.dev,request)['data']['status'],'pushed')
        body=self.root/'pr.md';body.write_text('Test rule change.')
        request.update(operation='pr-create',title='Rule update',body_file=str(body))
        self.assertEqual(self.operation(self.dev,request)['data']['status'],'created')
        self.assertEqual(self.operation(self.dev,request)['data']['status'],'reused')
        request.update(operation='merge',pr=1,method='squash',expected_base=initial)
        self.assertEqual(self.operation(self.dev,request,False)['diagnostics'][0]['code'],'github_operation_failed')
        self.assertEqual(self.raw(self.root,'--git-dir',str(self.bare),'rev-parse','main'),initial)
        state=json.loads(self.server.read_text());state['checks_pass']=True;self.server.write_text(json.dumps(state))
        self.assertEqual(self.operation(self.dev,request)['data']['status'],'merged')
        self.assertEqual(self.operation(self.dev,request)['data']['status'],'already_merged')
        report=self.cli(self.marketer,'scripts/standards_runtime.py',
            ['check','--bundle','team','--task','work-2','--source','key-standard.md','--fetch'])['data']
        self.assertEqual(report['decision'],'review_remote')
        self.assertEqual(report['head'],initial);self.assertEqual(report['remote_head'],head)
        self.assertNotIn('Revised rule.',(other/'key-standard.md').read_text())
        sync=dict(task='work-2',approved_task='work-2',bundle='team',operation='sync',branch='main',
                  expected_head=initial,expected_base=head)
        self.assertEqual(self.operation(self.marketer,sync)['data']['status'],'synced')
        self.assertIn('Revised rule.',(other/'key-standard.md').read_text())
        self.assertEqual(self.git(self.marketer,'ls-files','--','00_docs/standards/team'),'')

    def test_local_graph_namespace_cannot_read_nested_external_sources(self):
        self.clone(self.dev)
        request=self.root/'graph-request.json'
        request.write_text(json.dumps({'local':['00_docs/standards/team/nested/key-extra.md']}))
        result=self.cli(self.dev,'skills/keystone-linker/scripts/connected_standards.py',
                        ['--request',str(request)],success=False)
        self.assertEqual(result['diagnostics'][0]['code'],'source_repository_mismatch')

    def test_five_configurations_keep_writes_in_owning_git(self):
        external=dict(id='team',path='00_docs/standards/team',role='project',
            entrypoint='key-standard.md',remote='https://github.com/example/standards.git',branch='main')
        internal=dict(id='product',path='00_docs/standards/product',role='project',entrypoint='key-standard.md')
        common=dict(external,id='common',path='00_docs/standards/common',role='common')
        combinations=[[common,internal],[common,external],[external,internal],[internal],[external]]
        for number,bundles in enumerate(combinations):
            with self.subTest(configuration=number):
                parent=self.root/('configuration-'+str(number));self.initialize(parent)
                (parent/'.keystone').mkdir()
                (parent/'.keystone/standards.json').write_text(json.dumps(dict(
                    schema_version=1,document_root='00_docs',bundles=bundles)))
                for bundle in bundles:
                    if 'remote' not in bundle:
                        folder=parent/bundle['path'];folder.mkdir(parents=True)
                        (folder/'key-standard.md').write_text(self.standard())
                self.git(parent,'add','.');self.git(parent,'commit','-m','initial configuration')
                for bundle in bundles:
                    if 'remote' in bundle:
                        self.cli(parent,'scripts/standards_runtime.py',
                            ['clone','--bundle',bundle['id'],'--approved'])
                inspected=self.cli(parent,'scripts/standards_runtime.py',['inspect'])['data']
                self.assertTrue(all(b['status']=='available' for b in inspected['bundles']))
                for bundle in bundles:
                    folder=parent/bundle['path'];source=folder/'key-standard.md'
                    source.write_text(source.read_text()+'Configuration change.\n')
                    if 'remote' in bundle:
                        self.git(folder,'config','user.name','Fixture')
                        self.git(folder,'config','user.email','fixture@example.invalid')
                        self.git(folder,'add','key-standard.md');self.git(folder,'commit','-m','rule edit')
                        self.assertEqual(self.git(parent,'ls-files','--',bundle['path']),'')
                self.git(parent,'add','.')
                for bundle in bundles:
                    tracked=self.git(parent,'ls-files','--',bundle['path'])
                    self.assertEqual(bool(tracked),'remote' not in bundle)


if __name__=='__main__':unittest.main()
