import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest

from project_harness.cli import main
from project_harness.context import context
from project_harness.source import preview
from project_harness.tasks import apply_task, template


class ExcerptTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.source = self.root / 'flow.js'
        self.source.write_bytes('const label = "thẻ";\r\nlock();\r\nreveal();\r\ncleanup();\r\n'.encode())
        self.spec = template('audit', 'Audit locking')
        self.spec.update(mode='audit', acceptance=['No duplicate draw'], modules=['verification'])
        self.selection = preview(self.root, 'flow.js', 2, 3, 'Lock and reveal order')['selection']
        self.spec['read_ranges'] = [self.selection]

    def test_exact_lines_receipts_budget_and_new_session(self):
        apply_task(self.root, self.spec, [])
        key = 'flow.js#L2-L3'
        saved = json.loads((self.root / '.harness/tasks/audit.json').read_text(encoding='utf-8'))
        self.assertEqual(saved['schema'], 2)
        self.assertEqual(saved['read_ranges'], [self.selection])
        first = context(self.root, 'one', 60000)
        part = next(x for x in first['files'] if x['key'] == key)
        self.assertEqual(part['text'], 'lock();\r\nreveal();\r\n')
        self.assertTrue(part['partial'])
        self.assertEqual(part['source'], self.selection)
        again = context(self.root, 'one', 60000, [x['receipt'] for x in first['files']])
        self.assertEqual(again['content_bytes_emitted'], 0)
        self.assertIn(key, [x['key'] for x in context(self.root, 'fresh', 60000)['files']])
        only = context(self.root, 'slice', 256, only=[key])
        self.assertEqual(len(only['files']), 1)
        self.assertEqual(only['content_bytes_emitted'], len(part['text'].encode()))
        self.source.write_text('x'*500+'\n', encoding='utf-8')
        self.spec['read_ranges'] = [preview(self.root, 'flow.js', 1, 1, 'Large line')['selection']]
        apply_task(self.root, self.spec, [])
        deferred = context(self.root, 'budget', 256, only=['flow.js#L1-L1'])
        self.assertTrue(deferred['deferred'])
        self.assertFalse(deferred['files'])
        self.assertFalse(deferred['unchanged_acknowledged'])

    def test_outside_edit_or_line_shift_blocks_even_acknowledged_excerpt(self):
        apply_task(self.root, self.spec, [])
        first = context(self.root, 'one', 60000)
        context(self.root, 'one', 60000, [x['receipt'] for x in first['files']])
        ledger = (self.root / '.harness/local/sessions/one.json').read_bytes()
        # Change outside selected lines: old receipts must not hide changed dependencies.
        self.source.write_bytes(self.source.read_bytes()+b'newDependency();\n')
        with self.assertRaisesRegex(ValueError, 'Source changed'):
            context(self.root, 'one', 60000)
        self.assertEqual((self.root / '.harness/local/sessions/one.json').read_bytes(), ledger)
        self.source.write_bytes(b'// inserted\n'+self.source.read_bytes())
        with self.assertRaisesRegex(ValueError, 'Source changed'):
            context(self.root, 'shift', 60000)
        self.spec['read_ranges'] = [preview(self.root, 'flow.js', 3, 4, 'Reviewed shifted lines')['selection']]
        apply_task(self.root, self.spec, [])
        self.assertIn('flow.js#L3-L4', [x['key'] for x in context(self.root, 'one', 60000)['files']])

    def test_bad_ranges_write_nothing(self):
        for change in [{'start': 0}, {'start': True}, {'end': 1}, {'end': 99},
                       {'sha256': 'a'*64}, {'reason': ''}, {'path': '../escape'},
                       {'path': '.env'}, {'path': 'AGENTS.md'}, {'path': '.harness/router.md'}]:
            with self.subTest(change=change):
                self.spec['read_ranges'] = [{**self.selection, **change}]
                with self.assertRaises((ValueError, OSError)):
                    apply_task(self.root, self.spec, [])
                self.assertFalse((self.root / '.harness/manifest.json').exists())

    def test_overlap_and_full_file_duplicate_rejected(self):
        self.spec['read_ranges'] = [self.selection, self.selection]
        with self.assertRaisesRegex(ValueError, 'overlap'):
            apply_task(self.root, self.spec, [])
        self.spec['read_ranges'] = [self.selection]
        self.spec['read_files'] = ['flow.js']
        with self.assertRaisesRegex(ValueError, 'both'):
            apply_task(self.root, self.spec, [])

    def test_multiple_ranges_grouped_with_visible_boundaries(self):
        self.spec['read_ranges'] = [preview(self.root, 'flow.js', n, n, 'Check boundary')['selection'] for n in (4, 1)]
        apply_task(self.root, self.spec, [])
        result = context(self.root, 'grouped', 60000, only=['flow.js#L1-L1,L4-L4'])
        part = result['files'][0]
        self.assertEqual(len(result['files']), 1)
        self.assertIn('--- lines 1-1 ---', part['text'])
        self.assertIn('--- lines 4-4 ---', part['text'])
        self.assertNotIn('lock();', part['text'])
        self.assertEqual([r['start'] for r in part['source']['ranges']], [1, 4])
        self.assertEqual(result['content_bytes_emitted'], len(part['text'].encode()))

    def test_cli_preview_and_stale_context_exit_code(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            self.assertEqual(main(['--project', str(self.root), 'excerpt', 'flow.js', '--start', '1', '--end', '1', '--reason', 'Label']), 0)
        self.assertIn('thẻ', json.loads(output.getvalue())['text'])
        apply_task(self.root, self.spec, [])
        self.source.write_text('changed', encoding='utf-8')
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(main(['--project', str(self.root), 'context', '--session', 'stale']), 2)

    def test_batch_pin_avoids_source_output_and_does_not_refresh_existing_pins(self):
        plan = self.root / 'plan.json'
        args = ['--project', str(self.root), 'apply-task', str(plan), '--pin-ranges']
        self.spec['read_ranges'] = [{k: v for k, v in self.selection.items() if k != 'sha256'}]
        plan.write_text(json.dumps(self.spec), encoding='utf-8')
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            self.assertEqual(main(args), 0)
        self.assertNotIn('reveal();', output.getvalue())
        saved = self.root / '.harness/tasks/audit.json'
        raw = saved.read_bytes()
        self.assertEqual(json.loads(raw)['read_ranges'], [self.selection])
        self.source.write_bytes(self.source.read_bytes() + b'// changed\n')
        plan.write_bytes(raw)
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(main(args), 2)
        self.assertEqual(saved.read_bytes(), raw)

    def test_apply_with_session_returns_pinned_context_and_actionable_validation(self):
        plan = self.root / 'plan.json'
        self.spec['read_ranges'] = [{k: v for k, v in self.selection.items() if k != 'sha256'}]
        args = ['--project', str(self.root), 'apply-task', str(plan), '--pin-ranges', '--session', 'combined']
        self.spec['tools'] = [{'name': 'browser', 'kind': 'local', 'reason': 'Test reveal'}]
        plan.write_text(json.dumps(self.spec), encoding='utf-8')
        error = io.StringIO()
        with contextlib.redirect_stderr(error):
            self.assertEqual(main(args), 2)
        self.assertIn('tools[0].kind must be cli, plugin, or mcp', error.getvalue())
        self.assertFalse((self.root / '.harness/manifest.json').exists())
        self.spec['tools'][0]['kind'] = 'cli'
        plan.write_text(json.dumps(self.spec), encoding='utf-8')
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(main([*args, '--budget', '1']), 2)
        self.assertFalse((self.root / '.harness/manifest.json').exists())
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            self.assertEqual(main(args), 0)
        first = json.loads(output.getvalue())
        part = next(x for x in first['files'] if x['key'] == 'flow.js#L2-L3')
        self.assertEqual(part['text'], 'lock();\r\nreveal();\r\n')
        self.assertEqual(context(self.root, 'combined', 18000, [part['receipt']], only=[part['key']])['content_bytes_emitted'], 0)


if __name__ == '__main__':
    unittest.main()
