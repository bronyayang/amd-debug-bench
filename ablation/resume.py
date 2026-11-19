"""Recorded recovery with independent model queues and unchanged scored inputs."""
import argparse
from collections import Counter, deque
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from datetime import datetime, timezone
import fcntl
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import time

import bench
import harness
from ablation import experiment, recover, suite, transport
from ablation.runner import install
from evaluate_suite import EvaluatorPool, GATEWAY
from gateway_sweep import model_route, model_slug
from model_client import ModelError
from remote_evaluator import RemoteEvaluator

LABEL = 'independent-queues-r2'
RUN = bench.HERE / 'runs/ablation-mi250-20261118'
RESULTS = suite.RESULTS


def now():
    return datetime.now(timezone.utc).isoformat()


def atomic_json(path, value):
    tmp = path.with_suffix('.tmp.json')
    bench.write_json(tmp, value)
    tmp.replace(path)


def prepare(run, hardware):
    """One explicit allowance; restarting this adapter never resets retries."""
    archive = run / 'recoveries' / LABEL
    if archive.exists():
        raise FileExistsError('Recovery already recorded; resume its existing ledger.')
    calls = sorted((run / 'episodes').glob('*/*/*/api-calls/*/call-*.json'))
    for path in calls:
        if json.loads(path.read_text())['status'] == 'inflight':
            raise RuntimeError('Resolve interrupted calls explicitly before preparing recovery.')
    preserved = {str(p.relative_to(run)): bench.digest(p)
                 for p in sorted((run / 'episodes').rglob('*')) if p.is_file()}
    counts = Counter(str(p.parent.relative_to(run)) for p in calls)
    ledger = dict(label=LABEL, utc=now(),
        original_manifest_sha256=bench.digest(run / 'manifest.json'),
        source_commit=subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip(),
        adapter_sha256=bench.digest(__file__),
        operational_source_sha256={name:bench.digest(bench.HERE / name) for name in
            ['ablation/resume.py', 'ablation/transport.py', 'ablation/prepare_evaluator_r2.py']},
        prior_call_count_by_request=dict(counts), preserved_artifacts=preserved,
        hardware=hardware, attempts_per_request=3, workers_per_model=2,
        consecutive_transport_failures_to_pause_model=3,
        policy='Preserve every completed response and outcome. Grant at most three new '
               'transport attempts per pending request, replay saved responses, and '
               'retain all prior errors. Keep Qwen streaming, original prompts, '
               'token budgets, provider defaults, proposal selection, and GPU checker. '
               'Keep original schedule order within each model; use two workers per '
               'model. Defer an exhausted episode and continue independent episodes. '
               'Pause a model after three consecutive transport-failed episodes. '
               'Other infrastructure failures stop new work across all models.')
    archive.mkdir(parents=True)
    for name in ['progress.json', 'console.log']:
        if (run / name).exists():
            shutil.copy2(run / name, archive / name)
    bench.write_json(archive / 'ledger.json', ledger)
    return ledger


def verify(run):
    ledger = json.loads((run / 'recoveries' / LABEL / 'ledger.json').read_text())
    assert ledger['original_manifest_sha256'] == bench.digest(run / 'manifest.json')
    assert ledger['adapter_sha256'] == bench.digest(__file__)
    for relative, digest in ledger['operational_source_sha256'].items():
        assert bench.digest(bench.HERE / relative) == digest, relative
    for relative, digest in ledger['preserved_artifacts'].items():
        assert bench.digest(run / relative) == digest, relative
    first = json.loads((run / 'recoveries' / recover.LABEL / 'ledger.json').read_text())
    assert first['adapter_sha256'] == bench.digest(recover.__file__)
    assert first['original_manifest_sha256'] == ledger['original_manifest_sha256']
    return ledger


class RecoveryJournal(experiment.JournalClient):
    def __init__(self, client, folder, run, ledger, delay=5):
        super().__init__(client, folder, delay=delay)
        self.run, self.ledger = run, ledger

    def complete(self, messages, max_tokens):
        key = harness.fingerprint(dict(messages=messages, max_tokens=max_tokens))
        relative = str((self.folder / key).relative_to(self.run))
        prior = self.ledger['prior_call_count_by_request'].get(relative, 0)
        self.retries = prior + self.ledger['attempts_per_request'] - 1
        return super().complete(messages, max_tokens)


def execute_queues(jobs, job, publish, workers=2, failure_limit=3):
    """Transport exhaustion defers an episode; it cannot starve another model."""
    models = list(dict.fromkeys(j['model'] for j in jobs))
    pending = {m: deque(j for j in jobs if j['model'] == m) for m in models}
    active_counts, streak = Counter(), Counter()
    paused, errors, results = set(), [], []
    fatal = False
    with ThreadPoolExecutor(max_workers=max(1, workers * len(models))) as pool:
        active = {}

        def fill():
            if fatal:
                return
            for model in models:
                while model not in paused and pending[model] and active_counts[model] < workers:
                    item = pending[model].popleft()
                    active[pool.submit(job, item)] = item
                    active_counts[model] += 1

        fill()
        publish(results, errors, sorted(paused), list(active.values()))
        while active:
            finished, _ = wait(active, return_when=FIRST_COMPLETED, timeout=30)
            for future in finished:
                item = active.pop(future)
                model = item['model']
                active_counts[model] -= 1
                try:
                    result = future.result()
                except Exception as exc:
                    transport = isinstance(exc, ModelError)
                    errors.append(dict(item, type=type(exc).__name__, error=str(exc),
                                       transport=transport, utc=now()))
                    if transport:
                        streak[model] += 1
                        if streak[model] >= failure_limit:
                            paused.add(model)
                    else:
                        fatal = True
                else:
                    results.append(result)
                    streak[model] = 0
            fill()
            publish(results, errors, sorted(paused), list(active.values()))
    return results, errors, sorted(paused)


def run(run):
    ledger = verify(run)
    frozen = json.loads((run / 'manifest.json').read_text())
    config = frozen['configuration']
    tasks = suite.load_tasks()
    assert suite.configuration(tasks, config['evaluator_commands']) == config
    jobs = json.loads((run / 'schedule.json').read_text())
    assert jobs == suite.schedule(config['models'])
    commands = ledger['hardware']['commands']
    devices = [RemoteEvaluator(c).device() for c in commands]
    assert devices == json.loads((run / 'devices.json').read_text())
    experiment.saved_json(run / 'recoveries' / LABEL / 'devices.json', devices)
    evaluator = EvaluatorPool(commands)
    by_model = {m['id']: m for m in config['models']}
    completed, todo = [], []
    for item in jobs:
        path = run / 'episodes' / item['condition'] / model_slug(item['model']) / item['case_id'] / 'result.json'
        if path.exists():
            result = json.loads(path.read_text())
            assert result['status'] == 'completed'
            completed.append(dict(item, status='completed', success=result['success'],
                                  attempts=result['attempt_count']))
        else:
            todo.append(item)

    def job(item):
        model = by_model[item['model']]
        folder = run / 'episodes' / item['condition'] / model_slug(model['id']) / item['case_id']
        base, protocol = model_route(model, GATEWAY)
        client = recover.new_client(base, model['id'], 'AMD_LLM_GATEWAY_KEY', timeout=300,
            protocol=protocol, token_parameter='max_tokens' if protocol == 'chat_stream' else 'max_completion_tokens',
            auth_header='Ocp-Apim-Subscription-Key', auth_prefix='')
        client = RecoveryJournal(client, folder / 'api-calls', run, ledger)
        result = experiment.run_episode(item['case_id'], tasks[item['case_id']],
            item['condition'], client, evaluator, folder)
        value = dict(item, status=result['status'], success=result['success'], attempts=result['attempt_count'])
        print(json.dumps(value), flush=True)
        return value

    def publish(new, errors, paused, active):
        atomic_json(run / 'progress.json', dict(utc=now(), recovery=LABEL,
            completed=len(completed) + len(new), scheduled=len(jobs), errors=errors,
            paused_models=paused, active=active, results=completed + new))

    new, errors, paused = execute_queues(todo, job, publish,
        workers=ledger['workers_per_model'],
        failure_limit=ledger['consecutive_transport_failures_to_pause_model'])
    verify(run)
    if len(completed) + len(new) == len(jobs):
        bench.write_json(run / 'sealed.json', dict(completed=len(jobs), scheduled=len(jobs),
            sealed_at_utc=now(), manifest_sha256=bench.digest(run / 'manifest.json')))
        return 0
    print(json.dumps(dict(status='partial', completed=len(completed) + len(new),
                         errors=errors, paused_models=paused)), flush=True)
    return 2


def collect(run, ledger):
    """Publish local evidence even if SSH collection is temporarily unavailable."""
    for folder in (run / 'episodes').iterdir():
        if folder.is_dir():
            destination = RESULTS / f'episodes-{folder.name}.tar.gz'
            temporary = destination.with_suffix('.tmp.gz')
            with tarfile.open(temporary, 'w:gz') as tar:
                tar.add(folder, arcname=str(folder.relative_to(run)))
            temporary.replace(destination)
    for name in ['progress.json', 'sealed.json', 'console.log']:
        if (run / name).exists():
            shutil.copy2(run / name, RESULTS / name)
    from ablation import remote
    original, original_ssh = remote.HOST, remote.ssh
    try:
        remote.HOST = ledger['hardware']['host']
        remote.ssh = lambda argv, **kwargs: transport.ssh(remote.HOST, argv, **kwargs)
        remote.collect()
    finally:
        remote.HOST = original
        remote.ssh = original_ssh


def supervise(run):
    from ablation.report import report
    ledger = verify(run)
    lock = (run / 'supervisor.lock').open('a')
    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    started = now()
    with (run / 'console.log').open('a') as log:
        child = subprocess.Popen([sys.executable, '-m', 'ablation.resume', 'run', '--run', str(run)],
                                 cwd=bench.HERE, stdout=log, stderr=subprocess.STDOUT)
        atomic_json(RESULTS / 'supervisor.json', dict(status='running', recovery=LABEL,
            pid=child.pid, started_utc=started, hardware=ledger['hardware']))
        while child.poll() is None:
            try:
                report(run, RESULTS / 'evaluation')
                if (run / 'progress.json').exists():
                    shutil.copy2(run / 'progress.json', RESULTS / 'progress.json')
            except Exception as exc:
                bench.write_json(RESULTS / 'report-error.json', dict(type=type(exc).__name__, error=str(exc)))
            for _ in range(6):
                if child.poll() is not None:
                    break
                time.sleep(10)
    code = child.returncode
    report(run, RESULTS / 'evaluation')
    atomic_json(RESULTS / 'supervisor.json', dict(status='completed' if code == 0 else 'stopped',
        recovery=LABEL, exit_code=code, started_utc=started, ended_utc=now(), hardware=ledger['hardware']))
    try:
        collect(run, ledger)
    except Exception as exc:
        bench.write_json(RESULTS / 'collection-error-r2.json', dict(type=type(exc).__name__, error=str(exc)))
    if code == 0:
        from ablation.audit import audit
        bench.write_json(RESULTS / 'audit.json', audit(run, require_complete=True))
    # A stopped sweep must not hold a node indefinitely as the first one did.
    # Only release the exact recorded container after every child has exited.
    try:
        from ablation import remote
        remote.HOST = ledger['hardware']['host']
        remote.ssh = lambda argv, **kwargs: transport.ssh(remote.HOST, argv, **kwargs)
        container = ledger['hardware']['container_id']
        top = remote.ssh(['docker', 'top', container, '-eo', 'pid,comm'],
                         capture_output=True, text=True).stdout.splitlines()
        assert [line.split()[1:] for line in top[1:]] == [['sleep']], top
        remote.ssh(['docker', 'stop', '--time', '5', container], capture_output=True, text=True)
        result = remote.ssh(['docker', 'rm', container], capture_output=True, text=True)
        bench.write_json(RESULTS / 'cleanup-r2.json', dict(utc=now(), container_id=container,
            host=remote.HOST, status='removed', stdout=result.stdout,
            persistent_workspace_preserved=True))
    except Exception as exc:
        bench.write_json(RESULTS / 'cleanup-error-r2.json', dict(type=type(exc).__name__, error=str(exc)))
    return code


if __name__ == '__main__':
    install()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['prepare', 'run', 'supervise'])
    parser.add_argument('--run', type=Path, default=RUN)
    parser.add_argument('--hardware', type=Path)
    args = parser.parse_args()
    if args.action == 'prepare':
        if args.hardware is None:
            parser.error('prepare requires --hardware')
        with (args.run / 'supervisor.lock').open('a') as lock:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            value = prepare(args.run, json.loads(args.hardware.read_text()))
            bench.write_json(RESULTS / 'recovery-r2.json', value)
        print(json.dumps(dict(label=value['label'], preserved_artifacts=len(value['preserved_artifacts']))))
    else:
        raise SystemExit(globals()[args.action](args.run))
