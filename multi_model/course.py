"""Eight-model course panel: reuse three baseline models and continue five additions."""
import argparse
from collections import Counter
import copy
import fcntl
import json
from pathlib import Path
import shutil
import subprocess
import sys

import bench
from ablation.runner import install
from gateway_sweep import model_slug
from multi_model import run as engine
from multi_model.client import client as base_client
from multi_model.resume_r1 import HTTPResponseClient

PARENT = engine.RUN
RUN = bench.HERE / 'runs/course-mi250-20261127'
OUTPUT = bench.HERE / 'results/course-mi250-20261127'
ADDITIONS = ['gpt-5.5', 'gemini-3.8-flash', 'DeepSeek-V4-Pro',
             'Kimi-K3.1-Pro', 'Claude-Haiku-4-5']
BASE_VERIFY = engine.verify


def adopt(parent, run, models):
    """Copy selected histories; cancellation consumes, rather than resets, a retry."""
    slugs = {model_slug(m) for m in models}
    source_files, preserved, resolved = {}, {}, []
    complete = 0
    for folder in sorted((parent / 'episodes').glob('*/*/*')):
        if not folder.is_dir() or folder.parent.name not in slugs:
            continue
        destination = run / folder.relative_to(parent)
        shutil.copytree(folder, destination)
        complete += int((folder / 'result.json').exists())
        for source in sorted(folder.rglob('*')):
            if not source.is_file():
                continue
            relative = str(source.relative_to(parent))
            source_files[relative] = bench.digest(source)
            target = run / relative
            if source.name.startswith('call-') and source.suffix == '.json':
                value = json.loads(source.read_text())
                if value['status'] == 'inflight':
                    assert not (folder / 'result.json').exists()
                    archive = run / 'adoption/prior-calls' / relative
                    archive.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(source, archive)
                    replacement = dict(value, status='api_error', interrupted_by_user=True,
                        request_rejected=False, resolution_utc=engine.now(),
                        error='User cancelled the parent sweep; response and billing are unknown.',
                        recovery_note='Original journal retained in parent and adoption archive. '
                            'This interrupted call consumes an original transport attempt. '
                            'No completed response or repair is resampled; no extra attempts granted.')
                    bench.write_json(target, replacement)
                    resolved.append(dict(path=relative, archive=str(archive.relative_to(run)),
                        original_sha256=source_files[relative], replacement=replacement))
                    continue
            preserved[relative] = bench.digest(target)
    return dict(source_files=source_files, preserved_copies=preserved,
                interrupted_calls=resolved, completed_reused=complete)


def freeze(run):
    assert not run.exists(), 'Course run is already frozen'
    old, _ = BASE_VERIFY(PARENT)
    stop = engine.OUTPUT / 'course-scope-stop/stop.json'
    assert json.loads(stop.read_text())['status'] == 'cancelled_by_user_scope'
    assert json.loads((engine.OUTPUT / 'supervisor.json').read_text())['status'] == 'cancelled_by_user_scope'
    run.mkdir(parents=True)
    adoption = adopt(PARENT, run, ADDITIONS)
    adoption.update(parent_run=str(PARENT.relative_to(bench.HERE)),
        parent_manifest_sha256=bench.digest(PARENT / 'manifest.json'),
        stop_record=str(stop.relative_to(bench.HERE)), stop_sha256=bench.digest(stop))
    bench.write_json(run / 'adoption/ledger.json', adoption)
    shutil.copy2(PARENT / 'tasks.json', run / 'tasks.json')
    jobs = [j for j in json.loads((PARENT / 'schedule.json').read_text()) if j['model'] in ADDITIONS]
    bench.write_json(run / 'schedule.json', jobs)
    config = copy.deepcopy(old)
    config.update(version='wavefix-course-panel-v1',
        models=[next(m for m in old['models'] if m['id'] == name) for name in ADDITIONS],
        course_panel=old['reused_models']['models'] + ADDITIONS,
        global_workers=10, workers_per_model=2,
        max_output_tokens_by_model={name: 16384 for name in ADDITIONS},
        routes={name: old['routes'][name] for name in ADDITIONS},
        budget_note='All eight selected models retain the original 16,384-output-token cap.',
        tasks_file_sha256=bench.digest(run / 'tasks.json'),
        schedule_sha256=bench.digest(run / 'schedule.json'),
        adoption_sha256=bench.digest(run / 'adoption/ledger.json'),
        selection_note='A course-sized panel selected after the broad pilot for family coverage, '
            'standard-budget compatibility and usable endpoints. This is not a blind model sample. '
            'The three original models and every completed selected-model outcome are reused.',
        interpretation='Eight Gateway deployments, 81 unchanged tasks, four unchanged policies, '
            '2,592 total episodes including 972 baseline episodes. Continue only five added models '
            'on the same two MI250 evaluators. No new benchmark tasks or cross-architecture evaluation.')
    for name in ['multi_model/course.py', 'multi_model/resume_r1.py']:
        config['source_sha256'][name] = bench.digest(bench.HERE / name)
    manifest = dict(frozen_at_utc=engine.now(), source_commit=subprocess.check_output(
        ['git', 'rev-parse', 'HEAD'], cwd=bench.HERE, text=True).strip(), configuration=config)
    bench.write_json(run / 'manifest.json', manifest)
    OUTPUT.mkdir(exist_ok=True)
    shutil.copy2(run / 'manifest.json', OUTPUT / 'manifest.json')
    shutil.copy2(run / 'adoption/ledger.json', OUTPUT / 'adoption.json')
    verify(run)
    return dict(panel=config['course_panel'], total_panel_episodes=2592,
        addition_episodes=len(jobs), completed_reused=adoption['completed_reused'],
        interrupted_calls=len(adoption['interrupted_calls']), global_workers=10,
        gpu_slots=len(config['devices']))


def verify(run):
    config, tasks = BASE_VERIFY(run)
    ledger_path = run / 'adoption/ledger.json'
    assert bench.digest(ledger_path) == config['adoption_sha256']
    ledger = json.loads(ledger_path.read_text())
    parent = bench.HERE / ledger['parent_run']
    assert bench.digest(parent / 'manifest.json') == ledger['parent_manifest_sha256']
    assert bench.digest(bench.HERE / ledger['stop_record']) == ledger['stop_sha256']
    for name, digest in ledger['source_files'].items():
        assert bench.digest(parent / name) == digest, name
    for name, digest in ledger['preserved_copies'].items():
        assert bench.digest(run / name) == digest, name
    for item in ledger['interrupted_calls']:
        assert bench.digest(run / item['archive']) == item['original_sha256']
        assert json.loads((run / item['path']).read_text()) == item['replacement']
    assert [m['id'] for m in config['models']] == ADDITIONS
    return config, tasks


def bind():
    engine.OUTPUT = OUTPUT
    engine.verify = verify
    engine.client = lambda model: HTTPResponseClient(base_client(model))


def supervise(run):
    config, _ = verify(run)
    with (run / 'supervisor.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        started = engine.now()
        with (run / 'console.log').open('a') as log:
            child = subprocess.Popen([sys.executable, '-m', 'multi_model.course', 'run', '--run', str(run)],
                cwd=bench.HERE, stdout=log, stderr=subprocess.STDOUT)
            engine.atomic(OUTPUT / 'supervisor.json', dict(status='running', pid=child.pid, started_utc=started))
            code = child.wait()
        engine.atomic(OUTPUT / 'supervisor.json', dict(status='finished' if code == 0 else 'stopped',
            exit_code=code, started_utc=started, ended_utc=engine.now()))
        shutil.copy2(run / 'console.log', OUTPUT / 'console.log')
        engine.cleanup(config)
        return code


def audit(run, output):
    from multi_model import audit as checker
    checker.verify = verify
    result = checker.audit(run)
    bench.write_json(output, result)
    return {k:v for k,v in result.items() if k != 'audited_artifact_sha256'}


def status(run):
    """Read the two saved progress records without API, SSH, or GPU calls."""
    config = json.loads((run / 'manifest.json').read_text())['configuration']
    baseline = bench.HERE / config['reused_models']['run']
    old = json.loads((baseline / 'progress.json').read_text())
    new = json.loads((run / 'progress.json').read_text())
    completed = Counter(row['model'] for row in old['results'])
    for row in new['by_model_condition']:
        completed[row['model']] += row.get('completed', 0)
    active = Counter(row['model'] for row in old['active'] + new['active'])
    total = old['completed'] + new['completed']
    return dict(updated_utc=dict(baseline=old['utc'], additions=new['utc']),
        completed=total, scheduled=2592, unscored=new['unscored'],
        remaining_unresolved=2592-total-new['unscored'], active=sum(active.values()),
        paused_models=old['paused_models'] + new['paused_models'],
        error_counts=dict(baseline=len(old['errors']), additions=len(new['errors'])),
        by_model=[dict(model=m, completed=completed[m], scheduled=324, active=active[m])
                  for m in config['course_panel']],
        note='Saved progress does not establish process liveness. Partial results are not a model ranking.')


if __name__ == '__main__':
    install()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['freeze', 'run', 'supervise', 'audit', 'status'])
    parser.add_argument('--run', type=Path, default=RUN)
    args = parser.parse_args()
    if args.action == 'freeze':
        print(json.dumps(freeze(args.run)))
    elif args.action == 'audit':
        print(json.dumps(audit(args.run, OUTPUT / 'audit.json')))
    elif args.action == 'status':
        print(json.dumps(status(args.run), indent=2))
    else:
        bind()
        sys.exit(engine.run_jobs(args.run) if args.action == 'run' else supervise(args.run))
