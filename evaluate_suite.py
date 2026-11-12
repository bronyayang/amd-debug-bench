#!/usr/bin/env python3
"""Run a frozen, operator-first Gateway evaluation without changing the harness."""
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
import json
from pathlib import Path
import queue
import subprocess
import time

import bench
import harness
from gateway_sweep import model_route, model_slug
from model_client import ChatClient, ModelError
from remote_evaluator import RemoteEvaluator

COMMIT = 'a5fdf008bb976378502877021a95bbb0479b1d74'
MODELS = ['gpt-5.3-codex', 'Claude-Sonnet-5-5', 'GPT-oss-120B']
GATEWAY = 'https://llm-api.amd.com'


class RecordedClient:
    """Retry transport failures on the identical request, retaining every call."""
    def __init__(self, client, folder, retries=2, delay=15):
        self.client, self.folder = client, folder
        self.retries, self.delay, self.count = retries, delay, 0

    def complete(self, messages, max_tokens):
        for retry in range(self.retries + 1):
            self.count += 1
            path = self.folder / f'call-{self.count:02d}.json'
            record = {'utc': datetime.now(timezone.utc).isoformat(), 'retry': retry,
                      'request_sha256': harness.fingerprint({'messages': messages, 'max_tokens': max_tokens})}
            start = time.monotonic()
            try:
                response = self.client.complete(messages, max_tokens)
            except ModelError as exc:
                record.update(status='api_error', error=str(exc), seconds=time.monotonic()-start,
                              usage=None, possibly_billed=True)
                bench.write_json(path, record)
                if retry == self.retries:
                    raise
                time.sleep(self.delay)
            else:
                record.update(status='completed', seconds=time.monotonic()-start, response=response)
                bench.write_json(path, record)
                return response


class EvaluatorPool:
    """Lease a whole GPU for a request; retries never generate a new patch."""
    def __init__(self, commands):
        self.available = queue.Queue()
        for index, command in enumerate(commands):
            self.available.put((index, RemoteEvaluator(command)))

    def __call__(self, cid, candidate, output, split):
        index, evaluator = self.available.get()
        try:
            for retry in range(3):
                attempt_path = output.with_name(output.stem + f'.transport-{retry+1}.json')
                report = evaluator(cid, candidate, attempt_path, split)
                report['evaluator_slot'] = index
                bench.write_json(attempt_path, report)
                if report.get('status') != 'remote_error':
                    break
                if retry < 2:
                    time.sleep(5)
            bench.write_json(output, report)
            return report
        finally:
            self.available.put((index, evaluator))


def load_frozen_tasks():
    tasks = {}
    for root_name, package_name, start, stop in [('corpus-native', 'packages/mi250-native', 49, 73),
                                                ('corpus-expanded', 'packages/mi250', 1, 49)]:
        ids = [f'amd{i:03d}' for i in range(start, stop)]
        root, packages = bench.HERE/root_name, bench.HERE/package_name
        bench.verify_definitions(root, ids)
        for cid in ids:
            files, device = harness.load_task(packages, cid)
            assert device['arch'] == 'gfx90a'
            for name in ('contract.json', 'kernel.hip'):
                assert files[name] == (root/'tasks'/cid/name).read_text()
            for name in harness.PACKAGE_FILES:
                old = subprocess.check_output(['git', 'show', f'{COMMIT}:{package_name}/{cid}/{name}'], cwd=bench.HERE)
                assert old == files[name].encode(), (cid, name, 'package differs from frozen commit')
            tasks[cid] = files
    return tasks


def make_manifest(tasks, models, commands):
    names = set(bench.SOURCE_FILES + ['harness.py', 'model_client.py', 'remote_worker.py',
                                    'remote_evaluator.py', 'gateway_sweep.py', 'amd_reference.md',
                                    'research/amd-prs-expanded-20261111/catalog.json'])
    names.update(str(p.relative_to(bench.HERE)) for p in (bench.HERE/'operators').rglob('*.hip'))
    for name in names:
        old = subprocess.check_output(['git', 'show', f'{COMMIT}:{name}'], cwd=bench.HERE)
        assert old == (bench.HERE/name).read_bytes(), (name, 'source differs from frozen commit')
    return {'benchmark_commit': COMMIT, 'models': models, 'gateway': GATEWAY,
            'max_attempts': 3, 'max_output_tokens': 16384, 'api_timeout_seconds': 300,
            'temperature': 'provider default', 'reasoning_effort': 'provider default',
            'conditions': ['baseline', 'reference'], 'repetitions': 1,
            'phase_order': ['baseline/operators', 'baseline/L1', 'reference/operators', 'reference/L1'],
            'api_workers': 6, 'gpu_workers': len(commands), 'transport_retries': 2,
            'transport_policy': 'Retry identical request only; retain errors and unknown possibly billed usage.',
            'stopping_policy': 'First visible pass or three patches, then final hidden scoring; no hidden feedback.',
            'package_sha256': {cid: harness.fingerprint(files) for cid, files in tasks.items()},
            'definition_sha256': {cid: bench.definition_digest(cid) for cid in tasks},
            'source_sha256': {name: bench.digest(bench.HERE/name) for name in sorted(names)},
            'runner_sha256': bench.digest(__file__),
            'reference_sha256': bench.digest(bench.HERE/'amd_reference.md'),
            'evaluator_commands_sha256': harness.fingerprint(commands),
            'cost_usd': None, 'cost_note': 'Gateway deployment prices not verified; report observed tokens, never infer price from aliases.',
            'interpretation': 'One sample per task and condition; levels describe repair scope. Related tasks are not independent bug families.'}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output', type=Path, required=True)
    p.add_argument('--commands', type=Path, required=True)
    p.add_argument('--prepare-only', action='store_true')
    p.add_argument('--resume', action='store_true')
    args = p.parse_args()
    tasks = load_frozen_tasks()
    catalog = json.loads((bench.HERE/'results/gateway-models-20261110.json').read_text())
    models = [next(m for m in catalog['models'] if m['id'] == name) for name in MODELS]
    commands = json.loads(args.commands.read_text())
    manifest = make_manifest(tasks, models, commands)
    if args.resume:
        assert json.loads((args.output/'manifest.json').read_text()) == manifest, 'Cannot resume changed experiment'
    else:
        args.output.mkdir(parents=True, exist_ok=False)
        bench.write_json(args.output/'manifest.json', manifest)
        (args.output/'amd_reference.md').write_text((bench.HERE/'amd_reference.md').read_text())
    if args.prepare_only:
        print(json.dumps({'prepared': str(args.output), 'episodes': len(tasks)*len(models)*2}))
        return
    evaluator = EvaluatorPool(commands)
    devices = [RemoteEvaluator(command).device() for command in commands]
    assert all(d['arch'] == 'gfx90a' for d in devices)
    bench.write_json(args.output/'devices.json', devices)
    # API preflights are not repairs and never contain a benchmark task.
    def new_client(model):
        base, protocol = model_route(model, GATEWAY)
        return ChatClient(base, model['id'], 'AMD_LLM_GATEWAY_KEY', timeout=300,
                          protocol=protocol, auth_header='Ocp-Apim-Subscription-Key', auth_prefix='')
    if not (args.output/'preflight-complete.json').exists():
        with ThreadPoolExecutor(max_workers=3) as pool:
            def probe(model):
                response = RecordedClient(new_client(model), args.output/'api-preflight'/model_slug(model['id'])).complete(
                    [{'role': 'user', 'content': 'Reply with the single word READY.'}], 16384)
                assert response['content'].strip(), 'Empty transport preflight'
                return {'model': model['id'], 'usage': response['usage']}
            values = list(pool.map(probe, models))
        bench.write_json(args.output/'preflight-complete.json', values)
    note = (args.output/'amd_reference.md').read_text()
    records = []
    def episode(model, cid, condition):
        folder = args.output/'episodes'/condition/model_slug(model['id'])/cid
        if (folder/'result.json').exists():
            result = json.loads((folder/'result.json').read_text())
        elif folder.exists():
            raise RuntimeError(f'Interrupted episode preserved: {folder}; explicit recovery required')
        else:
            result = harness.run_episode(cid, tasks[cid], note if condition == 'reference' else None,
                RecordedClient(new_client(model), folder/'api-calls'), evaluator, folder,
                max_attempts=3, max_tokens=16384, condition=condition)
        result = dict(result, model=model['id'])
        print(json.dumps({k: result[k] for k in ('model', 'case_id', 'condition', 'status', 'success', 'attempt_count')}), flush=True)
        return result
    for condition in ('baseline', 'reference'):
        for cohort, ids in [('operators', [f'amd{i:03d}' for i in range(49,73)]),
                            ('L1', [f'amd{i:03d}' for i in range(1,49)])]:
            with ThreadPoolExecutor(max_workers=6) as pool:
                futures = [pool.submit(episode, model, cid, condition) for cid in ids for model in models]
                for future in as_completed(futures):
                    records.append(future.result())
                    bench.write_json(args.output/'progress.json', {'recorded': len(records), 'scheduled': 432,
                        'completed': sum(r['status']=='completed' for r in records),
                        'successes': sum(r['success'] for r in records),
                        'condition': condition, 'cohort': cohort})
    bench.write_json(args.output/'summary.json', {'results': records, 'summary': harness.summarize(records, 432)})


if __name__ == '__main__':
    main()
