"""Frozen expansion across available Gateway models, reusing completed baseline models."""
import argparse
from collections import Counter, defaultdict
from datetime import datetime, timezone
import fcntl
import json
from pathlib import Path
import shutil
import subprocess
import sys
import time

import bench
import harness
from ablation import experiment, suite
from ablation.runner import CASES, install
from ablation.resume_r3 import AppendOnlyEvaluatorPool
from gateway_sweep import model_slug
from multi_model.client import client, route
from multi_model.journal import Journal
from multi_model.scheduler import execute, RequestRejected
from remote_evaluator import RemoteEvaluator

ROOT = bench.HERE
RUN = ROOT / 'runs/scale-20261127'
OUTPUT = ROOT / 'results/scale-20261127'
REUSE = ['Claude-Sonnet-5-5', 'GPT-oss-20B', 'Qwen3.8-Flash-Next']
UNAVAILABLE = ['o1-mini', 'o3', 'o3-pro', 'o4-mini']
OPERATIONAL = ['multi_model/run.py', 'multi_model/client.py',
               'multi_model/journal.py', 'multi_model/scheduler.py',
               'multi_model/prepare_fleet.py']


def now():
    return datetime.now(timezone.utc).isoformat()


def atomic(path, value):
    temporary = path.with_suffix('.tmp.json')
    bench.write_json(temporary, value)
    temporary.replace(path)


def freeze(run, fleet, catalog):
    assert not run.exists(), 'A frozen run cannot be replaced'
    tasks = suite.load_tasks()
    hardware = [json.loads(p.read_text()) for p in sorted(fleet.glob('*/hardware.json'))]
    assert hardware and all(h['validation'] == 'passed' for h in hardware)
    slots = [(h['host'], gpu) for h in hardware for gpu in h['gpus']]
    assert len(slots) == len(set(slots)), 'GPU slots overlap'
    devices = [d for h in hardware for d in h['devices']]
    assert all(d['arch'] == 'gfx90a' for d in devices)
    entries = json.loads(catalog.read_text())['models']
    text_models = [m for m in entries if m['capabilities'].get('chat') or m['capabilities'].get('responses')]
    models = [m for m in text_models if m['id'] not in REUSE + UNAVAILABLE]
    assert len(text_models) == len(models) + len(REUSE) + len(UNAVAILABLE)
    original = ROOT / 'runs/ablation-mi250-20261118'
    old = json.loads((original / 'manifest.json').read_text())['configuration']
    assert old['package_sha256'] == {cid: harness.fingerprint(files) for cid, files in tasks.items()}
    assert old['prompts']['messages_sha256'] == {
        cid: {condition: harness.fingerprint(experiment.messages(files, condition))
              for condition in experiment.CONDITIONS} for cid, files in tasks.items()}
    paths = suite.source_paths() + [ROOT / p for p in OPERATIONAL]
    config = dict(version='wavefix-catalog-expansion-v1', task_ids=list(CASES),
        models=models, conditions=list(experiment.CONDITIONS), execution_repeats=3,
        max_output_tokens_by_model={m['id']: 4096 if m['id'] == 'Phi-4' else 16384 for m in models},
        budget_note='Phi-4 has a 16,384-token total context; its 4,096-output-token condition is reported separately.',
        temperature='provider default', reasoning_effort='provider default',
        api_timeout_seconds=300, transport_attempts=3, global_workers=48, workers_per_model=2,
        consecutive_transport_failures_to_pause_model=3,
        routes={m['id']: route(m) for m in models}, hardware=hardware,
        evaluator_commands=[c for h in hardware for c in h['commands']], devices=devices,
        catalog_sha256=bench.digest(catalog), source_sha256={str(p.relative_to(ROOT)): bench.digest(p) for p in paths},
        definition_sha256={cid: bench.definition_digest(cid) for cid in CASES},
        package_sha256={cid: harness.fingerprint(files) for cid, files in tasks.items()},
        reused_models=dict(models=REUSE, run=str(original.relative_to(ROOT)),
            manifest_sha256=bench.digest(original / 'manifest.json')),
        unavailable_models=[dict(model=m, reason='HTTP 410 in both recorded connectivity passes; unscored')
                            for m in UNAVAILABLE],
        stopping_policy='Replay all saved responses and outcomes. Pause only an outage-affected model. '
            'HTTP 400/413/422 rejects that cell without scoring; other model API errors use bounded retries. '
            'GPU or integrity errors stop new scheduling across models.',
        interpretation='New model extension on validated MI250. Historical three-model results are referenced, '
            'never rerun or overwritten. No kernel-performance comparison. Deployment IDs do not prove distinct weights.')
    run.mkdir(parents=True)
    bench.write_json(run / 'tasks.json', tasks)
    jobs = suite.schedule(models)
    bench.write_json(run / 'schedule.json', jobs)
    config['tasks_file_sha256'] = bench.digest(run / 'tasks.json')
    config['schedule_sha256'] = bench.digest(run / 'schedule.json')
    manifest = dict(frozen_at_utc=now(), source_commit=subprocess.check_output(
        ['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip(), configuration=config)
    bench.write_json(run / 'manifest.json', manifest)
    shutil.copy2(run / 'manifest.json', OUTPUT / 'manifest.json')
    print(json.dumps(dict(status='frozen', new_models=len(models), new_episodes=len(jobs),
        standard_budget_models=sum(n == 16384 for n in config['max_output_tokens_by_model'].values()),
        reduced_budget_models=sum(n == 4096 for n in config['max_output_tokens_by_model'].values()),
        reused_models=REUSE, unavailable_models=UNAVAILABLE, gpu_slots=len(slots))), flush=True)


def verify(run):
    manifest = json.loads((run / 'manifest.json').read_text())
    config = manifest['configuration']
    for name, digest in config['source_sha256'].items():
        assert bench.digest(ROOT / name) == digest, name
    assert bench.digest(run / 'tasks.json') == config['tasks_file_sha256']
    assert bench.digest(run / 'schedule.json') == config['schedule_sha256']
    for h in config['hardware']:
        for name, digest in h['evidence_sha256'].items():
            assert bench.digest(ROOT / name) == digest, name
    reference = config['reused_models']
    assert bench.digest(ROOT / reference['run'] / 'manifest.json') == reference['manifest_sha256']
    tasks = json.loads((run / 'tasks.json').read_text())
    assert {cid: harness.fingerprint(files) for cid, files in tasks.items()} == config['package_sha256']
    assert {cid: bench.definition_digest(cid) for cid in tasks} == config['definition_sha256']
    return config, tasks


def completed_row(item, result):
    return dict(item, status='completed', success=result['success'], attempts=result['attempt_count'],
        final_status=result['final_status'], elapsed_seconds=result['elapsed_seconds'],
        input_tokens=sum(a.get('usage', {}).get('prompt_tokens') or 0 for a in result['attempts']),
        output_tokens=sum(a.get('usage', {}).get('completion_tokens') or 0 for a in result['attempts']))


def run_jobs(run):
    config, tasks = verify(run)
    commands = config['evaluator_commands']
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=len(commands)) as pool:
        devices = list(pool.map(lambda c: RemoteEvaluator(c).device(), commands))
    assert devices == config['devices']
    evaluator = AppendOnlyEvaluatorPool(commands)
    models = {m['id']: m for m in config['models']}
    jobs = json.loads((run / 'schedule.json').read_text())
    completed, rejected, todo = [], [], []

    def folder(item):
        return run / 'episodes' / item['condition'] / model_slug(item['model']) / item['case_id']

    for item in jobs:
        d = folder(item)
        if (d / 'result.json').exists():
            value = json.loads((d / 'result.json').read_text())
            assert value['status'] == 'completed'
            completed.append(completed_row(item, value))
        elif (d / 'unscored.json').exists():
            rejected.append(json.loads((d / 'unscored.json').read_text()))
        else:
            todo.append(item)

    def job(item):
        d = folder(item)
        model = models[item['model']]
        api = Journal(client(model), d / 'api-calls', attempts=config['transport_attempts'])
        try:
            value = experiment.run_episode(item['case_id'], tasks[item['case_id']], item['condition'],
                api, evaluator, d, max_tokens=config['max_output_tokens_by_model'][item['model']])
        except RequestRejected as exc:
            bench.write_json(d / 'unscored.json', dict(item, status='request_rejected', error=str(exc), utc=now()))
            raise
        result = completed_row(item, value)
        print(json.dumps(result), flush=True)
        return result

    last_publish = [0.0]
    def publish(new, refused, errors, paused, active):
        current = time.monotonic()
        if active and current - last_publish[0] < 5:
            return
        last_publish[0] = current
        groups = defaultdict(Counter)
        for r in completed + new:
            group = groups[r['model'], r['condition']]
            group.update(completed=1, passed=int(r['success']), proposals=r['attempts'],
                         input_tokens=r['input_tokens'], output_tokens=r['output_tokens'],
                         no_valid_submission=int(r['final_status'] == 'no_valid_patch'))
        progress = dict(utc=now(), completed=len(completed) + len(new),
            scheduled=len(jobs), unscored=len(rejected) + len(refused), active=active,
            errors=errors, paused_models=paused,
            by_model_condition=[dict(model=m, condition=c,
                output_budget=config['max_output_tokens_by_model'][m], **groups[m, c])
                for m in models for c in config['conditions']])
        atomic(run / 'progress.json', progress)
        atomic(OUTPUT / 'progress.json', progress)

    new, refused, errors, paused = execute(todo, job, publish,
        workers=config['global_workers'], per_model=config['workers_per_model'],
        failure_limit=config['consecutive_transport_failures_to_pause_model'])
    verify(run)
    status = dict(utc=now(), completed=len(completed) + len(new),
        unscored=len(rejected) + len(refused), scheduled=len(jobs),
        errors=errors, paused_models=paused, manifest_sha256=bench.digest(run / 'manifest.json'))
    status['all_cells_resolved'] = status['completed'] + status['unscored'] == len(jobs)
    status['all_cells_scored'] = status['completed'] == len(jobs)
    bench.write_json(run / 'finished.json', status)
    shutil.copy2(run / 'finished.json', OUTPUT / 'finished.json')
    return 0 if status['all_cells_resolved'] else 2


def cleanup(config):
    from multi_model.prepare_fleet import ssh
    records = []
    for h in config['hardware']:
        try:
            top = ssh(h['host'], ['docker', 'top', h['container_id'], '-eo', 'pid,comm'],
                      capture_output=True, text=True, timeout=100).stdout.splitlines()
            assert [line.split()[1:] for line in top[1:]] == [['sleep']], top
            ssh(h['host'], ['docker', 'stop', '--time', '5', h['container_id']],
                capture_output=True, timeout=100)
            ssh(h['host'], ['docker', 'rm', h['container_id']], capture_output=True, timeout=100)
            records.append(dict(host=h['host'], container_id=h['container_id'], status='removed'))
        except Exception as exc:
            records.append(dict(host=h['host'], container_id=h['container_id'],
                                status='cleanup_error', error=str(exc)))
    bench.write_json(OUTPUT / 'cleanup.json', dict(utc=now(), containers=records))


def supervise(run):
    config, _ = verify(run)
    with (run / 'supervisor.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        started = now()
        with (run / 'console.log').open('a') as log:
            child = subprocess.Popen([sys.executable, '-m', 'multi_model.run', 'run', '--run', str(run)],
                cwd=ROOT, stdout=log, stderr=subprocess.STDOUT)
            atomic(OUTPUT / 'supervisor.json', dict(status='running', pid=child.pid, started_utc=started))
            code = child.wait()
        atomic(OUTPUT / 'supervisor.json', dict(status='finished' if code == 0 else 'stopped',
            exit_code=code, started_utc=started, ended_utc=now()))
        shutil.copy2(run / 'console.log', OUTPUT / 'console.log')
        cleanup(config)
        return code


if __name__ == '__main__':
    install()
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('action', choices=['freeze', 'run', 'supervise'])
    p.add_argument('--run', type=Path, default=RUN)
    p.add_argument('--fleet', type=Path, default=OUTPUT / 'fleet')
    p.add_argument('--catalog', type=Path, default=ROOT / 'results/gateway-models-20261127.json')
    args = p.parse_args()
    if args.action == 'freeze':
        freeze(args.run, args.fleet, args.catalog)
    else:
        raise SystemExit(run_jobs(args.run) if args.action == 'run' else supervise(args.run))
