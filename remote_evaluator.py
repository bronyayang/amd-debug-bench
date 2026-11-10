"""Evaluator adapter for a fixed command, typically SSH to a ROCm container."""
import json
import subprocess

import bench


class RemoteEvaluator:
    def __init__(self, command):
        if not isinstance(command, list) or not command or not all(isinstance(x, str) for x in command):
            raise ValueError('Evaluator command must be a nonempty JSON list of arguments.')
        self.command = command

    def request(self, value):
        try:
            proc = subprocess.run(self.command, input=json.dumps(value), capture_output=True,
                                  text=True, timeout=190)
        except subprocess.TimeoutExpired:
            return {'status': 'remote_error', 'exit_code': 'remote_timeout',
                    'stderr_tail': 'Remote evaluator exceeded 190 seconds.'}
        if proc.returncode:
            return {'status': 'remote_error', 'exit_code': proc.returncode,
                    'stderr_tail': proc.stderr[-6000:]}
        try:
            value = json.loads(proc.stdout)
            if not isinstance(value, dict):
                raise ValueError('Expected a JSON object')
            return value
        except ValueError:
            return {'status': 'remote_error', 'exit_code': 'invalid_report',
                    'stderr_tail': 'Remote evaluator did not return a JSON object.'}

    def device(self):
        value = self.request({'action': 'device'})
        if value.get('arch') not in bench.SUPPORTED_ARCHES:
            raise RuntimeError('Remote GPU preflight failed: ' + json.dumps(value))
        return value

    def __call__(self, cid, candidate, output, split):
        result = self.request({'case_id': cid, 'split': split, 'source': candidate.read_text()})
        if result.get('status') == 'executed' and result.get('source_sha256') != bench.digest(candidate):
            raise RuntimeError('Remote evaluator returned a different candidate source.')
        bench.write_json(output, result)
        return result
