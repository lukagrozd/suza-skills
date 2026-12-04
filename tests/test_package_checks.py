import copy
import importlib.util
import json
import os
import shutil
from pathlib import Path
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]

def load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / 'scripts' / (name + '.py'))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

privacy = load('check_publication')
scenarios = load('check_scenarios')


class PrivacyTests(unittest.TestCase):
    def rejects(self, text, label):
        self.assertTrue(any(kind == label for _, kind in privacy.findings(text)))

    def test_private_listening_link(self):
        self.rejects('https://sound' + 'cloud.com/artist/sets/demo/s-' + 'SYNTHETIC123', 'private SoundCloud access link')

    def test_private_query_link(self):
        self.rejects('https://sound' + 'cloud.com/artist/demo?secret_' + 'token=SYNTHETIC', 'private SoundCloud access link')

    def test_public_listening_link_allowed(self):
        self.assertEqual(privacy.findings('https://soundcloud.com/example-artist/public-mix'), [])

    def test_operational_source_link(self):
        self.rejects('https://drive.' + 'google.com/drive/folders/' + 'SYNTHETIC_FOLDER', 'private source URL')

    def test_unreviewed_contact(self):
        self.rejects('test-person' + '@' + 'not-a-real-mailbox.invalid', 'unreviewed contact address')

    def test_unlisted_company_contact_rejected(self):
        self.rejects('private-colleague' + '@' + 'progresivnasuza.com', 'unreviewed contact address')

    def test_public_and_synthetic_contacts(self):
        self.assertEqual(privacy.findings('records@progresivnasuza.com reviewer@example.invalid'), [])

    def test_message_id(self):
        self.rejects('message: ' + 'abc12345' * 2, 'private message identifier')

    def test_credential(self):
        self.rejects('access_' + 'token = "' + 'SYNTHETIC_VALUE_123456' + '"', 'credential value')

    def test_financial_amount(self):
        self.rejects('USD' + ' 123.45', 'financial amount requiring private storage')

    def test_tracked_private_directory_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertTrue(privacy.scan(Path(tmp), ['private/record.json']))

    def test_exception_is_content_bound(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); (root / 'scripts').mkdir()
            (root / 'scripts/privacy-exceptions.json').write_text(json.dumps([{'path':'public.md','sha256':'wrong','rule':'financial amount requiring private storage','reason':'reviewed'}]))
            (root / 'public.md').write_text('USD' + ' 123.45')
            errors = privacy.scan(root, ['public.md'])
            self.assertTrue(any('financial amount' in x for x in errors))
            self.assertTrue(any('stale' in x for x in errors))
            self.assertFalse(any('123.45' in x for x in errors))

    def test_staged_content_does_not_follow_working_copy(self):
        # A clean working file must not hide a secret already in the Git index.
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            # Hooks export repository-local Git variables. Keep this temporary
            # repository from staging its synthetic fixture in the real index.
            env = os.environ.copy()
            local_vars = subprocess.check_output(
                ['git', 'rev-parse', '--local-env-vars'], text=True).splitlines()
            for name in local_vars:
                env.pop(name, None)
            def git(*args):
                return subprocess.run(['git','-C',str(root),*args],check=True,capture_output=True,env=env)
            git('init','-q')
            (root/'record.md').write_text('USD'+' 123.45')
            git('add','record.md')
            (root/'record.md').write_text('clean public procedure')
            snap = root/'snapshot';snap.mkdir()
            git('checkout-index','--all','--prefix',str(snap)+'/')
            self.assertEqual(privacy.scan(root,['record.md']),[])
            self.assertTrue(privacy.scan(snap,['record.md']))


class ScenarioTests(unittest.TestCase):
    def setUp(self):
        self.data=json.loads((ROOT/'tests/scenarios.json').read_text())

    def test_catalog_valid(self):
        self.assertEqual(scenarios.validate(ROOT,self.data),[])

    def test_fixture_missing_from_case_set_rejected(self):
        self.data['cases'][0]['id']='no-fixture'
        self.assertTrue(scenarios.validate(ROOT,self.data))

    def test_duplicate_case_rejected(self):
        self.data['cases'].append(copy.deepcopy(self.data['cases'][0]))
        self.assertTrue(scenarios.validate(ROOT,self.data))

    def test_missing_skill_route_rejected(self):
        self.data['cases'][0]['skills']=['unknown-skill']
        self.assertTrue(scenarios.validate(ROOT,self.data))

    def test_missing_reference_rejected(self):
        self.data['cases'][0]['references']=['skills/missing.md']
        self.assertTrue(scenarios.validate(ROOT,self.data))

    def test_write_authority_in_fixture_rejected(self):
        self.data['cases'][0]['mode']='publish live'
        self.assertTrue(scenarios.validate(ROOT,self.data))

    def test_empty_rubric_rejected(self):
        self.data['cases'][0]['must_not']=[]
        self.assertTrue(scenarios.validate(ROOT,self.data))


class ForwardTestPreparationTests(unittest.TestCase):
    def test_subject_snapshot_hides_rubrics_and_private_records(self):
        preparer=load('prepare_forward_tests')
        with tempfile.TemporaryDirectory() as tmp:
            dest=Path(tmp)/'new-run'
            preparer.prepare(dest)
            self.assertTrue((dest/'package/AGENTS.md').is_file())
            self.assertTrue((dest/'package/skills/suza-records/SKILL.md').is_file())
            self.assertFalse((dest/'package/tests').exists())
            self.assertFalse((dest/'package/private').exists())
            self.assertFalse((dest/'package/.git').exists())
            self.assertFalse((dest/'records-expenses/scenarios.json').exists())
            fixture=json.loads((dest/'records-expenses/fixture.json').read_text())
            self.assertIsNone(fixture['payment_proof_confirmation'])
            self.assertEqual(list((dest/'records-expenses/out').iterdir()),[])
            import wave
            wav=next((dest/'records-drive/audio').glob('*.wav'))
            with wave.open(str(wav)) as audio:
                self.assertEqual(audio.getnchannels(),2)
                self.assertEqual(audio.getframerate(),44100)
            with self.assertRaises(ValueError):
                preparer.prepare(dest)


class LinkValidationTests(unittest.TestCase):
    def check_bad_document(self, value):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            shutil.copytree(ROOT/'skills',root/'skills')
            shutil.copytree(ROOT/'tests',root/'tests')
            for name in ['README.md','AGENTS.md']:
                shutil.copy2(ROOT/name,root/name)
            (root/'README.md').write_text(value)
            return subprocess.run(['python3',str(ROOT/'skills/progresivna-suza/scripts/validate_skills.py'),'--root',str(root)],capture_output=True,text=True)

    def test_readme_missing_target_fails(self):
        result=self.check_bad_document('[missing](missing-file.md)')
        self.assertNotEqual(result.returncode,0)
        self.assertIn('README.md',result.stderr)

    def test_readme_missing_anchor_fails(self):
        result=self.check_bad_document('[bad section](AGENTS.md#nonexistent-section)')
        self.assertNotEqual(result.returncode,0)
        self.assertIn('missing section',result.stderr)


if __name__=='__main__':
    unittest.main()
