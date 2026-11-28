"""Recorded HTTP-response recovery, preserving the original request-attempt budget."""
import argparse
import fcntl
import http.client
import json
from pathlib import Path
import shutil
import subprocess
import sys

import bench
from ablation.runner import install
from gateway_sweep import model_slug
from model_client import ModelError
from multi_model import run as original

LABEL = 'http-response-r1'
EVIDENCE = original.OUTPUT / 'recovery-r1'
SOURCE = 'multi_model/resume_r1.py'
FROZEN_VERIFY = original.verify
BASE_CLIENT = original.client


class HTTPResponseClient:
    def __init__(self, client):
        self.client = client

    def complete(self, messages, max_tokens):
        try:
            return self.client.complete(messages, max_tokens)
        except http.client.HTTPException as exc:
            # Exception bodies can contain partial HTTP data. Keep only the
            # class; the journal still records possible billing/unknown usage.
            raise ModelError(f'Model HTTP response failed ({type(exc).__name__}).') from None


def close_interrupted(record, error):
    assert record['status'] == 'inflight'
    assert error['type'] in ('IncompleteRead', 'RemoteDisconnected', 'BadStatusLine')
    return dict(record, status='api_error',
        error=f"Model HTTP response failed ({error['type']}).",
        request_rejected=False, recovery=LABEL, ended_utc=error['utc'],
        recovery_note='The recorded exception confirms this request ended without a complete response. '
            'Original pre-send journal archived; possible billing and unknown usage retained. '
            'This call still consumes one of the original three transport attempts.')


def prepare(run):
    config, _ = FROZEN_VERIFY(run)
    archive = run / 'recoveries' / LABEL
    assert not archive.exists(), 'Recovery already prepared; verify and reuse it'
    progress = json.loads((run / 'progress.json').read_text())
    finished = json.loads((run / 'finished.json').read_text())
    assert not progress['active'] and not finished['all_cells_resolved']
    drain = json.loads((EVIDENCE / 'drain.json').read_text())
    old_process = Path(f"/proc/{drain['driver_allowed_to_drain']}/stat")
    assert not old_process.exists() or old_process.read_text().split()[2] == 'Z', 'Old driver is still active'
    errors = {(e['condition'], model_slug(e['model']), e['case_id']): e
              for e in progress['errors'] if e['type'] in ('IncompleteRead', 'RemoteDisconnected', 'BadStatusLine')}
    assert errors, 'No recorded incomplete HTTP response to recover'
    preserved, replacements = {}, []
    for path in sorted((run / 'episodes').rglob('*')):
        if not path.is_file():
            continue
        relative = str(path.relative_to(run))
        if path.name.startswith('call-') and path.suffix == '.json':
            record = json.loads(path.read_text())
            if record['status'] == 'inflight':
                key = tuple(path.relative_to(run / 'episodes').parts[:3])
                assert key in errors, 'Unexplained inflight record; do not retry automatically'
                assert not (run / 'episodes' / Path(*key) / 'result.json').exists()
                replacements.append(dict(path=relative, before_sha256=bench.digest(path),
                    archive='prior-journals/' + relative,
                    replacement=close_interrupted(record, errors[key])))
                continue
        preserved[relative] = bench.digest(path)
    assert len(replacements) == len(errors)
    archive.mkdir(parents=True)
    for name in ['progress.json', 'finished.json', 'console.log']:
        shutil.copy2(run / name, archive / name)
    for name in ['supervisor.json', 'progress.json', 'finished.json']:
        if (original.OUTPUT / name).exists():
            shutil.copy2(original.OUTPUT / name, EVIDENCE / ('before-' + name))
    for item in replacements:
        destination = archive / item['archive']
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(run / item['path'], destination)
    ledger = dict(utc=original.now(), label=LABEL,
        source_commit=subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=bench.HERE, text=True).strip(),
        original_manifest_sha256=bench.digest(run / 'manifest.json'),
        operational_source_sha256={SOURCE: bench.digest(bench.HERE / SOURCE)},
        preserved_artifact_sha256=preserved, interrupted_calls=replacements,
        prior_progress_sha256=bench.digest(archive / 'progress.json'),
        completed_at_preparation=progress['completed'],
        transport_attempts_per_request=config['transport_attempts'],
        policy='Classify HTTPException as transport failure. No new request allowance; '
            'existing completed/empty responses replay, exhausted requests remain exhausted, '
            'and all previous scores, patches, prompts and GPU reports are preserved. '
            'The only corrected journal records are proven ended HTTP-response failures, '
            'whose original inflight bytes are archived. Other models continue independently.')
    bench.write_json(archive / 'ledger.json', ledger)
    shutil.copy2(archive / 'ledger.json', EVIDENCE / 'ledger.json')
    for item in replacements:
        bench.write_json(run / item['path'], item['replacement'])
    verify(run)
    return ledger


def verify(run):
    config, tasks = FROZEN_VERIFY(run)
    archive = run / 'recoveries' / LABEL
    ledger = json.loads((archive / 'ledger.json').read_text())
    assert bench.digest(run / 'manifest.json') == ledger['original_manifest_sha256']
    assert config['transport_attempts'] == ledger['transport_attempts_per_request']
    assert bench.digest(archive / 'progress.json') == ledger['prior_progress_sha256']
    for name, digest in ledger['operational_source_sha256'].items():
        assert bench.digest(bench.HERE / name) == digest
    for name, digest in ledger['preserved_artifact_sha256'].items():
        assert bench.digest(run / name) == digest, name
    for item in ledger['interrupted_calls']:
        assert bench.digest(archive / item['archive']) == item['before_sha256']
        assert json.loads((run / item['path']).read_text()) == item['replacement']
    return config, tasks


def run_jobs(run):
    verify(run)
    original.client = lambda model: HTTPResponseClient(BASE_CLIENT(model))
    original.verify = verify
    return original.run_jobs(run)


def supervise(run):
    config, _ = verify(run)
    with (run / 'supervisor.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        started = original.now()
        with (run / 'recoveries' / LABEL / 'console.log').open('a') as log:
            child = subprocess.Popen([sys.executable, '-m', 'multi_model.resume_r1', 'run', '--run', str(run)],
                cwd=bench.HERE, stdout=log, stderr=subprocess.STDOUT)
            status = dict(status='running', recovery=LABEL, pid=child.pid, started_utc=started)
            original.atomic(original.OUTPUT / 'supervisor.json', status)
            original.atomic(EVIDENCE / 'supervisor.json', status)
            code = child.wait()
        status = dict(status='finished' if code == 0 else 'stopped', recovery=LABEL,
            exit_code=code, started_utc=started, ended_utc=original.now())
        original.atomic(original.OUTPUT / 'supervisor.json', status)
        original.atomic(EVIDENCE / 'supervisor.json', status)
        shutil.copy2(run / 'recoveries' / LABEL / 'console.log', EVIDENCE / 'console.log')
        original.cleanup(config)
        return code


if __name__ == '__main__':
    install()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['prepare', 'run', 'supervise'])
    parser.add_argument('--run', type=Path, default=original.RUN)
    args = parser.parse_args()
    if args.action == 'prepare':
        value = prepare(args.run)
        print(json.dumps(dict(completed_preserved=value['completed_at_preparation'],
            artifacts_preserved=len(value['preserved_artifact_sha256']),
            interrupted_calls_closed=len(value['interrupted_calls']), new_transport_allowance=0)))
    elif args.action == 'run':
        sys.exit(run_jobs(args.run))
    else:
        sys.exit(supervise(args.run))
