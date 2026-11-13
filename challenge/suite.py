"""Freeze and run the challenge comparison. Requires already validated packages."""
import argparse
from concurrent.futures import ThreadPoolExecutor, wait, FIRST_COMPLETED
from datetime import datetime, timezone
import json
from pathlib import Path
import random
import subprocess

import bench
import harness
from challenge import experiment
from challenge.cases import CASES
from challenge.runner import install
from challenge.remote import command
from evaluate_suite import EvaluatorPool, MODELS, GATEWAY
from gateway_sweep import model_route, model_slug
from model_client import ChatClient

ROOT=bench.HERE
PACKAGES=ROOT/'packages/mi250-challenge'
FREEZE=ROOT/'challenge/frozen.json'


def definition():
    paths={ROOT/p for p in bench.SOURCE_FILES}
    paths|={ROOT/p for p in ['harness.py','model_client.py','gateway_sweep.py',
                            'remote_evaluator.py','evaluate_suite.py']}
    paths|={p for p in (ROOT/'challenge').rglob('*') if p.suffix in ('.py','.hip','.md')}
    paths|=set(PACKAGES.glob('*/*'))
    tasks={cid:harness.load_task(PACKAGES,cid)[0] for cid in CASES}
    for cid,files in tasks.items():
        spec=CASES[cid]
        assert files['kernel.hip']==spec['mutation'][1]
        assert json.loads(files['contract.json'])==spec['contract']
    catalog=json.loads((ROOT/'results/gateway-models-20261110.json').read_text())
    models=[next(m for m in catalog['models'] if m['id']==name) for name in MODELS]
    return dict(version='challenge-v1',task_ids=list(CASES),models=models,
        conditions=list(experiment.CONDITIONS),repetitions=1,max_output_tokens=16384,
        temperature='provider default',reasoning_effort='provider default',api_timeout_seconds=300,
        shuffle_seed=20261113,api_workers=3,gpu_workers=3,
        sources={str(p.relative_to(ROOT)):bench.digest(p) for p in sorted(paths)},
        package_sha256={cid:harness.fingerprint(files) for cid,files in tasks.items()},
        definition_sha256={cid:bench.definition_digest(cid) for cid in CASES},
        prompts=dict(base=experiment.BASE,policies=experiment.POLICIES,self_review=experiment.SELF_REVIEW))


def make_freeze():
    if FREEZE.exists():raise FileExistsError('Refuse to replace an existing freeze')
    configuration=definition()
    commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    # The source commit must contain exactly the files used by the experiment.
    for path,digest in configuration['sources'].items():
        import hashlib
        data=subprocess.check_output(['git','show',f'{commit}:{path}'],cwd=ROOT)
        assert hashlib.sha256(data).hexdigest()==digest,path
    bench.write_json(FREEZE,dict(frozen_at_utc=datetime.now(timezone.utc).isoformat(),
        source_commit=commit,configuration=configuration))
    print(json.dumps(dict(frozen=True,source_commit=commit,episodes=len(CASES)*len(MODELS)*3)))


def run(run_dir):
    frozen=json.loads(FREEZE.read_text())
    assert frozen['configuration']==definition(),'Frozen source/package/configuration changed'
    experiment.saved_json(run_dir/'manifest.json',frozen)
    jobs=[(model,cid,condition) for model in frozen['configuration']['models']
          for cid in CASES for condition in experiment.CONDITIONS]
    random.Random(20261113).shuffle(jobs)
    experiment.saved_json(run_dir/'schedule.json',[dict(model=m['id'],case_id=c,condition=t) for m,c,t in jobs])
    evaluator=EvaluatorPool([command(i) for i in range(3)])
    tasks={cid:harness.load_task(PACKAGES,cid)[0] for cid in CASES}
    def job(item):
        model,cid,condition=item
        folder=run_dir/'episodes'/condition/model_slug(model['id'])/cid
        base,protocol=model_route(model,GATEWAY)
        client=ChatClient(base,model['id'],'AMD_LLM_GATEWAY_KEY',timeout=300,protocol=protocol,
                          auth_header='Ocp-Apim-Subscription-Key',auth_prefix='')
        client=experiment.JournalClient(client,folder/'api-calls')
        result=experiment.run_episode(cid,tasks[cid],condition,client,evaluator,folder)
        return dict(model=model['id'],case_id=cid,condition=condition,status=result['status'],
                    success=result['success'],attempts=result['attempt_count'])
    results=[];errors=[];todo=iter(jobs)
    with ThreadPoolExecutor(max_workers=3) as pool:
        active={pool.submit(job,item):item for item in [next(todo) for _ in range(3)]}
        while active:
            finished,_=wait(active,return_when=FIRST_COMPLETED)
            for future in finished:
                item=active.pop(future)
                try:
                    result=future.result();results.append(result);print(json.dumps(result),flush=True)
                except Exception as ex:
                    error=dict(model=item[0]['id'],case_id=item[1],condition=item[2],
                               type=type(ex).__name__,error=str(ex))
                    errors.append(error);print(json.dumps(error),flush=True)
            bench.write_json(run_dir/'progress.json',dict(completed=len(results),scheduled=len(jobs),errors=errors,results=results))
            if not errors:
                for _ in range(3-len(active)):
                    item=next(todo,None)
                    if item is not None:active[pool.submit(job,item)]=item
    if errors:raise RuntimeError('Infrastructure failure stopped new scheduling; all completed episodes preserved.')
    bench.write_json(run_dir/'sealed.json',dict(completed=len(results),scheduled=len(jobs),
        sealed_at_utc=datetime.now(timezone.utc).isoformat(),freeze_sha256=bench.digest(FREEZE)))


if __name__=='__main__':
    install()
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('action',choices=['freeze','run'])
    p.add_argument('--output',type=Path,default=ROOT/'runs/challenge-mi250-20261113')
    args=p.parse_args()
    if args.action=='freeze':make_freeze()
    else:
        args.output.mkdir(parents=True,exist_ok=True)
        run(args.output)
