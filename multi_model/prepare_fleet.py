"""Stage four exclusive evaluator slots with the original MI250 image and checker."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import shlex
import subprocess

import bench
import harness
from ablation import remote, resume, resume_r3
from ablation.runner import CASES, install
from remote_evaluator import RemoteEvaluator

OPTIONS = ['-o', 'BatchMode=yes', '-o', 'ConnectTimeout=30',
           '-o', 'ControlMaster=auto', '-o', 'ControlPersist=600',
           '-o', 'ControlPath=/home/shijyang/.ssh/wavefix-scale-%C',
           '-o', 'ServerAliveInterval=30', '-o', 'ServerAliveCountMax=3']


def ssh(host, argv, **kwargs):
    return subprocess.run(['ssh', '-q', *OPTIONS, host, shlex.join(argv)], check=True, **kwargs)


def main():
    install()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--host', required=True)
    parser.add_argument('--gpus', required=True)
    parser.add_argument('--tag', required=True)
    parser.add_argument('--output', type=Path, default=Path('results/scale-20261127/fleet'))
    args = parser.parse_args()
    gpus = [int(x) for x in args.gpus.split(',')]
    assert len(gpus) == len(set(gpus)) == 4 and all(0 <= x < 8 for x in gpus)
    assert args.tag.replace('-', '').isalnum()
    output = args.output.resolve() / args.tag
    output.mkdir(parents=True, exist_ok=False)
    container = 'wavefix-scale-20261127-' + args.tag
    workspace = '/mnt/groupstorage/primus-safe-k8s/shijyang/wavefix-scale-20261127/' + args.tag
    hashes = json.loads((resume.RESULTS / 'source.json').read_text())
    layers = json.loads((resume.RESULTS / 'evaluator-r2/image-and-occupancy.json').read_text())['export']['layers']
    script = '''
import os,json,subprocess,hashlib
from pathlib import Path
assert Path('/dev/kfd').exists() and Path('/sys/module/amdgpu').exists()
gpu=json.loads(subprocess.check_output(['rocm-smi','--showuse','--showmeminfo','vram','--json'],text=True))
for i in GPUS:
 card=gpu['card'+str(i)]
 assert int(card['GPU use (%)'])==0 and int(card['VRAM Total Used Memory (B)'])<256*2**20, (i,card)
image=json.loads(subprocess.check_output(['docker','image','inspect',IMAGE],text=True))[0]
assert image['Id']==IMAGE and image['RootFS']['Layers']==LAYERS
assert os.statvfs('/tmp').f_bavail*os.statvfs('/tmp').f_frsize>8*2**30
root=Path(WORKSPACE)
root.mkdir(parents=True,exist_ok=False)
assert os.statvfs(root).f_bavail*os.statvfs(root).f_frsize>30*2**30
subprocess.run(['tar','-xzf',ORIGINAL+'/source.tar.gz','-C',str(root)],check=True)
assert all(hashlib.sha256((root/p).read_bytes()).hexdigest()==h for p,h in HASHES.items())
print(json.dumps(dict(image=IMAGE,layers_verified=len(LAYERS),source_hashes_verified=len(HASHES),
 kernel=os.uname().release,driver=Path('/sys/module/amdgpu/version').read_text().strip(),gpu=gpu,
 uid=os.getuid(),gid=os.getgid())))
'''
    values = dict(GPUS=gpus, IMAGE=remote.IMAGE, LAYERS=layers, WORKSPACE=workspace,
                  ORIGINAL=remote.REMOTE, HASHES=hashes)
    prefix = ''.join(k + '=' + repr(v) + '\n' for k, v in values.items())
    result = ssh(args.host, ['python3', '-'], input=prefix + script,
                 capture_output=True, text=True, timeout=150)
    host = json.loads(result.stdout)
    bench.write_json(output / 'host.json', host)
    result = ssh(args.host, ['docker', 'run', '-d', '--name', container,
        '--user', f"{host['uid']}:{host['gid']}", '--group-add', '44', '--group-add', '109',
        '--device', '/dev/kfd', '--device', '/dev/dri', '--memory', '48g', '--cpus', '16',
        '--shm-size', '1g', '--network', 'none', '-e', 'ROCR_VISIBLE_DEVICES=' + args.gpus,
        '-e', 'OMP_NUM_THREADS=1', '-e', 'XDG_CACHE_HOME=/tmp/wavefix-cache',
        '-e', 'HSA_DISABLE_COREDUMP_ON_EXCEPTION=1',
        '-v', workspace + ':/workspace', '-w', '/workspace', remote.IMAGE,
        'sleep', '604800'], capture_output=True, text=True, timeout=100)
    container_id = result.stdout.strip()
    hardware = dict(host=args.host, container=container, container_id=container_id,
        workspace=workspace, image=remote.IMAGE, gpus=gpus, utc=resume.now())
    bench.write_json(output / 'container.json', hardware)
    print(json.dumps(dict(status='container_started', **hardware)), flush=True)
    remote.HOST, remote.CONTAINER, remote.RESULTS = args.host, container, output
    remote.ssh = lambda argv, **kwargs: ssh(args.host, argv, **kwargs)
    remote.preflight()
    commands = [['ssh', '-q', *OPTIONS, args.host, shlex.join([
        'docker', 'exec', '-i', '-e', f'ROCR_VISIBLE_DEVICES={gpu}', container,
        'timeout', '--kill-after=5s', '180s', 'python3', '-m', 'ablation.runner', 'remote'])]
        for gpu in gpus]
    devices = [RemoteEvaluator(c).device() for c in commands]
    assert devices == json.loads((resume.RUN / 'devices.json').read_text())
    evaluator = resume_r3.AppendOnlyEvaluatorPool(commands)

    def check(item):
        cid, variant = item
        spec = CASES[cid]
        old, new = spec['mutation']
        source = spec['source'] if variant == 'healthy' else spec['source'].replace(old, new, 1)
        folder = output / 'preflight' / cid / variant
        folder.mkdir(parents=True)
        candidate = folder / 'kernel.hip'
        candidate.write_text(source)
        report = evaluator(cid, candidate, folder / 'report.json', 'all')
        assert report['status'] == 'executed', (cid, variant, report)
        assert harness.passed(report, cid, 'all') == (variant == 'healthy')
        if variant == 'faulty':
            expected = [not t['faulty_should_fail'] for s in ('visible', 'heldout') for t in spec[s]]
            assert [t['passed'] for t in report['tests']] == expected
        return dict(case_id=cid, variant=variant, expected_behavior=True,
                    invocations=sum(len(t['trials']) for t in report['tests']))

    with ThreadPoolExecutor(max_workers=4) as pool:
        checks = list(pool.map(check, [(cid, v) for cid in ('amd001', 'amd065', 'ch007')
                                      for v in ('healthy', 'faulty')]))
    bench.write_json(output / 'checks.json', checks)
    hardware.update(commands=commands, devices=devices, validation='passed',
                    evidence_sha256={str(p.relative_to(bench.HERE)): bench.digest(p)
                                     for p in output.rglob('*') if p.is_file()})
    bench.write_json(output / 'hardware.json', hardware)
    print(json.dumps(dict(status='validated', tag=args.tag, gpu_workers=4,
                         invocations=sum(r['invocations'] for r in checks))), flush=True)


if __name__ == '__main__':
    main()
