#!/usr/bin/env python3
"""Stage, check, collect, and clean up this evaluation's isolated MI250 worker."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import shlex
import subprocess
import tarfile

ROOT = Path(__file__).resolve().parent
HOST = 'shijyang@smci250-ccs-aus-c20-23.cs-aus.dcgpu'
REMOTE = '/mnt/groupstorage/primus-safe-k8s/shijyang/amd-debug-evaluation-20261112'
CONTAINER = 'amd-debug-evaluation-20261112'
IMAGE = 'sha256:c45bc3e84d4c3f6839fdf84a4f4a66958665ab4290c24a1cc3a8dd99375e6a2d'
RESULTS = ROOT/'results/evaluation-mi250-20261112'
RUN = ROOT/'runs/evaluation-mi250-20261112'
COMMANDS = ROOT/'evaluation-commands.local.json'


def ssh(args, **kwargs):
    return subprocess.run(['ssh', '-q', '-o', 'BatchMode=yes', '-o', 'ConnectTimeout=20', HOST,
                           shlex.join(args)], check=True, **kwargs)


def prepare():
    import bench
    RESULTS.mkdir(parents=True, exist_ok=True)
    paths = set(ROOT.glob('*.py')) | set((ROOT/'operators').rglob('*.hip'))
    paths |= {ROOT/'bridge.hip.cpp', ROOT/'research/amd-prs-expanded-20261111/catalog.json'}
    paths |= {ROOT/'results/native-mi250-20261112/environment-details.json'}
    archive = RESULTS/'worker-source.tar.gz'
    assert not archive.exists(), 'Refuse to overwrite existing source snapshot'
    with tarfile.open(archive, 'w:gz') as tar:
        for path in sorted(paths):
            tar.add(path, arcname=str(path.relative_to(ROOT)))
    bench.write_json(RESULTS/'worker-source.json', {str(p.relative_to(ROOT)): bench.digest(p) for p in sorted(paths)})
    ssh(['mkdir', REMOTE])
    subprocess.run(['scp', '-q', str(archive), f'{HOST}:{REMOTE}/worker-source.tar.gz'], check=True)
    ssh(['tar', '-xzf', f'{REMOTE}/worker-source.tar.gz', '-C', REMOTE])
    result = ssh(['docker', 'run', '-d', '--name', CONTAINER, '--user', '14104:14104',
                  '--group-add', '44', '--group-add', '109', '--device', '/dev/kfd', '--device', '/dev/dri',
                  '--memory', '64g', '--cpus', '24', '--shm-size', '1g', '--network', 'none',
                  '-e', 'XDG_CACHE_HOME=/tmp/eval-cache', '-e', 'OMP_NUM_THREADS=1',
                  '-v', f'{REMOTE}:/workspace', '-w', '/workspace', IMAGE, 'sleep', '43200'], capture_output=True, text=True)
    bench.write_json(RESULTS/'container.json', dict(container=CONTAINER, id=result.stdout.strip(), image=IMAGE, remote=REMOTE))
    commands = [['ssh', '-q', '-o', 'BatchMode=yes', '-o', 'ConnectTimeout=20', HOST,
                 shlex.join(['docker', 'exec', '-i', '-e', f'ROCR_VISIBLE_DEVICES={i}', CONTAINER,
                             'timeout', '--kill-after=5s', '170s', 'python3', 'remote_worker.py'])] for i in range(6)]
    bench.write_json(COMMANDS, commands)


def preflight():
    import bench
    import harness
    from remote_evaluator import RemoteEvaluator
    script = '''import torch,json,hashlib,pathlib,subprocess
ref=json.loads(pathlib.Path('results/native-mi250-20261112/environment-details.json').read_text())
assert torch.__version__==ref['torch'] and torch.version.hip==ref['hip_runtime']
headers={p:hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest() for p in ref['headers_sha256']}
assert headers==ref['headers_sha256']
dev=[]
for i in range(6):
 p=torch.cuda.get_device_properties(i); free,total=torch.cuda.mem_get_info(i)
 assert free>=12*1024**3 and p.gcnArchName.startswith('gfx90a')
 dev.append(dict(slot=i,gpu=str(p),free_bytes=free,total_bytes=total))
print(json.dumps(dict(torch=torch.__version__,hip=torch.version.hip,devices=dev,headers_verified=len(headers))))
'''
    result = ssh(['docker', 'exec', CONTAINER, 'python3', '-c', script], capture_output=True, text=True)
    bench.write_json(RESULTS/'environment.json', json.loads(result.stdout))
    commands = json.loads(COMMANDS.read_text())
    def probe(index):
        cid = 'amd065' if index == 0 else 'amd001'
        folder = RESULTS/'preflight'/f'gpu-{index}'
        folder.mkdir(parents=True, exist_ok=False)
        candidate = folder/'healthy.hip'
        candidate.write_text(bench.CASES[cid]['source'])
        report = RemoteEvaluator(commands[index])(cid, candidate, folder/'report.json', 'all')
        assert harness.passed(report, cid, 'all'), (index, cid, report.get('status'))
        return {'gpu': index, 'case_id': cid, 'passed': True}
    with ThreadPoolExecutor(max_workers=6) as pool:
        probes = list(pool.map(probe, range(6)))
    bench.write_json(RESULTS/'preflight.json', probes)
    print(json.dumps(probes))


def collect():
    archive = f'{REMOTE}/gpu-evidence.tar.gz'
    ssh(['tar', '-czf', archive, '--exclude=*.so', '-C', REMOTE, 'remote-runs'])
    subprocess.run(['scp', '-q', f'{HOST}:{archive}', str(RESULTS/'gpu-evidence.tar.gz')], check=True)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('action', choices=['prepare', 'preflight', 'collect', 'stop'])
    a = p.parse_args()
    if a.action == 'prepare': prepare()
    elif a.action == 'preflight': preflight()
    elif a.action == 'collect': collect()
    else:
        r = ssh(['docker', 'rm', '-f', CONTAINER], capture_output=True, text=True)
        (RESULTS/'cleanup.txt').write_text(r.stdout+r.stderr)
