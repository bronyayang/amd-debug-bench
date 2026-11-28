"""Read-only overnight health checks for the currently selected MI250 course panel.

This observer never sends model requests, restarts evaluation controllers, changes
retry budgets, or alters GPU containers. The existing runners own recovery.
"""
import argparse
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import fcntl
import json
from pathlib import Path
import shutil
import time

import bench
from gateway_sweep import model_slug
from multi_model import course
from multi_model import panel
from multi_model.prepare_fleet import ssh
from multi_model.run import atomic

OUTPUT = course.OUTPUT / 'monitoring'
BASELINE = bench.HERE / 'runs/ablation-mi250-20261118'
BASE_OUTPUT = bench.HERE / 'results/ablation-mi250-20261118'


def read(path):
    # Some historical publishers write in place. A partial file is not a result.
    for retry in range(3):
        try:
            return json.loads(path.read_text())
        except json.JSONDecodeError:
            if retry == 2:
                raise
            time.sleep(0.05)


def utc(seconds):
    return datetime.fromtimestamp(seconds, timezone.utc).isoformat()


def timestamp(value):
    return datetime.fromisoformat(value).timestamp()


def process(pid, module, action):
    if not pid:
        return dict(pid=pid, matches=False)
    try:
        root = Path('/proc') / str(pid)
        argv = (root / 'cmdline').read_bytes().decode().split('\0')
        fields = dict(line.split(':', 1) for line in (root / 'status').read_text().splitlines())
        index = argv.index('-m')
        return dict(pid=pid, parent=int(fields['PPid']), state=fields['State'].strip(),
                    matches=argv[index+1:index+3] == [module, action])
    except (OSError, ValueError, KeyError):
        return dict(pid=pid, matches=False)


def projection(times, now, started, completed, scheduled=324):
    """Exclude adopted results before launch and use at most one hour of arrivals."""
    start = max(started, now - 3600)
    seconds = max(0, now - start)
    recent = sum(start <= value <= now for value in times)
    rate = recent * 3600 / seconds if seconds >= 300 and recent >= 2 else None
    hours = 0 if completed == scheduled else (scheduled-completed)/rate if rate else None
    return dict(window_seconds=round(seconds), window_completions=recent,
                episodes_per_hour=round(rate, 2) if rate else None,
                remaining_hours=round(hours, 2) if hours is not None else None)


def group_snapshot(name, run, output, module, models, hardware, now):
    progress = read(run / 'progress.json')
    supervisor = read(output / 'supervisor.json')
    driver = process(supervisor.get('pid'), module, 'run')
    parent = process(driver.get('parent'), module, 'supervise')
    started = timestamp(supervisor['started_utc'])
    arrivals = defaultdict(list)
    for path in (run / 'episodes').glob('*/*/*/result.json'):
        try:
            if read(path)['status'] == 'completed':
                arrivals[path.parent.parent.name].append(path.stat().st_mtime)
        except json.JSONDecodeError:
            continue
    selected = set(models)
    schedule = read(run/'schedule.json')
    scheduled = Counter(item['model'] for item in schedule if item['model'] in selected)
    active_items = [item for item in progress['active'] if item['model'] in selected]
    active = Counter(item['model'] for item in active_items)
    rows = []
    for model in models:
        times = arrivals[model_slug(model)]
        rows.append(dict(model=model, group=name, completed=len(times), scheduled=scheduled[model],
            active=active[model], last_completion_age_seconds=round(now-max(times)) if times else None,
            **projection(times, now, started, len(times), scheduled[model])))
    episodes = []
    for item in active_items:
        folder = run/'episodes'/item['condition']/model_slug(item['model'])/item['case_id']
        files = [p for p in folder.rglob('*') if p.is_file()]
        calls = []
        for p in folder.glob('api-calls/*/call-*.json'):
            try:
                record = read(p)
            except json.JSONDecodeError:
                continue
            if record['status'] == 'inflight':
                calls.append(dict(path=str(p.relative_to(folder)),
                    age_seconds=round(now-timestamp(record['utc']))))
        episodes.append(dict(item, inflight=calls,
            artifact_age_seconds=round(now-max(p.stat().st_mtime for p in files)) if files else None))
    completed = sum(row['completed'] for row in rows)
    unscored = sum(len(list((run/'episodes').glob('*/'+model_slug(m)+'/*/unscored.json')))
                   for m in selected)
    resolved = completed + unscored >= sum(scheduled.values())
    return dict(name=name, completed=completed, scheduled=sum(scheduled.values()),
        unscored=unscored, resolved=resolved,
        heartbeat_age_seconds=round(now-timestamp(progress['utc'])),
        supervisor_state=supervisor['status'], driver=driver, supervisor=parent,
        paused_models=[m for m in progress['paused_models'] if m in selected],
        errors=sum(e.get('model') in selected or not e.get('model') for e in progress['errors']),
        models=rows, episodes=episodes, hardware=hardware)


def remote_check(hardware):
    assert 'smci250-' in hardware['host'], 'This monitor is restricted to MI250'
    script = '''
import json,os,subprocess
from pathlib import Path
record=json.loads(subprocess.check_output(['docker','inspect','--format',
    '{{json .State}}',HARDWARE['container_id']],text=True,timeout=15))
image=subprocess.check_output(['docker','inspect','--format','{{.Image}}',
    HARDWARE['container_id']],text=True,timeout=15).strip()
top=subprocess.check_output(['docker','top',HARDWARE['container_id'],'-eo',
    'pid,etimes,comm'],text=True,timeout=15).splitlines()
cards=json.loads(subprocess.check_output(['rocm-smi','--showuse','--showmeminfo',
    'vram','--json'],text=True,timeout=20))
space=os.statvfs(HARDWARE['workspace'])
print(json.dumps(dict(running=record['Running'],oom_killed=record['OOMKilled'],
    image_matches=image==HARDWARE['image'],driver_loaded=Path('/sys/module/amdgpu').exists(),
    gpu={str(i):cards.get('card'+str(i)) for i in HARDWARE['gpus']},processes=top,
    free_bytes=space.f_bavail*space.f_frsize)))
'''
    base = dict(host=hardware['host'], container_id=hardware['container_id'], gpus=hardware['gpus'])
    try:
        response = ssh(hardware['host'], ['python3', '-'],
            input='HARDWARE=' + repr(hardware) + '\n' + script,
            capture_output=True, text=True, timeout=45)
        return dict(base, checked=True, **json.loads(response.stdout))
    except Exception as exc:
        # Do not publish arbitrary remote output, argv, environments, or secrets.
        return dict(base, checked=False, error_type=type(exc).__name__)


def problems(groups, workers, local_free):
    issues = []
    for group in groups:
        if group['resolved']:
            continue  # Successfully released containers are expected.
        def issue(code, **details):
            issues.append(dict(code=code, group=group['name'], **details))
        if not group['driver']['matches'] or not group['supervisor']['matches']:
            issue('controller_not_live')
        if group['heartbeat_age_seconds'] > 180:
            issue('stale_progress', age_seconds=group['heartbeat_age_seconds'])
        if group['paused_models']:
            issue('models_paused', models=group['paused_models'])
        if group['errors']:
            issue('reported_episode_errors', count=group['errors'])
        for row in group['models']:
            age = row['last_completion_age_seconds']
            if row['active'] and age is not None and age > 1800:
                issue('model_no_recent_completion', model=row['model'], age_seconds=age)
        for episode in group['episodes']:
            age = episode['artifact_age_seconds']
            if age is not None and age > 1200:
                issue('episode_no_recent_activity', model=episode['model'], case_id=episode['case_id'])
            for call in episode['inflight']:
                if call['age_seconds'] > 900:
                    issue('long_api_request', model=episode['model'], case_id=episode['case_id'],
                          age_seconds=call['age_seconds'])
    for worker in workers:
        ok = worker['checked'] and all(worker[k] for k in ['running', 'image_matches', 'driver_loaded'])
        if not ok or worker.get('oom_killed') or not all(worker.get('gpu', {}).values()):
            issues.append(dict(code='gpu_worker_unhealthy', host=worker['host'],
                               container_id=worker['container_id']))
        if worker.get('free_bytes', 10*2**30) < 5*2**30:
            issues.append(dict(code='remote_storage_low', host=worker['host']))
    if local_free < 5*2**30:
        issues.append(dict(code='local_storage_low'))
    return issues


def snapshot():
    now = time.time()
    config = read(course.RUN/'manifest.json')['configuration']
    selection = panel.load()
    selected = set(selection['models'])
    baseline_hw = read(BASELINE/'recoveries/qwen-transport-r4/ledger.json')['hardware']
    groups = [group_snapshot('baseline', BASELINE, BASE_OUTPUT, 'ablation.resume_r4',
                  [m for m in config['reused_models']['models'] if m in selected], [baseline_hw], now),
              group_snapshot('additions', course.RUN, course.OUTPUT, 'multi_model.course',
                  [m['id'] for m in config['models'] if m['id'] in selected], config['hardware'], now)]
    needed = [h for group in groups if not group['resolved'] for h in group['hardware']]
    with ThreadPoolExecutor(max_workers=3) as pool:
        workers = list(pool.map(remote_check, needed))
    rows = [row for group in groups for row in group['models']]
    pending = [row['remaining_hours'] for row in rows if row['completed'] < row['scheduled']]
    eta = max(pending, default=0) if all(value is not None for value in pending) else None
    if any(not g['resolved'] and (not g['driver']['matches'] or
           not g['supervisor']['matches'] or g['paused_models']) for g in groups):
        eta = None  # A paused/dead controller has no meaningful finish projection.
    free = shutil.disk_usage(bench.HERE).free
    issues = problems(groups, workers, free)
    return dict(utc=utc(now), health='attention_needed' if issues else 'healthy',
        completed=sum(g['completed'] for g in groups), scheduled=sum(g['scheduled'] for g in groups),
        panel_sha256=bench.digest(panel.SELECTION), excluded_models=selection['excluded_models'],
        unscored=sum(g['unscored'] for g in groups), active=sum(len(g['episodes']) for g in groups),
        all_resolved=all(g['resolved'] for g in groups),
        projected_remaining_hours=eta, projected_finish_utc=utc(now+eta*3600) if eta is not None else None,
        projection_note='Recent observed throughput, not a guarantee; adopted results before launch are excluded.',
        local_free_bytes=free, models=rows, groups=groups, workers=workers, issues=issues)


def publish(value):
    OUTPUT.mkdir(exist_ok=True)
    atomic(OUTPUT/'health.json', value)
    with (OUTPUT/'history.jsonl').open('a') as stream:
        stream.write(json.dumps({k:v for k,v in value.items() if k not in ['groups', 'workers']})+'\n')
    if value['issues']:
        with (OUTPUT/'alerts.jsonl').open('a') as stream:
            stream.write(json.dumps(dict(utc=value['utc'], issues=value['issues']))+'\n')
    lines = ['# WaveFix live health', '', f"Checked: {value['utc']}", '',
        f"Health: **{value['health']}**; {value['completed']}/{value['scheduled']:,} completed; {value['active']} active.", '',
        '| Model | Completed | Active | Recent episodes/hour | Estimated hours remaining |',
        '|---|---:|---:|---:|---:|']
    for row in value['models']:
        rate = row['episodes_per_hour'] if row['episodes_per_hour'] is not None else '—'
        hours = row['remaining_hours'] if row['remaining_hours'] is not None else 'unknown'
        lines.append(f"| {row['model']} | {row['completed']}/{row['scheduled']} | {row['active']} | "
                     f"{rate} | {hours} |")
    lines += ['', value['projection_note'], '',
        'The monitor records incidents locally. Existing runners handle bounded API/GPU retries. '
        'It does not change requests, scores, retry budgets, or containers.', '']
    lines.extend('- ' + json.dumps(issue) for issue in value['issues'])
    temporary = OUTPUT/'health.tmp.md'
    temporary.write_text('\n'.join(lines).rstrip()+'\n')
    temporary.replace(OUTPUT/'health.md')
    print(json.dumps({k:value[k] for k in ['utc', 'health', 'completed', 'active', 'projected_remaining_hours']}), flush=True)


def main(watch):
    OUTPUT.mkdir(exist_ok=True)
    course.install()
    course.verify(course.RUN)
    from ablation.resume_r4 import verify as verify_baseline
    verify_baseline(BASELINE)
    if not watch:
        publish(snapshot())
        return
    with (OUTPUT/'watch.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        launch = read(OUTPUT/'launch.json')
        deadline = timestamp(launch['deadline_utc'])
        while time.time() < deadline:
            try:
                value = snapshot()
                publish(value)
                if value['all_resolved']:
                    course.audit(course.RUN, OUTPUT/'final-course-audit.json')
                    atomic(OUTPUT/'finished.json', dict(utc=utc(time.time()), status='completed',
                        completed=value['completed'], unscored=value['unscored']))
                    return
            except Exception as exc:
                # The next poll remains scheduled even when a transient read/probe fails.
                event = dict(utc=utc(time.time()), status='monitor_check_error', error_type=type(exc).__name__)
                atomic(OUTPUT/'check-error.json', event)
                with (OUTPUT/'alerts.jsonl').open('a') as stream:
                    stream.write(json.dumps(event)+'\n')
                print(json.dumps(event), flush=True)
            target = min(time.time()+launch['interval_seconds'], deadline)
            while time.time() < target:
                time.sleep(max(0, min(10, target-time.time())))
        atomic(OUTPUT/'finished.json', dict(utc=utc(time.time()), status='monitoring_window_ended'))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['once', 'watch'])
    main(parser.parse_args().action == 'watch')
