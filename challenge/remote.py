"""Isolated MI250 workspace for challenge construction and frozen evaluation."""
import argparse
import hashlib
import json
from pathlib import Path
import shlex
import subprocess
import tarfile

ROOT=Path(__file__).resolve().parents[1]
HOST='shijyang@smci250-ccs-aus-c20-23.cs-aus.dcgpu'
REMOTE='/mnt/groupstorage/primus-safe-k8s/shijyang/amd-debug-challenge-20261113'
CONTAINER='amd-debug-challenge-20261113'
IMAGE='sha256:c45bc3e84d4c3f6839fdf84a4f4a66958665ab4290c24a1cc3a8dd99375e6a2d'
RESULTS=ROOT/'results/challenge-mi250-20261113'


def ssh(argv,**kwargs):
    return subprocess.run(['ssh','-q','-o','BatchMode=yes','-o','ConnectTimeout=20',HOST,
                           shlex.join(argv)],check=True,**kwargs)


def stage(label):
    paths=set(ROOT.glob('*.py'))|set((ROOT/'operators').rglob('*.hip'))
    paths|={p for p in (ROOT/'challenge').rglob('*') if p.suffix in ('.py','.hip','.md')}
    paths|={ROOT/'bridge.hip.cpp',ROOT/'research/amd-prs-expanded-20261111/catalog.json',
            ROOT/'results/native-mi250-20261112/environment-details.json'}
    archive=RESULTS/f'source-{label}.tar.gz'
    if archive.exists(): raise FileExistsError(archive)
    with tarfile.open(archive,'w:gz') as tar:
        for p in sorted(paths):tar.add(p,arcname=str(p.relative_to(ROOT)))
    (RESULTS/f'source-{label}.json').write_text(json.dumps({str(p.relative_to(ROOT)):
        hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(paths)},indent=2)+'\n')
    ssh(['mkdir','-p',REMOTE,REMOTE+'/remote-runs'])
    subprocess.run(['scp','-q',str(archive),f'{HOST}:{REMOTE}/{archive.name}'],check=True)
    ssh(['tar','-xzf',f'{REMOTE}/{archive.name}','-C',REMOTE])


def start():
    result=ssh(['docker','run','-d','--name',CONTAINER,'--user','14104:14104',
        '--group-add','44','--group-add','109','--device','/dev/kfd','--device','/dev/dri',
        '--memory','32g','--cpus','12','--shm-size','1g','--network','none',
        '-e','ROCR_VISIBLE_DEVICES=0,1,2','-e','OMP_NUM_THREADS=1',
        '-e','XDG_CACHE_HOME=/tmp/challenge-cache','-v',f'{REMOTE}:/workspace','-w','/workspace',
        IMAGE,'sleep','21600'],capture_output=True,text=True)
    (RESULTS/'container.json').write_text(json.dumps(dict(id=result.stdout.strip(),name=CONTAINER,
        host=HOST,workspace=REMOTE,image=IMAGE),indent=2)+'\n')
    print(result.stdout)


def preflight():
    script='''import torch,json,hashlib,pathlib
r=json.loads(pathlib.Path('results/native-mi250-20261112/environment-details.json').read_text())
assert torch.__version__==r['torch'] and torch.version.hip==r['hip_runtime']
assert all(hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()==h for p,h in r['headers_sha256'].items())
devices=[]
for i in range(torch.cuda.device_count()):
 p=torch.cuda.get_device_properties(i); free,total=torch.cuda.mem_get_info(i)
 assert p.gcnArchName.startswith('gfx90a') and free>4*1024**3
 devices.append(dict(index=i,name=p.name,arch=p.gcnArchName,free=free,total=total))
assert len(devices)==3
print(json.dumps(dict(torch=torch.__version__,hip=torch.version.hip,headers_verified=len(r['headers_sha256']),devices=devices)))
'''
    result=ssh(['docker','exec',CONTAINER,'python3','-c',script],capture_output=True,text=True)
    (RESULTS/'environment.json').write_text(result.stdout)
    print(result.stdout)


def command(slot):
    return ['ssh','-q','-o','BatchMode=yes','-o','ConnectTimeout=20',HOST,shlex.join(
        ['docker','exec','-i','-e',f'ROCR_VISIBLE_DEVICES={slot}',CONTAINER,
         'timeout','--kill-after=5s','180s','python3','-m','challenge.runner','remote'])]


def collect(label):
    name=f'evidence-{label}.tar.gz'
    ssh(['tar','-czf',REMOTE+'/'+name,'--exclude=*.so','-C',REMOTE,
         'corpus-challenge/validation','remote-runs'])
    archive=RESULTS/name
    subprocess.run(['scp','-q',f'{HOST}:{REMOTE}/{name}',str(archive)],check=True)
    with tarfile.open(archive) as tar:tar.extractall(RESULTS/'collected',filter='data')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('action',choices=['stage','start','preflight','collect','stop'])
    p.add_argument('--label',default='a1');args=p.parse_args()
    RESULTS.mkdir(parents=True,exist_ok=True)
    if args.action=='stage':stage(args.label)
    elif args.action=='start':start()
    elif args.action=='preflight':preflight()
    elif args.action=='collect':collect(args.label)
    else:
        result=ssh(['docker','rm','-f',CONTAINER],capture_output=True,text=True)
        (RESULTS/'cleanup.txt').write_text(result.stdout+result.stderr)
