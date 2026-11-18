"""Stage an isolated evaluator on an idle, directly checked MI250 node."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import shlex
import subprocess
import tarfile

import bench
import harness
from ablation.runner import CASES, install
from ablation.suite import source_paths, RESULTS
from evaluate_suite import EvaluatorPool

HOST='shijyang@smci250-ccs-aus-c11-23.cs-aus.dcgpu'
REMOTE='/mnt/groupstorage/primus-safe-k8s/shijyang/wavefix-ablation-20261118'
CONTAINER='wavefix-ablation-20261118'
IMAGE='sha256:c45bc3e84d4c3f6839fdf84a4f4a66958665ab4290c24a1cc3a8dd99375e6a2d'
GPUS=[0,1,2,3]


def ssh(argv,**kwargs):
    return subprocess.run(['ssh','-q','-o','BatchMode=yes','-o','ConnectTimeout=20',HOST,
                           shlex.join(argv)],check=True,**kwargs)


def command(slot):
    return ['ssh','-q','-o','BatchMode=yes','-o','ConnectTimeout=20',HOST,shlex.join(
        ['docker','exec','-i','-e',f'ROCR_VISIBLE_DEVICES={slot}',CONTAINER,
         'timeout','--kill-after=5s','180s','python3','-m','ablation.runner','remote'])]


def stage():
    paths=set(source_paths())|{bench.HERE/'ablation/remote.py',
        bench.HERE/'results/native-mi250-20261112/environment-details.json'}
    archive=RESULTS/'source.tar.gz'
    if archive.exists():raise FileExistsError(archive)
    with tarfile.open(archive,'w:gz') as tar:
        for p in sorted(paths):tar.add(p,arcname=str(p.relative_to(bench.HERE)))
    bench.write_json(RESULTS/'source.json',{str(p.relative_to(bench.HERE)):bench.digest(p) for p in sorted(paths)})
    ssh(['mkdir',REMOTE])  # Refuse to overwrite another or earlier workspace.
    subprocess.run(['scp','-q',str(archive),f'{HOST}:{REMOTE}/source.tar.gz'],check=True)
    ssh(['tar','-xzf',REMOTE+'/source.tar.gz','-C',REMOTE])
    bench.write_json(RESULTS/'commands.local.json',[command(i) for i in GPUS])


def start():
    result=ssh(['docker','run','-d','--name',CONTAINER,'--user','14104:14104',
        '--group-add','44','--group-add','109','--device','/dev/kfd','--device','/dev/dri',
        '--memory','48g','--cpus','16','--shm-size','1g','--network','none',
        '-e','ROCR_VISIBLE_DEVICES='+','.join(map(str,GPUS)),'-e','OMP_NUM_THREADS=1',
        '-e','XDG_CACHE_HOME=/tmp/wavefix-cache','-v',f'{REMOTE}:/workspace','-w','/workspace',
        IMAGE,'sleep','129600'],capture_output=True,text=True)
    bench.write_json(RESULTS/'container.json',dict(id=result.stdout.strip(),name=CONTAINER,
        host=HOST,workspace=REMOTE,image=IMAGE,gpus=GPUS))
    print(result.stdout)


def preflight():
    script='''import torch,json,hashlib,pathlib
r=json.loads(pathlib.Path('results/native-mi250-20261112/environment-details.json').read_text())
assert torch.__version__==r['torch'] and torch.version.hip==r['hip_runtime']
assert all(hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()==h for p,h in r['headers_sha256'].items())
devices=[]
for i in range(torch.cuda.device_count()):
 p=torch.cuda.get_device_properties(i);free,total=torch.cuda.mem_get_info(i)
 assert p.gcnArchName.startswith('gfx90a') and free>12*1024**3
 devices.append(dict(index=i,name=p.name,arch=p.gcnArchName,free=free,total=total))
assert len(devices)==4
print(json.dumps(dict(torch=torch.__version__,hip=torch.version.hip,headers_verified=len(r['headers_sha256']),devices=devices)))
'''
    result=ssh(['docker','exec',CONTAINER,'python3','-c',script],capture_output=True,text=True)
    bench.write_json(RESULTS/'environment.json',json.loads(result.stdout));print(result.stdout)


def smoke():
    # Cover compact, FP64, native, large-address allocation, and pipeline backends.
    evaluator=EvaluatorPool([command(i) for i in GPUS])
    def check(item):
        cid,variant=item;spec=CASES[cid];old,new=spec['mutation']
        source=spec['source'] if variant=='healthy' else spec['source'].replace(old,new,1)
        folder=RESULTS/'gpu-preflight'/cid/variant;folder.mkdir(parents=True,exist_ok=True)
        candidate=folder/'kernel.hip';candidate.write_text(source)
        report=evaluator(cid,candidate,folder/'report.json','all')
        if report.get('status')!='executed':raise RuntimeError((cid,variant,report))
        passed=harness.passed(report,cid,'all')
        assert passed==(variant=='healthy'),(cid,variant)
        if variant=='faulty':
            expected=[not t['faulty_should_fail'] for s in ('visible','heldout') for t in spec[s]]
            assert [t['passed'] for t in report['tests']]==expected,cid
        return dict(case_id=cid,variant=variant,passed=passed,tests=len(report['tests']))
    jobs=[(c,v) for c in ['amd001','amd049','amd055','amd065','ch001','ch004','ch007']
          for v in ('healthy','faulty')]
    with ThreadPoolExecutor(max_workers=len(GPUS)) as pool:values=list(pool.map(check,jobs))
    bench.write_json(RESULTS/'gpu-preflight.json',values);print(json.dumps(values))


def collect():
    name='gpu-evidence.tar.gz'
    ssh(['tar','-czf',REMOTE+'/'+name,'--exclude=*.so','-C',REMOTE,'remote-runs'])
    subprocess.run(['scp','-q',f'{HOST}:{REMOTE}/{name}',str(RESULTS/name)],check=True)


if __name__=='__main__':
    install()
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('action',choices=['stage','start','preflight','smoke','collect','stop']);a=p.parse_args()
    if a.action=='stop':
        r=ssh(['docker','rm','-f',CONTAINER],capture_output=True,text=True)
        (RESULTS/'cleanup.txt').write_text(r.stdout+r.stderr)
    else:globals()[a.action]()
