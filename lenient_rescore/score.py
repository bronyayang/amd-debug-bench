"""Score frozen extractions using the unchanged original isolated evaluator."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import time
from concurrent.futures import ThreadPoolExecutor
import bench
import harness
from ablation.runner import install, run_isolated, REPEATS, CASES


def read(p):return json.loads(p.read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,v):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,indent=2)+'\n')


def outcome(report,cid):
    if harness.passed(report,cid,'all'):return 'pass'
    if report.get('status')!='executed':
        err=report.get('stderr_tail','')
        return 'compile_error' if 'Compilation failed' in err or 'HIP compilation exceeded' in err else 'runtime_error'
    visible=dict(report,tests=[t for t in report.get('tests',[]) if t['test_id'].startswith('visible-')])
    return 'visible_pass_hidden_fail' if harness.passed(visible,cid,'visible') else 'numerical_fail_visible'


def main():
    p=argparse.ArgumentParser();p.add_argument('phase',choices=['controls','selected','nonselected']);p.add_argument('--input',type=Path,required=True);p.add_argument('--gpu',required=True,type=int);p.add_argument('--shard',type=int,default=0);p.add_argument('--shards',type=int,default=1);args=p.parse_args()
    assert os.environ['ROCR_VISIBLE_DEVICES']==str(args.gpu)
    install();root=args.input.resolve()
    frozen=read(root/'freeze.json')
    for path,h in frozen['scoring_sha256'].items():assert sha(bench.HERE/path)==h,path
    for path,h in frozen['input_sha256'].items():assert sha(root/path)==h,path
    folder=root/'scored'/args.phase;folder.mkdir(parents=True,exist_ok=True)
    if args.phase=='controls':
        jobs=[dict(task_id=c['task_id'],source_sha256=c['source_sha256'],source_path=c['source_path'],uid=c['task_id']) for c in read(root/'controls.json')]
    else:
        controls=read(root/'controls_passed.json');assert controls['frozen_commit']==frozen['commit'] and controls['passed']==3
        if args.phase=='nonselected':assert read(root/'selected_finished.json')['clean']
        jobs=[dict(task_id=e['task_id'],source_sha256=c['source_sha256'],source_path=c['source_path'],uid=e['uid']+'/candidate-'+str(c['candidate_index']))
              for e in read(root/'extractions.json') if e['cohort']==args.phase
              for c in e['candidates'] if c['role'] in ['primary','sensitivity']]
    completed=0;start=time.time()
    for job in jobs[args.shard::args.shards]:
        path=folder/job['uid'];path.mkdir(parents=True,exist_ok=True)
        assert not (path/'result.json').exists(),'Refusing to rescore a completed source'
        source=root/job['source_path'];assert sha(source)==job['source_sha256']
        report=run_isolated(path,job['task_id'],source,path/'report.json','all',REPEATS)
        if report.get('status')=='executed':
            assert report['source_sha256']==job['source_sha256']
            expected=[f'{s}-{i+1:02d}' for s in ['visible','heldout'] for i in range(len(CASES[job['task_id']][s]))]
            assert [t['test_id'] for t in report['tests']]==expected
            assert all(len(t['trials'])==REPEATS for t in report['tests'])
        else:
            err=report.get('stderr_tail','')
            # Transport is outside this process. Obvious environment failures stop;
            # code-induced compiler/runtime failures remain recorded outcomes.
            assert not any(s in err for s in ['No space left on device','A ROCm PyTorch environment','No module named','Expected MI250']),err
        result=dict(job,outcome=outcome(report,job['task_id']),gpu=args.gpu,phase=args.phase,report_sha256=sha(path/'report.json'),frozen_commit=frozen['commit'])
        write(path/'result.json',result);completed+=1
        print(json.dumps(dict(completed=completed,task_id=job['task_id'],outcome=result['outcome'],seconds=round(time.time()-start,1))),flush=True)
        if args.phase=='controls':assert result['outcome']=='pass','Control failed; stop before candidate runs'
    write(root/f'{args.phase}-shard-{args.shard}-finished.json',dict(jobs=completed,seconds=time.time()-start,gpu=args.gpu))

if __name__=='__main__':main()
