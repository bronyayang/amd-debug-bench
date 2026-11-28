import http.client
import json
from pathlib import Path
import tempfile
import unittest

from model_client import ModelError
from multi_model.journal import Journal
from multi_model.resume_r1 import HTTPResponseClient, close_interrupted


class RecoveryTests(unittest.TestCase):
    def test_incomplete_http_response_retries_within_existing_journal(self):
        class Client:
            calls = 0
            def complete(self, messages, max_tokens):
                self.calls += 1
                if self.calls == 1:
                    raise http.client.IncompleteRead(b'private partial data', 12)
                return dict(content='saved')
        with tempfile.TemporaryDirectory() as tmp:
            client = Client()
            journal = Journal(HTTPResponseClient(client), Path(tmp), delay=0)
            self.assertEqual(journal.complete([], 16384), dict(content='saved'))
            paths = sorted(Path(tmp).glob('*/call-*.json'))
            self.assertEqual(len(paths), 2)
            self.assertEqual(json.loads(paths[0].read_text())['status'], 'api_error')
            self.assertNotIn('private partial data', paths[0].read_text())
            journal.complete([], 16384)
            self.assertEqual(client.calls, 2)

    def test_repeated_http_failures_do_not_reset_budget_on_restart(self):
        class Client:
            calls = 0
            def complete(self, *args):
                self.calls += 1
                raise http.client.IncompleteRead(b'', 12)
        with tempfile.TemporaryDirectory() as tmp:
            client = Client()
            for _ in range(2):
                with self.assertRaises(ModelError):
                    Journal(HTTPResponseClient(client), Path(tmp), delay=0).complete([], 16384)
            self.assertEqual(client.calls, 3)

    def test_unrelated_error_remains_fatal(self):
        class Client:
            def complete(self, *args):
                raise AssertionError('source changed')
        with self.assertRaisesRegex(AssertionError, 'source changed'):
            HTTPResponseClient(Client()).complete([], 16384)

    def test_only_proven_interrupted_calls_can_be_closed(self):
        record = dict(status='inflight', usage=None, possibly_billed=True)
        error = dict(type='IncompleteRead', utc='saved time')
        closed = close_interrupted(record, error)
        self.assertEqual(record['status'], 'inflight')
        self.assertEqual(closed['status'], 'api_error')
        self.assertIsNone(closed['usage'])
        self.assertTrue(closed['possibly_billed'])
        with self.assertRaises(AssertionError):
            close_interrupted(dict(record, status='completed'), error)
        with self.assertRaises(AssertionError):
            close_interrupted(record, dict(error, type='RuntimeError'))


if __name__ == '__main__':
    unittest.main()
