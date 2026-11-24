"""Validate the replacement evaluator without changing frozen scored sources."""
import json
import shlex
import subprocess
from pathlib import Path

import bench
from ablation import remote, resume
from ablation.runner import install
from remote_evaluator import RemoteEvaluator

HOST = 'shijyang@smci250-ccs-aus-c11-23.cs-aus.dcgpu'
CONTAINER = 'wavefix-ablation-20261123-r3'
OUTPUT = resume.RESULTS / 'evaluator-r3'
OPTIONS = ['-o', 'ControlMaster=auto', '-o', 'ControlPersist=600',
           '-o', 'ControlPath=/home/shijyang/.ssh/wavefix-r3-%C',
           '-o', 'ServerAliveInterval=30', '-o', 'ServerAliveCountMax=3',
           '-o', 'BatchMode=yes', '-o', 'ConnectTimeout=60']


def ssh(host, argv, **kwargs):
    return subprocess.run(['ssh', *OPTIONS, '-q', host, shlex.join(argv)],
                          check=True, **kwargs)


def command(gpu):
    return ['ssh', *OPTIONS, '-q', HOST, shlex.join([
        'docker', 'exec', '-i', '-e', f'ROCR_VISIBLE_DEVICES={gpu}', CONTAINER,
        'timeout', '--kill-after=5s', '180s', 'python3', '-m', 'ablation.runner', 'remote'])]


def main():
    install()
    OUTPUT.mkdir(parents=True, exist_ok=True)
    if (OUTPUT / 'hardware.json').exists():
        raise FileExistsError('Validated evaluator already recorded; do not recreate it.')
    hashes = json.loads((resume.RESULTS / 'source.json').read_text())
    previous = json.loads((resume.RESULTS / 'evaluator-r2/image-and-occupancy.json').read_text())
    script = '''
import os,json,hashlib,subprocess
from pathlib import Path
assert Path('/dev/kfd').exists() and Path('/sys/module/amdgpu').exists()
assert not list(Path('/sys/class/kfd/kfd/proc').iterdir()), 'GPU processes appeared'
gpu=json.loads(subprocess.check_output(['rocm-smi','--showuse','--showmeminfo','vram','--json'],text=True))
cards=[v for k,v in gpu.items() if k.startswith('card')]
assert len(cards)==8 and all(int(v['GPU use (%)'])==0 and int(v['VRAM Total Used Memory (B)'])<256*2**20 for v in cards)
image=json.loads(subprocess.check_output(['docker','image','inspect',IMAGE],text=True))[0]
assert image['Id']==IMAGE and image['RootFS']['Layers']==LAYERS
root=Path(WORKSPACE)
assert all(hashlib.sha256((root/p).read_bytes()).hexdigest()==h for p,h in HASHES.items())
assert os.statvfs('/tmp').f_bavail*os.statvfs('/tmp').f_frsize>8*2**30
assert os.statvfs(root).f_bavail*os.statvfs(root).f_frsize>20*2**30
print(json.dumps(dict(image=IMAGE,layers_verified=len(LAYERS),source_hashes_verified=len(HASHES),
    kernel=os.uname().release,driver=Path('/sys/module/amdgpu/version').read_text().strip(),gpu=gpu)))
'''
    prefix = f'IMAGE={remote.IMAGE!r}\nLAYERS={previous["export"]["layers"]!r}\nWORKSPACE={remote.REMOTE!r}\nHASHES={hashes!r}\n'
    check = ssh(HOST, ['python3', '-'], input=prefix + script,
                capture_output=True, text=True, timeout=150)
    bench.write_json(OUTPUT / 'image-source-occupancy.json', json.loads(check.stdout))
    # Keep the same isolation and resources; a bounded seven-day idle lifetime
    # avoids a 36-hour sleep expiry during slow provider responses.
    result = ssh(HOST, ['docker', 'run', '-d', '--name', CONTAINER, '--user', '14104:14104',
        '--group-add', '44', '--group-add', '109', '--device', '/dev/kfd', '--device', '/dev/dri',
        '--memory', '48g', '--cpus', '16', '--shm-size', '1g', '--network', 'none',
        '-e', 'ROCR_VISIBLE_DEVICES=0,1,2,3', '-e', 'OMP_NUM_THREADS=1',
        '-e', 'XDG_CACHE_HOME=/tmp/wavefix-cache', '-v', f'{remote.REMOTE}:/workspace',
        '-w', '/workspace', remote.IMAGE, 'sleep', '604800'], capture_output=True, text=True, timeout=120)
    container = dict(id=result.stdout.strip(), name=CONTAINER, host=HOST,
                     workspace=remote.REMOTE, image=remote.IMAGE, gpus=remote.GPUS)
    bench.write_json(OUTPUT / 'container.json', container)
    print(json.dumps(dict(status='container_started', **container)), flush=True)
    remote.HOST, remote.CONTAINER, remote.RESULTS = HOST, CONTAINER, OUTPUT
    remote.ssh = lambda argv, **kwargs: ssh(HOST, argv, **kwargs)
    remote.command = command
    remote.preflight()
    remote.smoke()
    commands = [command(gpu) for gpu in remote.GPUS]
    devices = [RemoteEvaluator(c).device() for c in commands]
    assert devices == json.loads((resume.RUN / 'devices.json').read_text())
    hardware = dict(host=HOST, container=CONTAINER, container_id=container['id'],
        workspace=remote.REMOTE, image=remote.IMAGE, gpus=remote.GPUS, commands=commands,
        utc=resume.now(), evidence=str(OUTPUT.relative_to(bench.HERE)))
    bench.write_json(OUTPUT / 'hardware.json', hardware)
    print(json.dumps(dict(status='validated', **hardware)), flush=True)


if __name__ == '__main__':
    main()
