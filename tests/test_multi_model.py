from collections import Counter
import json
from pathlib import Path
import tempfile
import threading
import time
import unittest

import bench
import harness
from model_client import ModelError
from multi_model.client import route
from multi_model.journal import Journal
from multi_model.scheduler import execute, RequestRejected


class JournalTests(unittest.TestCase):
    messages = [{'role': 'user', 'content': 'saved input'}]

    def test_empty_completed_response_is_replayed_without_resampling(self):
        class Client:
            calls = 0
            def complete(self, messages, max_tokens):
                self.calls += 1
                return {'content': '', 'finish_reason': 'length'}
        with tempfile.TemporaryDirectory() as tmp:
            client = Client()
            journal = Journal(client, Path(tmp), delay=0)
            first = journal.complete(self.messages, 16384)
            records = {p: p.read_bytes() for p in Path(tmp).rglob('call-*.json')}
            second = Journal(client, Path(tmp), delay=0).complete(self.messages, 16384)
            self.assertEqual(first, second)
            self.assertEqual(client.calls, 1)
            self.assertTrue(all(p.read_bytes() == value for p, value in records.items()))

    def test_restart_cannot_reset_transport_budget(self):
        class Client:
            calls = 0
            def complete(self, messages, max_tokens):
                self.calls += 1
                raise ModelError('connection failure')
        with tempfile.TemporaryDirectory() as tmp:
            client = Client()
            for _ in range(2):
                with self.assertRaises(ModelError):
                    Journal(client, Path(tmp), delay=0).complete(self.messages, 16384)
            self.assertEqual(client.calls, 3)
            self.assertEqual(len(list(Path(tmp).rglob('call-*.json'))), 3)

    def test_bad_request_is_terminal_unscored_and_not_retried(self):
        class Client:
            calls = 0
            def complete(self, messages, max_tokens):
                self.calls += 1
                raise ModelError('Model endpoint returned HTTP 400.')
        with tempfile.TemporaryDirectory() as tmp:
            client = Client()
            for _ in range(2):
                with self.assertRaises(RequestRejected):
                    Journal(client, Path(tmp), delay=0).complete(self.messages, 16384)
            self.assertEqual(client.calls, 1)
            record = json.loads(next(Path(tmp).rglob('call-*.json')).read_text())
            self.assertEqual(record['status'], 'api_error')
            self.assertTrue(record['request_rejected'])

    def test_uncertain_request_blocks_replay(self):
        class Client:
            def complete(self, *args):
                raise AssertionError('A new request must not be sent')
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            key = harness.fingerprint(dict(messages=self.messages, max_tokens=16384))
            bench.write_json(root / key / 'call-01.json', {'status': 'inflight', 'request_sha256': key})
            with self.assertRaisesRegex(RuntimeError, 'Uncertain inflight'):
                Journal(Client(), root).complete(self.messages, 16384)


class SchedulingTests(unittest.TestCase):
    def test_fair_dispatch_and_concurrency_limits(self):
        jobs = [dict(model=f'm{m}', case_id=str(i), condition='feedback')
                for m in range(6) for i in range(4)]
        lock = threading.Lock()
        active, peaks, order = Counter(), Counter(), []
        def job(item):
            with lock:
                active[item['model']] += 1
                peaks[item['model']] = max(peaks[item['model']], active[item['model']])
                peaks['global'] = max(peaks['global'], sum(active.values()))
                order.append(item['model'])
            time.sleep(0.01)
            with lock:
                active[item['model']] -= 1
            return dict(item, success=False)
        results, rejected, errors, paused = execute(jobs, job, lambda *args: None, workers=4, per_model=2)
        self.assertEqual(len(results), 24)
        self.assertEqual(set(order[:6]), {f'm{i}' for i in range(6)})
        self.assertLessEqual(peaks['global'], 4)
        self.assertTrue(all(peaks[f'm{i}'] <= 2 for i in range(6)))
        self.assertFalse(rejected or errors or paused)

    def test_one_model_outage_does_not_starve_other_models(self):
        jobs = [dict(model=m, case_id=str(i), condition='one_response')
                for m in ['outage', 'healthy'] for i in range(8)]
        def job(item):
            if item['model'] == 'outage':
                raise ModelError('transport failure')
            return item
        results, rejected, errors, paused = execute(jobs, job, lambda *args: None, workers=4)
        self.assertEqual(len(results), 8)
        self.assertEqual(paused, ['outage'])
        self.assertGreaterEqual(len(errors), 3)
        self.assertFalse(rejected)

    def test_incompatible_cells_do_not_pause_a_model(self):
        jobs = [dict(model='small', case_id=str(i), condition='one_response') for i in range(8)]
        def job(item):
            if int(item['case_id']) < 5:
                raise RequestRejected('HTTP 400')
            return item
        results, rejected, errors, paused = execute(jobs, job, lambda *args: None, workers=3)
        self.assertEqual(len(results), 3)
        self.assertEqual(len(rejected), 5)
        self.assertFalse(errors or paused)

    def test_vertex_claude_and_qwen_route_without_changing_old_clients(self):
        self.assertEqual(route({'id': 'Claude-Opus-5', 'owned_by': 'VertexGenAI-Anthropic',
                                'capabilities': {'chat': True}})[1], 'anthropic')
        self.assertEqual(route({'id': 'Qwen3.8-Flash-Next', 'owned_by': 'OnPremLLM',
                                'capabilities': {'chat': True}})[1], 'chat_stream')


if __name__ == '__main__':
    unittest.main()
