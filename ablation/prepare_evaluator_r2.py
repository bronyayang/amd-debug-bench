"""Install the exact image delta and validate a replacement MI250 evaluator."""
from datetime import datetime, timezone
import json
from pathlib import Path

import bench
from ablation import remote, transport
from ablation.runner import install
from remote_evaluator import RemoteEvaluator

HOST = 'shijyang@smci250-ccs-aus-c11-08.cs-aus.dcgpu'
OUTPUT = bench.HERE / 'results/ablation-mi250-20261118/evaluator-r2'

LOAD = r'''
import hashlib,json,os,subprocess
from pathlib import Path
root=Path('/mnt/groupstorage/primus-safe-k8s/shijyang/wavefix-ablation-20261118/image-transfer-r2')
image='sha256:c45bc3e84d4c3f6839fdf84a4f4a66958665ab4290c24a1cc3a8dd99375e6a2d'
assert os.uname().nodename.split('.')[0]=='smci250-ccs-aus-c11-08'
export=json.loads((root/'export-status.json').read_text())
assert export['ok'] and export['image']==image
base=json.loads(subprocess.check_output(['docker','image','inspect',export['base']],text=True))[0]
assert base['RootFS']['Layers']==export['layers'][:70]
known=subprocess.run(['docker','image','inspect',image],capture_output=True,text=True)
if known.returncode:
 s=os.statvfs('/tmp')
 assert s.f_bavail*s.f_frsize > 3*export['delta_bytes']+8*2**30
 h=hashlib.sha256()
 with (root/'image-delta.tar').open('rb') as f:
  for block in iter(lambda:f.read(8*1024**2),b''):h.update(block)
 assert h.hexdigest()==export['delta_sha256']
 with (root/'load-c11-08.log').open('w') as log:
  subprocess.run(['nice','-n','15','docker','load','--input',str(root/'image-delta.tar')],
                 stdout=log,stderr=subprocess.STDOUT,check=True,timeout=600)
actual=json.loads(subprocess.check_output(['docker','image','inspect',image],text=True))[0]
assert actual['Id']==image and actual['RootFS']['Layers']==export['layers']
assert not list(Path('/sys/class/kfd/kfd/proc').iterdir()),'GPU processes appeared'
gpu=json.loads(subprocess.check_output(['rocm-smi','--showuse','--showmeminfo','vram','--json'],text=True))
cards=[v for k,v in gpu.items() if k.startswith('card')]
assert len(cards)==8 and all(int(v['GPU use (%)'])==0 and int(v['VRAM Total Used Memory (B)'])<256*2**20 for v in cards)
print(json.dumps({'image':image,'layers_verified':len(actual['RootFS']['Layers']),
                  'export':export,'host_release':os.uname().release,'gpu':gpu}))
'''


def main():
    install()
    remote.HOST = HOST
    remote.ssh = lambda argv, **kwargs: transport.ssh(HOST, argv, **kwargs)
    remote.RESULTS = OUTPUT
    OUTPUT.mkdir(parents=True, exist_ok=True)
    result = remote.ssh(['python3', '-'], input=LOAD, capture_output=True, text=True, timeout=680)
    bench.write_json(OUTPUT / 'image-and-occupancy.json', json.loads(result.stdout))
    # All staged GPU sources must still match the original source archive.
    hashes = json.loads((bench.HERE / 'results/ablation-mi250-20261118/source.json').read_text())
    script = ('import hashlib,json\nfrom pathlib import Path\n'
              f'root=Path({remote.REMOTE!r})\nhashes={hashes!r}\n'
              'assert all(hashlib.sha256((root/p).read_bytes()).hexdigest()==h for p,h in hashes.items())\n'
              'print(json.dumps(dict(source_hashes_verified=len(hashes))))\n')
    result = remote.ssh(['python3', '-'], input=script, capture_output=True, text=True, timeout=120)
    bench.write_json(OUTPUT / 'staged-source-verification.json', json.loads(result.stdout))
    remote.start()
    remote.preflight()
    remote.smoke()
    commands = [transport.evaluator_command(remote.command(i)) for i in remote.GPUS]
    devices = [RemoteEvaluator(c).device() for c in commands]
    assert devices == json.loads((bench.HERE / 'runs/ablation-mi250-20261118/devices.json').read_text())
    container = json.loads((OUTPUT / 'container.json').read_text())
    hardware = dict(host=HOST, container=remote.CONTAINER, container_id=container['id'],
        workspace=remote.REMOTE, image=remote.IMAGE, gpus=remote.GPUS, commands=commands,
        utc=datetime.now(timezone.utc).isoformat(), evidence=str(OUTPUT.relative_to(bench.HERE)))
    bench.write_json(OUTPUT / 'hardware.json', hardware)
    print(json.dumps(dict(status='validated', **hardware)), flush=True)


if __name__ == '__main__':
    main()
