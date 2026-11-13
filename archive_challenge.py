#!/usr/bin/env python3
"""Archive a completed challenge run and checksum its publication artifacts.

This performs no model, GPU, or network calls. Run after final collection/audit
and documentation updates. Existing raw model evidence is verified, not replaced.
"""
import argparse
import base64
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import tarfile


ROOT = Path(__file__).resolve().parent


def digest(data):
    return hashlib.sha256(data).hexdigest()


def publish(run, results, credential_env=None):
    seal = json.loads((run / 'sealed.json').read_text())
    audit = json.loads((results / 'evaluation/audit.json').read_text())
    assert seal['completed'] == seal['scheduled'] == audit['episodes_audited'] == 81
    assert audit['remote_reports_verified'] > 0, 'Collect and audit the GPU evidence first'
    secret = os.environ[credential_env].encode() if credential_env else None
    if credential_env:
        assert secret, 'Configured credential is empty'
    needles = (secret, base64.b64encode(secret)) if secret else ()
    scan_count = 0

    def scan(data):
        nonlocal scan_count
        assert not any(key in data for key in needles), 'Credential found; publication blocked'
        scan_count += 1

    model_archive = results / 'model-evidence.tar.gz'
    run_files = sorted(p for p in run.rglob('*') if p.is_file())
    for path in run_files:
        assert not path.is_symlink() and path.suffix not in ('.so', '.pyc')
        scan(path.read_bytes())
    if not model_archive.exists():
        with tarfile.open(model_archive, 'w:gz') as tar:
            for path in run_files:
                tar.add(path, arcname=str(path.relative_to(ROOT)), recursive=False)

    archive_checks = []
    for path in sorted(results.glob('*.tar.gz')):
        members = {}
        with tarfile.open(path, 'r:gz') as tar:
            for member in tar:
                name = PurePosixPath(member.name)
                assert not name.is_absolute() and '..' not in name.parts
                assert member.isfile() or member.isdir(), 'Archive links/devices are not allowed'
                assert not name.name.endswith('.so') and '.so.' not in name.name
                if member.isfile():
                    assert member.name not in members, 'Duplicate archive member'
                    data = tar.extractfile(member).read()
                    scan(data)
                    members[member.name] = digest(data)
        if path == model_archive:
            expected = {str(p.relative_to(ROOT)): digest(p.read_bytes()) for p in run_files}
            assert members == expected, 'Raw model archive differs from the complete saved run'
        archive_checks.append(dict(path=str(path.relative_to(ROOT)), files=len(members),
                                   sha256=digest(path.read_bytes()), safe_members=True,
                                   shared_libraries_absent=True))

    def publication_paths():
        paths = {p for p in results.rglob('*') if p.is_file()
                 and 'collected' not in p.relative_to(results).parts
                 and p.name not in ('artifacts.json', 'artifact-checks.json')}
        paths |= {p for p in (ROOT / 'challenge').rglob('*')
                  if p.suffix in ('.py', '.hip', '.md', '.json')}
        paths |= {p for p in (ROOT / 'packages/mi250-challenge').glob('*/*') if p.is_file()}
        paths |= {ROOT / name for name in ('README.md', 'report_challenge.py',
                                           'audit_challenge.py', 'archive_challenge.py')}
        return paths

    paths = publication_paths()
    for path in paths:
        scan(path.read_bytes())
    checked_at = datetime.now(timezone.utc).isoformat()
    checks = dict(checked_at_utc=checked_at, complete_model_archive='passed',
                  configured_credential_scan='passed' if secret else 'not requested',
                  scanned_files_and_members=scan_count, archives=archive_checks)
    checks_path = results / 'artifact-checks.json'
    checks_path.write_text(json.dumps(checks, indent=2) + '\n')
    paths.add(checks_path)
    manifest = dict(created_at_utc=checked_at, algorithm='sha256',
                    excludes='This manifest itself, ignored extracted evidence, and caches.',
                    files=[dict(path=str(p.relative_to(ROOT)), size_bytes=p.stat().st_size,
                                sha256=digest(p.read_bytes())) for p in sorted(paths)])
    (results / 'artifacts.json').write_text(json.dumps(manifest, indent=2) + '\n')
    print(json.dumps(dict(files=len(paths), archives=len(archive_checks),
                          raw_run_files=len(run_files), credential_scan=checks['configured_credential_scan'])))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', type=Path, default=ROOT / 'runs/challenge-mi250-20261113')
    parser.add_argument('--results', type=Path, default=ROOT / 'results/challenge-mi250-20261113')
    parser.add_argument('--credential-env', help='Check artifacts for the value of this environment variable')
    args = parser.parse_args()
    publish(args.run.resolve(), args.results.resolve(), args.credential_env)
