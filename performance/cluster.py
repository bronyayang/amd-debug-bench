"""Stage and run the separate MI250 performance experiment on one checked node."""
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
import os
from pathlib import Path
import shlex
import subprocess
import tarfile
import time

import bench
from ablation.runner import CASES, install
from ablation.suite import source_paths
from performance.prepare import INPUT, OUTPUT

HOST='shijyang@smci250-ccs-aus-c11-08.cs-aus.dcgpu'
REMOTE='/mnt/groupstorage/primus-safe-k8s/shijyang/wavefix-performance-20261129'
NAME='wavefix-performance-20261129-c11-08'
IMAGE='sha256:c45bc3e84d4c3f6839fdf84a4f4a66958665ab4290c24a1cc3a8dd99375e6a2d'
GPUS=[0,2,4,6]
OPTIONS=['-q','-o','BatchMode=yes','-o','ConnectTimeout=30',
         '-o','ControlMaster=auto','-o','ControlPersist=600',
         '-o','ControlPath=/home/shijyang/.ssh/wavefix-performance-%C',
         '-o','ServerAliveInterval=30','-o','ServerAliveCountMax=3']


def command(args):return ['ssh',*OPTIONS,HOST,shlex.join(args)]


def ssh(args,**kwargs):
    return subprocess.run(command(args),check=True,capture_output=True,text=True,**kwargs)


def occupancy():
    code='''import json,subprocess,re,time
ids=subprocess.check_output(['docker','ps','-q'],text=True).split()
other=[]
for cid in ids:
 c=json.loads(subprocess.check_output(['docker','inspect',cid],text=True))[0]
 if c['Name'].lstrip('/')!=NAME and any('/dev/kfd' in str(d) or '/dev/dri' in str(d) for d in (c['HostConfig'].get('Devices') or [])):
  other.append(c['Name'])
owned={int(x) for x in subprocess.check_output(['docker','top',NAME,'-eo','pid'],text=True).split() if x.isdigit()}
pids_text=subprocess.check_output(['rocm-smi','--showpids'],text=True,stderr=subprocess.DEVNULL)
pids={int(x) for x in re.findall(r'^\\s*(\\d+)\\s+',pids_text,re.M)}
print(json.dumps(dict(checked_unix=time.time(),other_gpu_containers=other,external_kfd_pids=sorted(pids-owned),own_kfd_pids=sorted(pids&owned))))
assert not other and not pids-owned
'''
    return json.loads(ssh(['python3','-'],input='NAME='+repr(NAME)+'\n'+code,timeout=60).stdout)


def stage():
    install()
    files=set(source_paths())|set((bench.HERE/'performance').glob('*.py'))
    files.add(bench.HERE/'results/native-mi250-20261112/environment-details.json')
    hashes={str(p.relative_to(bench.HERE)):bench.digest(p) for p in files}
    for p in INPUT.rglob('*'):
        if p.is_file():hashes['performance-input/'+str(p.relative_to(INPUT))]=bench.digest(p)
    archive=OUTPUT/'stage.tar.gz'
    with tarfile.open(archive,'w:gz') as tar:
        for p in sorted(files):tar.add(p,arcname=str(p.relative_to(bench.HERE)))
        tar.add(INPUT,arcname='performance-input')
    bench.write_json(OUTPUT/'stage-hashes.json',hashes)
    guard='''import pathlib,subprocess,json,os
assert pathlib.Path('/dev/kfd').exists()
g=json.loads(subprocess.check_output(['rocm-smi','--showuse','--showmeminfo','vram','--json'],text=True))
assert all(int(v['GPU use (%)'])==0 and int(v['VRAM Total Used Memory (B)'])<256*2**20 for k,v in g.items() if k.startswith('card'))
ids=subprocess.check_output(['docker','ps','-q'],text=True).split()
for cid in ids:
 c=json.loads(subprocess.check_output(['docker','inspect',cid],text=True))[0]
 assert not any('/dev/kfd' in str(d) or '/dev/dri' in str(d) for d in (c['HostConfig'].get('Devices') or [])),c['Name']
assert 'No KFD PIDs currently running' in subprocess.check_output(['rocm-smi','--showpids'],text=True)
image=json.loads(subprocess.check_output(['docker','image','inspect',IMAGE],text=True))[0]
assert image['Id']==IMAGE and image['RootFS']['Layers']==LAYERS
root=pathlib.Path(ROOT);root.mkdir(exist_ok=False)
print(json.dumps(dict(gpu=g,uid=os.getuid(),gid=os.getgid(),kernel=os.uname().release,
 driver=pathlib.Path('/sys/module/amdgpu/version').read_text().strip(),image=image['Id'])))
'''
    layers=json.loads((OUTPUT/'host-preparation.json').read_text())['images']['out']
    code=f'ROOT={REMOTE!r}\nIMAGE={IMAGE!r}\nLAYERS={json.loads(layers)!r}\n'+guard
    host=json.loads(ssh(['python3','-'],input=code,timeout=90).stdout)
    bench.write_json(OUTPUT/'launch-host.json',host)
    subprocess.run(['scp','-q',str(archive),HOST+':'+REMOTE+'/stage.tar.gz'],check=True)
    ssh(['tar','-xzf',REMOTE+'/stage.tar.gz','-C',REMOTE],timeout=120)
    verify='import hashlib,pathlib,json\nroot=pathlib.Path('+repr(REMOTE)+')\nh='+repr(hashes)+'\nassert all(hashlib.sha256((root/p).read_bytes()).hexdigest()==v for p,v in h.items())\nprint(len(h))\n'
    print('Staged verified files:',ssh(['python3','-'],input=verify,timeout=120).stdout.strip(),flush=True)
    r=ssh(['docker','run','-d','--name',NAME,'--user',f"{host['uid']}:{host['gid']}",
        '--group-add','44','--group-add','109','--device','/dev/kfd','--device','/dev/dri',
        '--memory','64g','--cpus','16','--shm-size','1g','--network','none',
        '-e','ROCR_VISIBLE_DEVICES='+','.join(map(str,GPUS)),'-e','OMP_NUM_THREADS=1',
        '-e','XDG_CACHE_HOME=/tmp/wavefix-performance-cache',
        '-e','HSA_DISABLE_COREDUMP_ON_EXCEPTION=1','-v',REMOTE+':/workspace',
        '-w','/workspace',IMAGE,'sleep','43200'],timeout=90)
    record=dict(host=HOST,workspace=REMOTE,container=NAME,container_id=r.stdout.strip(),image=IMAGE,gpus=GPUS)
    bench.write_json(OUTPUT/'container.json',record)
    script='''import torch,json,pathlib,hashlib
r=json.loads(pathlib.Path('results/native-mi250-20261112/environment-details.json').read_text())
assert torch.__version__==r['torch'] and torch.version.hip==r['hip_runtime']
assert all(hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()==h for p,h in r['headers_sha256'].items())
devices=[]
for i in range(torch.cuda.device_count()):
 p=torch.cuda.get_device_properties(i);free,total=torch.cuda.mem_get_info(i)
 assert p.gcnArchName.startswith('gfx90a') and free>32*1024**3
 devices.append(dict(index=i,name=p.name,arch=p.gcnArchName,free=free,total=total))
assert len(devices)==4
print(json.dumps(dict(torch=torch.__version__,hip=torch.version.hip,headers_verified=len(r['headers_sha256']),devices=devices)))
'''
    env=json.loads(ssh(['docker','exec','-i',NAME,'python3','-'],input=script,timeout=120).stdout)
    bench.write_json(OUTPUT/'environment.json',env)
    print(json.dumps(record),flush=True)


def reuse_cache():
    # Copy immutable compiled libraries into a new writable cache. No historical
    # files, model scores or repair sources are modified.
    script='''import pathlib,json,shutil,hashlib
root=pathlib.Path(ROOT);m=json.loads((root/'performance-input/manifest.json').read_text())
needed={h for c in m['cases'].values() for h in [c['working_sha256'],*c['sources']]}
copied={}
for prior in ['wavefix-ablation-20261118','wavefix-scale-20261127/c11-08-g0','wavefix-scale-20261127/c11-23-g4']:
 for p in (root.parent/prior/'remote-runs').glob('*/cache/*/kernel.so'):
  dest=root/'performance-cache'/p.parent.name
  if dest.exists():continue
  source=p.parent/'kernel.hip'
  if not source.exists() or hashlib.sha256(source.read_bytes()).hexdigest() not in needed:continue
  record=json.loads((p.parent/'compile.json').read_text())
  if record['returncode']!=0:continue
  shutil.copytree(p.parent,dest)
  copied[p.parent.name]=dict(original=str(p.parent),library_sha256=hashlib.sha256(p.read_bytes()).hexdigest())
(root/'reused-cache.json').write_text(json.dumps(copied,indent=2))
print(json.dumps(dict(copied=len(copied))))
'''
    print(ssh(['python3','-'],input='ROOT='+repr(REMOTE)+'\n'+script,timeout=300).stdout)


def run(controls=False):
    container=json.loads((OUTPUT/'container.json').read_text())
    assert ssh(['docker','inspect','--format','{{.Id}}',NAME]).stdout.strip()==container['container_id']
    prefix='controls' if controls else 'measurements'
    # Each GPU serializes whole tasks. ABBA comparisons always stay on that GPU.
    ids=sorted(CASES,key=lambda c:(0 if c.startswith('ch') else 1 if int(c[3:])>48 else 2,c))
    jobs=[ids[i::len(GPUS)] for i in range(len(GPUS))]
    logs=OUTPUT/prefix;logs.mkdir(exist_ok=True)
    started=time.time();completed=[]
    def worker(index):
        result=[]
        for cid in jobs[index]:
            bench.write_json(logs/f'{cid}-occupancy-before.json',occupancy())
            args=['docker','exec','-e',f'ROCR_VISIBLE_DEVICES={GPUS[index]}',NAME,
                  'timeout','--kill-after=10s','3600s','python3','-m','performance.measure',
                  '--case',cid,'--output','performance-controls' if controls else 'performance-output']
            if controls:args+=['--control']
            # Each completed source, including an error, is immutable and skipped
            # on a process restart. This only gives remaining sources a clean context.
            attempts=1 if controls else len(json.loads((INPUT/'manifest.json').read_text())['cases'][cid]['sources'])+1
            for attempt in range(1,attempts+1):
                path=logs/f'{cid}-process-{attempt}.log'
                if path.exists():raise RuntimeError(f'Existing driver log: {path}')
                with path.open('w') as f:
                    p=subprocess.run(command(args),stdout=f,stderr=subprocess.STDOUT)
                row=dict(case_id=cid,gpu=GPUS[index],exit_code=p.returncode,process_attempt=attempt,
                         elapsed_since_start=time.time()-started)
                bench.write_json(path.with_suffix('.json'),row)
                print(json.dumps(dict(kind=prefix,**row)),flush=True)
                if p.returncode==0:break
                if controls:raise RuntimeError(f'Control failed: {cid}; see {path}')
            if p.returncode!=0:raise RuntimeError(f'Unfinished timing task {cid}')
            bench.write_json(logs/f'{cid}-occupancy-after.json',occupancy())
            result.append(row)
        return result
    with ThreadPoolExecutor(max_workers=len(GPUS)) as pool:
        for future in as_completed([pool.submit(worker,i) for i in range(len(GPUS))]):
            completed+=future.result()
    bench.write_json(OUTPUT/(prefix+'-finished.json'),dict(tasks=len(completed),seconds=time.time()-started,processes=completed))


def collect():
    archive='measurements.tar.gz'
    ssh(['tar','-czf',REMOTE+'/'+archive,'-C',REMOTE,'performance-output','performance-controls','performance-probes','reused-cache.json'],timeout=180)
    subprocess.run(['scp','-q',HOST+':'+REMOTE+'/'+archive,str(OUTPUT/archive)],check=True)
    local=bench.HERE/'runs/performance-mi250-20261129/collected';local.mkdir(parents=True,exist_ok=True)
    with tarfile.open(OUTPUT/archive) as tar:tar.extractall(local,filter='data')
    print(local)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('action',choices=['stage','reuse-cache','controls','measure','collect'])
    a=p.parse_args()
    if a.action=='stage':stage()
    elif a.action=='reuse-cache':reuse_cache()
    elif a.action=='controls':run(True)
    elif a.action=='measure':run(False)
    else:collect()
