"""Replay completed responses and retain bounded, classified transport attempts."""
from datetime import datetime, timezone
import json
import time

import bench
import harness
from model_client import ModelError
from multi_model.scheduler import RequestRejected


class Journal:
    def __init__(self, client, folder, attempts=3, delay=10):
        self.client, self.folder, self.attempts, self.delay = client, folder, attempts, delay

    def complete(self, messages, max_tokens):
        key = harness.fingerprint(dict(messages=messages, max_tokens=max_tokens))
        folder = self.folder / key
        folder.mkdir(parents=True, exist_ok=True)
        records = sorted(folder.glob('call-*.json'))
        for path in records:
            value = json.loads(path.read_text())
            assert value['request_sha256'] == key
            if value['status'] == 'completed':
                return value['response']
            if value['status'] == 'inflight':
                raise RuntimeError('Uncertain inflight request; explicit recovery required: ' + str(path))
            if value.get('request_rejected'):
                raise RequestRejected(value['error'])
        for number in range(len(records) + 1, self.attempts + 1):
            path = folder / f'call-{number:02d}.json'
            assert not path.exists()
            value = dict(request_sha256=key, status='inflight', usage=None,
                         utc=datetime.now(timezone.utc).isoformat(), possibly_billed=True)
            bench.write_json(path, value)
            started = time.monotonic()
            try:
                response = self.client.complete(messages, max_tokens)
            except ModelError as exc:
                rejected = any(f'HTTP {code}.' in str(exc) for code in (400, 413, 422))
                value.update(status='api_error', error=str(exc),
                             seconds=time.monotonic() - started, request_rejected=rejected)
                bench.write_json(path, value)
                if rejected:
                    raise RequestRejected(str(exc)) from None
                if number == self.attempts:
                    raise
                time.sleep(self.delay * number)
            else:
                value.update(status='completed', response=response, seconds=time.monotonic() - started)
                bench.write_json(path, value)
                return response
        raise ModelError('Recorded request transport budget exhausted; restart does not reset it.')
