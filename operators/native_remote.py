#!/usr/bin/env python3
"""Stage and collect this isolated MI250 improvement run over cached SSH access."""
import argparse
import hashlib
import json
from pathlib import Path
import shlex
import subprocess
import tarfile

ROOT = Path(__file__).resolve().parents[1]
HOST = 'shijyang@smci250-ccs-aus-c20-23.cs-aus.dcgpu'
REMOTE = '/mnt/groupstorage/primus-safe-k8s/shijyang/amd-debug-native-20261112'
IMAGE = 'sha256:c45bc3e84d4c3f6839fdf84a4f4a66958665ab4290c24a1cc3a8dd99375e6a2d'
RESULTS = ROOT/'results/native-mi250-20261112'
CONTAINER = 'amd-debug-native-20261112'


def ssh(arguments, **kwargs):
    return subprocess.run(['ssh', '-q', '-o', 'BatchMode=yes', HOST, shlex.join(arguments)],
                          check=True, **kwargs)


def stage(label):
    paths = set(ROOT.glob('*.py')) | set((ROOT/'operators').rglob('*.py'))
    paths |= set((ROOT/'operators').rglob('*.hip')) | set((ROOT/'tests').glob('*.py'))
    paths |= {ROOT/'bridge.hip.cpp', ROOT/'research/amd-prs-expanded-20261111/catalog.json'}
    archive = RESULTS/f'source-{label}.tar.gz'
    if archive.exists():
        raise FileExistsError(archive)
    with tarfile.open(archive, 'w:gz') as tar:
        for path in sorted(paths):
            tar.add(path, arcname=str(path.relative_to(ROOT)))
    manifest = {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(paths)}
    (RESULTS/f'source-{label}.json').write_text(json.dumps(manifest, indent=2)+'\n')
    ssh(['mkdir', '-p', REMOTE])
    subprocess.run(['scp', '-q', str(archive), f'{HOST}:{REMOTE}/source-{label}.tar.gz'], check=True)
    ssh(['tar', '-xzf', f'{REMOTE}/source-{label}.tar.gz', '-C', REMOTE])


def start():
    result = ssh(['docker', 'run', '-d', '--name', CONTAINER, '--user', '14104:14104',
                  '--group-add', '44', '--group-add', '109', '--device', '/dev/kfd', '--device', '/dev/dri',
                  '--memory', '16g', '--cpus', '8', '--shm-size', '512m', '--network', 'none',
                  '-e', 'ROCR_VISIBLE_DEVICES=0', '-e', 'XDG_CACHE_HOME=/tmp/native-cache',
                  '-v', f'{REMOTE}:/workspace', '-w', '/workspace', IMAGE,
                  'sleep', '7200'], capture_output=True, text=True)
    (RESULTS/'container.json').write_text(json.dumps(dict(container=CONTAINER,
        id=result.stdout.strip(), image=IMAGE, remote=REMOTE), indent=2)+'\n')
    print(result.stdout)


def collect(label):
    remote_archive = f'{REMOTE}/evidence-{label}.tar.gz'
    paths = ['corpus-native/validation', 'run-records', 'environment-details.json']
    if label == 'final':
        paths += ['native-checks', 'native-stress', 'native-isa', 'remote-runs', 'corpus-native/cache']
    ssh(['tar', '-czf', remote_archive, '--exclude=*.so', '-C', REMOTE,
         *paths])
    local = RESULTS/f'evidence-{label}.tar.gz'
    subprocess.run(['scp', '-q', f'{HOST}:{remote_archive}', str(local)], check=True)
    with tarfile.open(local) as tar:
        tar.extractall(ROOT if label != 'final' else RESULTS/'collected', filter='data')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('action', choices=['stage', 'start', 'exec', 'collect', 'stop'])
    p.add_argument('--label', default='a1')
    p.add_argument('command', nargs='*')
    a = p.parse_args()
    RESULTS.mkdir(parents=True, exist_ok=True)
    if a.action == 'stage': stage(a.label)
    elif a.action == 'start': start()
    elif a.action == 'exec': ssh(['docker', 'exec', CONTAINER]+a.command)
    elif a.action == 'collect': collect(a.label)
    elif a.action == 'stop': ssh(['docker', 'rm', '-f', CONTAINER])
