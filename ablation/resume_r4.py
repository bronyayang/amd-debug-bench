"""Recorded Qwen transport continuation on the revalidated existing evaluator."""
import argparse
from collections import Counter
import fcntl
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import time

import bench
from ablation import experiment, recover, resume, resume_r3, suite
from ablation.prepare_evaluator_r3 import ssh
from ablation.runner import install
from evaluate_suite import GATEWAY
from ablation.resume_r3 import AppendOnlyEvaluatorPool
from gateway_sweep import model_route, model_slug
from remote_evaluator import RemoteEvaluator

LABEL = 'qwen-transport-r4'
RUN, RESULTS = resume.RUN, resume.RESULTS
SOURCE_FILES = ['ablation/resume_r4.py', 'ablation/revalidate_r4.py']
CANONICAL_REPORTS = {'final.json', 'first-posthoc.json', 'visible.json'}


def prepare(run, hardware, validation):
    previous_ledger = resume_r3.verify(run)
    assert hardware == previous_ledger['hardware']
    assert validation['status'] == 'passed'
    for name, digest in validation['evidence_sha256'].items():
        assert bench.digest(bench.HERE / name) == digest, name
    archive = run / 'recoveries' / LABEL
    if archive.exists():
        raise FileExistsError('Recovery already recorded; reuse its ledger.')
    paths = sorted(p for p in (run / 'episodes').rglob('*') if p.is_file())
    calls = list((run / 'episodes').glob('*/*/*/api-calls/*/call-*.json'))
    if any(json.loads(p.read_text())['status'] == 'inflight' for p in calls):
        raise RuntimeError('Resolve uncertain inflight calls before preparing recovery.')
    previous = run / 'recoveries' / resume_r3.LABEL / 'ledger.json'
    prior_preserved = json.loads(previous.read_text())['preserved_artifacts']
    immutable, replaceable = {}, []
    for path in paths:
        relative, digest = str(path.relative_to(run)), bench.digest(path)
        if path.name in CANONICAL_REPORTS and json.loads(path.read_text()).get('status') == 'remote_error':
            # Only an unfinished GPU transport report may be superseded. Its
            # original bytes are archived; all numbered transport logs stay put.
            episode = path.parent.parent if path.name == 'visible.json' else path.parent
            assert not (episode / 'result.json').exists()
            assert relative not in prior_preserved
            replaceable.append(dict(path=relative, sha256=digest,
                                    archive_path='prior-errors/' + relative))
        else:
            immutable[relative] = digest
    archive.mkdir(parents=True)
    for item in replaceable:
        destination = archive / item['archive_path']
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(run / item['path'], destination)
    for name in ['progress.json', 'console.log']:
        if (run / name).exists():
            shutil.copy2(run / name, archive / name)
    status_evidence = {}
    for name in ['supervisor.json', 'cleanup-error-r3.json', 'collection-error-r3.json']:
        if (RESULTS / name).exists():
            destination = archive / 'prior-status' / name
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(RESULTS / name, destination)
            status_evidence[str(destination.relative_to(archive))] = bench.digest(destination)
    ledger = dict(label=LABEL, utc=resume.now(),
        original_manifest_sha256=bench.digest(run / 'manifest.json'),
        previous_ledger_sha256=bench.digest(previous),
        source_commit=subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip(),
        operational_source_sha256={p: bench.digest(bench.HERE / p) for p in SOURCE_FILES},
        preserved_artifacts=immutable, superseded_transport_reports=replaceable,
        prior_call_count_by_request=dict(Counter(str(p.parent.relative_to(run)) for p in calls)),
        hardware=hardware, validation=validation, status_evidence_sha256=status_evidence,
        attempts_per_request=3, workers_per_model=2,
        consecutive_transport_failures_to_pause_model=3,
        completed_at_preparation=len(list((run / 'episodes').glob('*/*/*/result.json'))),
        policy='User requested Qwen continuation after R3 stopped on transport failures. '
            'Reuse the same revalidated c11-23 container and evaluator commands. '
            'Preserve all completed outcomes and model responses, including failures. '
            'Archive only superseded canonical remote-error reports; append new GPU '
            'transport records without overwriting old attempts. Grant at most three '
            'new API transport attempts per pending Qwen request; never reset on restart. '
            'Keep frozen prompts, model settings, proposal budgets, tests and selection. '
            'Reuse two Qwen workers and the existing three-failure pause rule. '
            'The original seven-day container lifetime is unchanged; release after '
            'the driver has drained. Connectivity tests are not benchmark scores.')
    bench.write_json(archive / 'ledger.json', ledger)
    return ledger


def verify(run):
    previous_ledger = resume_r3.verify(run)
    archive = run / 'recoveries' / LABEL
    ledger = json.loads((archive / 'ledger.json').read_text())
    assert bench.digest(run / 'manifest.json') == ledger['original_manifest_sha256']
    assert bench.digest(run / 'recoveries' / resume_r3.LABEL / 'ledger.json') == ledger['previous_ledger_sha256']
    for name, digest in ledger['operational_source_sha256'].items():
        assert bench.digest(bench.HERE / name) == digest, name
    for name, digest in ledger['validation']['evidence_sha256'].items():
        assert bench.digest(bench.HERE / name) == digest, name
    assert ledger['hardware'] == previous_ledger['hardware']
    for name, digest in ledger['status_evidence_sha256'].items():
        assert bench.digest(archive / name) == digest, name
    for name, digest in ledger['preserved_artifacts'].items():
        assert bench.digest(run / name) == digest, name
    for item in ledger['superseded_transport_reports']:
        original = archive / item['archive_path']
        assert bench.digest(original) == item['sha256']
        assert json.loads(original.read_text())['status'] == 'remote_error'
    return ledger



def run(run):
    ledger = verify(run)
    config = json.loads((run / 'manifest.json').read_text())['configuration']
    tasks = suite.load_tasks()
    assert suite.configuration(tasks, config['evaluator_commands']) == config
    jobs = json.loads((run / 'schedule.json').read_text())
    assert jobs == suite.schedule(config['models'])
    commands = ledger['hardware']['commands']
    devices = [RemoteEvaluator(c).device() for c in commands]
    assert devices == json.loads((run / 'devices.json').read_text())
    experiment.saved_json(run / 'recoveries' / LABEL / 'devices.json', devices)
    evaluator = AppendOnlyEvaluatorPool(commands)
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
            assert item['model'] == recover.MODEL, 'R4 resumes Qwen only'
            todo.append(item)

    def job(item):
        model = by_model[item['model']]
        folder = run / 'episodes' / item['condition'] / model_slug(model['id']) / item['case_id']
        base, protocol = model_route(model, GATEWAY)
        client = recover.new_client(base, model['id'], 'AMD_LLM_GATEWAY_KEY', timeout=300,
            protocol=protocol, token_parameter='max_tokens' if protocol == 'chat_stream' else 'max_completion_tokens',
            auth_header='Ocp-Apim-Subscription-Key', auth_prefix='')
        client = resume.RecoveryJournal(client, folder / 'api-calls', run, ledger)
        result = experiment.run_episode(item['case_id'], tasks[item['case_id']],
                                        item['condition'], client, evaluator, folder)
        value = dict(item, status=result['status'], success=result['success'], attempts=result['attempt_count'])
        print(json.dumps(value), flush=True)
        return value

    def publish(new, errors, paused, active):
        resume.atomic_json(run / 'progress.json', dict(utc=resume.now(), recovery=LABEL,
            completed=len(completed) + len(new), scheduled=len(jobs), errors=errors,
            paused_models=paused, active=active, results=completed + new))

    new, errors, paused = resume.execute_queues(todo, job, publish,
        workers=ledger['workers_per_model'],
        failure_limit=ledger['consecutive_transport_failures_to_pause_model'])
    verify(run)
    if len(completed) + len(new) == len(jobs):
        bench.write_json(run / 'sealed.json', dict(completed=len(jobs), scheduled=len(jobs),
            sealed_at_utc=resume.now(), manifest_sha256=bench.digest(run / 'manifest.json')))
        return 0
    print(json.dumps(dict(status='partial', completed=len(completed) + len(new),
                         errors=errors, paused_models=paused)), flush=True)
    return 2


def collect(run, ledger):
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
    hardware = ledger['hardware']
    remote_archive = hardware['workspace'] + '/gpu-evidence-r4.tar.gz'
    ssh(hardware['host'], ['tar', '-czf', remote_archive, '--exclude=*.so',
                          '-C', hardware['workspace'], 'remote-runs'], timeout=300)
    # Keep an independent R4 archive: older collected evidence remains intact.
    result = ssh(hardware['host'], ['cat', remote_archive], capture_output=True, timeout=300)
    (RESULTS / 'gpu-evidence-r4.tar.gz').write_bytes(result.stdout)


def supervise(run):
    from ablation.report import report
    ledger = verify(run)
    lock = (run / 'supervisor.lock').open('a')
    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    started = resume.now()
    with (run / 'console.log').open('a') as log:
        child = subprocess.Popen([sys.executable, '-m', 'ablation.resume_r4', 'run', '--run', str(run)],
                                 cwd=bench.HERE, stdout=log, stderr=subprocess.STDOUT)
        resume.atomic_json(RESULTS / 'supervisor.json', dict(status='running', recovery=LABEL,
            pid=child.pid, started_utc=started, hardware=ledger['hardware']))
        while child.poll() is None:
            try:
                report(run, RESULTS / 'evaluation')
                if (run / 'progress.json').exists():
                    shutil.copy2(run / 'progress.json', RESULTS / 'progress.json')
            except Exception as exc:
                bench.write_json(RESULTS / 'report-error-r4.json', dict(type=type(exc).__name__, error=str(exc)))
            for _ in range(6):
                if child.poll() is not None:
                    break
                time.sleep(10)
    code = child.returncode
    report(run, RESULTS / 'evaluation')
    resume.atomic_json(RESULTS / 'supervisor.json', dict(status='completed' if code == 0 else 'stopped',
        recovery=LABEL, exit_code=code, started_utc=started, ended_utc=resume.now(), hardware=ledger['hardware']))
    try:
        collect(run, ledger)
    except Exception as exc:
        bench.write_json(RESULTS / 'collection-error-r4.json', dict(type=type(exc).__name__, error=str(exc)))
    if code == 0:
        from ablation.audit import audit
        bench.write_json(RESULTS / 'audit.json', audit(run, require_complete=True))
    try:
        hardware = ledger['hardware']
        container = hardware['container_id']
        top = ssh(hardware['host'], ['docker', 'top', container, '-eo', 'pid,comm'],
                  capture_output=True, text=True, timeout=100).stdout.splitlines()
        assert [line.split()[1:] for line in top[1:]] == [['sleep']], top
        ssh(hardware['host'], ['docker', 'stop', '--time', '5', container],
            capture_output=True, text=True, timeout=100)
        ssh(hardware['host'], ['docker', 'rm', container], capture_output=True, text=True, timeout=100)
        bench.write_json(RESULTS / 'cleanup-r4.json', dict(utc=resume.now(), container_id=container,
            host=hardware['host'], status='removed', persistent_workspace_preserved=True))
    except Exception as exc:
        bench.write_json(RESULTS / 'cleanup-error-r4.json', dict(type=type(exc).__name__, error=str(exc)))
    return code


if __name__ == '__main__':
    install()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['prepare', 'run', 'supervise'])
    parser.add_argument('--run', type=Path, default=RUN)
    parser.add_argument('--hardware', type=Path)
    parser.add_argument('--validation', type=Path)
    args = parser.parse_args()
    if args.action == 'prepare':
        if args.hardware is None or args.validation is None:
            parser.error('prepare requires --hardware and --validation')
        with (args.run / 'supervisor.lock').open('a') as lock:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            value = prepare(args.run, json.loads(args.hardware.read_text()),
                            json.loads(args.validation.read_text()))
            bench.write_json(RESULTS / 'recovery-r4.json', value)
        print(json.dumps(dict(label=value['label'], preserved_artifacts=len(value['preserved_artifacts']),
                             archived_errors=len(value['superseded_transport_reports']))))
    else:
        raise SystemExit(globals()[args.action](args.run))
