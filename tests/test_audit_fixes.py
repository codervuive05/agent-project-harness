import contextlib
import io
import json
from pathlib import Path
import sys
import tempfile
import time
import unittest
from unittest.mock import patch

from project_harness.artifacts import handoff, scaffold
from project_harness.checks import run_checks
from project_harness.cli import main
from project_harness.context import context
from project_harness.storage import atomic, encode
from project_harness.tasks import apply_task, template


class AuditFixTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.spec = template('repair', 'Repair the harness')
        self.spec.update(mode='fix', acceptance=['Existing data survives', 'Timeout stops children'])

    def manual_skill(self):
        path = self.root / 'library/manual/SKILL.md'
        path.parent.mkdir(parents=True)
        path.write_text('---\nname: manual\ndescription: Manual\ndisable-model-invocation: true\n---\nRead carefully.', encoding='utf-8')
        self.spec['skills'] = [{'name': 'manual', 'role': 'lead', 'reason': 'Preserve chosen workflow', 'path': str(path)}]
        return self.spec['skills'][0]

    def test_explicit_invocation_requires_actual_boolean_true(self):
        skill = self.manual_skill()
        for value in ('false', 'true', 1, 0, None, [], {}, False):
            with self.subTest(value=value):
                skill['explicit_invocation'] = value
                with self.assertRaises(ValueError):
                    apply_task(self.root, self.spec, [])
                self.assertFalse((self.root / '.harness/manifest.json').exists())
        skill['explicit_invocation'] = True
        apply_task(self.root, self.spec, [])

    def test_roles_survive_small_budget_ack_and_new_chat(self):
        skill = self.manual_skill()
        skill['explicit_invocation'] = True
        self.spec['tools'] = [{'name': 'browser', 'kind': 'mcp', 'reason': 'Verify actual interaction'}]
        apply_task(self.root, self.spec, [])
        first = context(self.root, 'chat-a', 200000)
        ack = [x['receipt'] for x in first['files']]
        for result in (first, context(self.root, 'chat-a', 256, ack), context(self.root, 'chat-b', 256)):
            self.assertEqual(result['skill_roles'], [{'name': 'manual', 'role': 'lead', 'reason': skill['reason']}])
            self.assertEqual(result['required_tools'], self.spec['tools'])
        prompt = (self.root / '.harness/tasks/repair.md').read_text(encoding='utf-8')
        self.assertIn('lead: `manual`', prompt)
        self.assertIn(skill['reason'], prompt)

    def command(self, code):
        return {'id': 'checks', 'checks': [{'name': 'probe', 'argv': [sys.executable, '-c', code]}]}

    def test_bad_report_destination_prevents_execution(self):
        local = self.root / '.harness/local'
        local.mkdir(parents=True)
        (local / 'checks').write_text('User data')
        spec = self.command("from pathlib import Path; Path('ran').touch()")
        with self.assertRaises(OSError):
            run_checks(self.root, spec, True)
        self.assertFalse((self.root / 'ran').exists())
        self.assertEqual((local / 'checks').read_text(), 'User data')

    def test_final_save_failure_reports_executed_outcomes(self):
        calls = []
        def fail_second(path, payload):
            calls.append(path)
            if len(calls) == 2:
                raise PermissionError('fixture')
            atomic(path, payload)
        with patch('project_harness.checks.atomic', side_effect=fail_second):
            with self.assertRaisesRegex(ValueError, 'Commands already executed.*final report'):
                run_checks(self.root, self.command("from pathlib import Path; Path('ran').touch()"), True)
        self.assertTrue((self.root / 'ran').exists())
        self.assertEqual(json.loads(calls[0].read_text())['status'], 'running')

    def test_timeout_stops_descendants(self):
        child = "from pathlib import Path; import time; Path('started').touch(); time.sleep(2); Path('escaped').touch()"
        parent = f"import subprocess,sys,time; subprocess.Popen([sys.executable,'-c',{child!r}]); time.sleep(10)"
        spec = self.command(parent)
        spec['checks'][0]['timeout'] = 1
        result = run_checks(self.root, spec, True)
        self.assertEqual(result['results'][0]['status'], 'timeout')
        self.assertTrue((self.root / 'started').exists(), 'Fixture child must actually start')
        time.sleep(1.4)
        self.assertFalse((self.root / 'escaped').exists())
        self.assertFalse(result['passed'])

    def test_successful_parent_does_not_leave_background_child(self):
        child = "from pathlib import Path; import time; Path('started').touch(); time.sleep(1); Path('escaped').touch()"
        parent = (f"import subprocess,sys,time; from pathlib import Path; subprocess.Popen([sys.executable,'-c',{child!r}]); "
                  "\nwhile not Path('started').exists(): time.sleep(.01)")
        result = run_checks(self.root, self.command(parent), True)
        self.assertTrue(result['passed'])
        time.sleep(1.3)
        self.assertFalse((self.root / 'escaped').exists())

    def test_preview_is_read_only_and_failure_exit_is_preserved(self):
        spec = self.command('import sys; sys.exit(7)')
        self.assertIn('preview', run_checks(self.root, spec, False))
        self.assertFalse((self.root / '.harness').exists())
        result = run_checks(self.root, spec, True)
        self.assertEqual(result['results'][0]['exit_code'], 7)
        self.assertFalse(result['passed'])

    def test_missing_executable_remains_an_error_not_a_failed_test(self):
        result = run_checks(self.root, {'id': 'missing', 'checks': [
            {'name': 'missing', 'argv': [str(self.root / 'nonexistent-executable')]}]}, True)
        self.assertEqual(result['results'][0]['status'], 'error')
        self.assertFalse(result['passed'])

    def test_scaffolds_are_opt_in_preserve_data_and_mark_stale_evidence(self):
        apply_task(self.root, self.spec, [])
        self.assertFalse((self.root / '.harness/assets.json').exists())
        self.assertIsNone(handoff(self.root)['evidence'])
        scaffold(self.root, 'evidence')
        evidence = self.root / '.harness/evidence/repair.json'
        data = json.loads(evidence.read_text())
        self.assertEqual([x['criterion'] for x in data['criteria']], self.spec['acceptance'])
        self.assertTrue(all(x['status'] == 'Not run' for x in data['criteria']))
        data['criteria'][0]['actual'] = 'User observation'
        evidence.write_bytes(encode(data))
        before = evidence.read_bytes()
        self.assertTrue(scaffold(self.root, 'evidence')['preserved'])
        self.assertEqual(evidence.read_bytes(), before)
        self.assertTrue(handoff(self.root)['evidence_matches_task'])
        self.spec['acceptance'].append('New criterion')
        apply_task(self.root, self.spec, [])
        self.assertFalse(handoff(self.root)['evidence_matches_task'])
        self.assertEqual(evidence.read_bytes(), before)
        scaffold(self.root, 'game')
        design = self.root / '.harness/game-design.md'
        design.write_text('Approved design')
        self.assertEqual(len(scaffold(self.root, 'game')['preserved']), 2)
        self.assertEqual(design.read_text(), 'Approved design')
        self.assertNotIn('.harness/assets.json', [x['key'] for x in context(self.root, 'chat', 200000)['files']])

    def test_scaffold_preflights_all_paths_and_handoff_cli_is_read_only(self):
        apply_task(self.root, self.spec, [])
        (self.root / '.harness/assets.json').mkdir()
        with self.assertRaises(ValueError):
            scaffold(self.root, 'game')
        self.assertFalse((self.root / '.harness/game-design.md').exists())
        with contextlib.redirect_stdout(io.StringIO()) as output:
            self.assertEqual(main(['--project', str(self.root), 'handoff']), 0)
        self.assertEqual(json.loads(output.getvalue())['task'], 'repair')
        self.assertFalse((self.root / '.harness/evidence').exists())


if __name__ == '__main__':
    unittest.main()
