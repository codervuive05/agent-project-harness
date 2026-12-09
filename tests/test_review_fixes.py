import tempfile
import unittest
from pathlib import Path

from project_harness.catalog import metadata
from project_harness.context import context
from project_harness.tasks import apply_task, template
from project_harness.tools import observe, observations


class ReviewFixTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.spec = template('review', 'Review fixes')
        self.spec['acceptance'] = ['Respect invocation and session boundaries']

    def test_commented_invocation_flag_enforces_user_request(self):
        path = self.root / 'SKILL.md'
        for value in ('true # user only', '"true" # user only', "'true'", 'TRUE'):
            with self.subTest(value=value):
                path.write_text('---\nname: manual\ndescription: Manual\ndisable-model-invocation: '+value+'\n---\n', encoding='utf-8')
                self.assertTrue(metadata(path)['user_only'])
                self.spec['skills'] = [{'name':'manual', 'path':str(path), 'role':'lead', 'reason':'Test'}]
                with self.assertRaisesRegex(ValueError, 'explicit user invocation'):
                    apply_task(self.root, self.spec, [])
                self.assertFalse((self.root / '.harness/manifest.json').exists())
        for value in ('false # allowed', '"false"', "'false' # allowed"):
            path.write_text('---\ndisable-model-invocation: '+value+'\n---\n', encoding='utf-8')
            self.assertFalse(metadata(path)['user_only'])
        for value in ('maybe', 'true#not-a-comment', ''):
            path.write_text('---\ndisable-model-invocation: '+value+'\n---\n', encoding='utf-8')
            with self.assertRaises(ValueError):
                metadata(path)

    def test_reset_invalidates_observations_without_deleting_evidence(self):
        self.spec['tools'] = [{'name':'browser', 'kind':'mcp', 'reason':'Check UI'}]
        apply_task(self.root, self.spec, [])
        observe(self.root, 'browser', 'chat', 'available', 'Old evidence')
        path = self.root / '.harness/local/tool-observations/chat.json'
        before = path.read_bytes()
        self.assertEqual(context(self.root, 'chat', 20000)['tool_observations'][0]['status'], 'available')
        self.assertEqual(context(self.root, 'chat', 20000, reset=True)['tool_observations'][0]['status'], 'unverified')
        self.assertEqual(path.read_bytes(), before)
        self.assertEqual(context(self.root, 'chat', 20000)['tool_observations'][0]['status'], 'unverified')
        observe(self.root, 'browser', 'chat', 'needs-auth', 'New observation')
        self.assertEqual(observations(self.root, 'chat', self.spec['tools'])[0]['status'], 'needs-auth')
        self.assertEqual(observations(self.root, 'other', self.spec['tools'])[0]['status'], 'unverified')

    def test_invalid_reset_does_not_invalidate_observations(self):
        self.spec['tools'] = [{'name':'browser', 'kind':'mcp', 'reason':'Check UI'}]
        apply_task(self.root, self.spec, [])
        observe(self.root, 'browser', 'chat', 'available', 'Still valid')
        with self.assertRaises(ValueError):
            context(self.root, 'chat', 20000, reset=True, only=['absent'])
        self.assertEqual(observations(self.root, 'chat', self.spec['tools'])[0]['status'], 'available')
