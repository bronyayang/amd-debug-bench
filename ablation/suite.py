"""Freeze and execute the unified MI250 experiment without changing old runs."""
import argparse
from concurrent.futures import ThreadPoolExecutor, wait, FIRST_COMPLETED
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import random
import subprocess

import bench
import harness
from ablation import experiment
from ablation.runner import CASES, REPEATS, install
from evaluate_suite import EvaluatorPool, GATEWAY
from gateway_sweep import model_route, model_slug
from model_client import ChatClient
from remote_evaluator import RemoteEvaluator

ROOT=bench.HERE
RESULTS=ROOT/'results/ablation-mi250-20261118'
MODELS=['Claude-Sonnet-5-5','GPT-oss-20B','Qwen3.8-Flash-Next']
SEED=20261118
WORKERS=6


def package_path(cid):
    if cid.startswith('ch'): return ROOT/'packages/mi250-challenge'
    return ROOT/('packages/mi250' if int(cid[3:])<=48 else 'packages/mi250-native')


def load_tasks():
    tasks={}
    for cid,spec in CASES.items():
        files,device=harness.load_task(package_path(cid),cid)
        assert device['arch']=='gfx90a'
        old,new=spec['mutation']
        assert spec['source'].count(old)==1
        assert files['kernel.hip']==spec['source'].replace(old,new,1),cid
        if 'contract' in spec:
            assert json.loads(files['contract.json'])==spec['contract'],cid
        # Match every public byte against the last published benchmark snapshot.
        for name,content in files.items():
            path=str((package_path(cid)/cid/name).relative_to(ROOT))
            original=subprocess.check_output(['git','show',f'57ea11c:{path}'],cwd=ROOT)
            assert original==content.encode(),(cid,name)
        tasks[cid]=files
    assert len(tasks)==81
    return tasks


def source_paths():
    paths={ROOT/p for p in bench.SOURCE_FILES}
    paths|={ROOT/p for p in ['harness.py','model_client.py','gateway_sweep.py',
                            'remote_evaluator.py','evaluate_suite.py',
                            'research/amd-prs-expanded-20261111/catalog.json']}
    paths|=set((ROOT/'operators').rglob('*.hip'))
    paths|={p for p in (ROOT/'challenge').rglob('*') if p.suffix in ('.py','.hip')}
    paths|={ROOT/'ablation'/p for p in ['__init__.py','experiment.py','runner.py','suite.py']}
    paths|={package_path(cid)/cid/name for cid in CASES for name in harness.PACKAGE_FILES}
    return sorted(paths)


def configuration(tasks,commands):
    catalog=json.loads((RESULTS/'gateway-models.json').read_text())
    models=[next(m for m in catalog['models'] if m['id']==name) for name in MODELS]
    return dict(version='wavefix-ablation-v1',task_ids=list(CASES),models=models,
        conditions=list(experiment.CONDITIONS),repetitions=1,execution_repeats=REPEATS,
        max_output_tokens=16384,temperature='provider default',reasoning_effort='provider default',
        api_timeout_seconds=300,shuffle_seed=SEED,api_workers=WORKERS,gpu_workers=len(commands),
        source_sha256={str(p.relative_to(ROOT)):bench.digest(p) for p in source_paths()},
        package_sha256={cid:harness.fingerprint(files) for cid,files in tasks.items()},
        definition_sha256={cid:bench.definition_digest(cid) for cid in CASES},
        prompts=dict(base=experiment.BASE,policies=experiment.POLICIES,
                     task=experiment.TASK,self_review=experiment.SELF_REVIEW,
                     messages_sha256={cid:{c:harness.fingerprint(experiment.messages(files,c))
                                          for c in experiment.CONDITIONS} for cid,files in tasks.items()}),
        evaluator_commands=commands,
        interpretation='One independent episode per cell. Paired task differences are descriptive; tasks share mechanisms. No performance threshold. Deployment IDs do not verify underlying weights.')


def schedule(models):
    # Start with the long-context cases; shuffle conditions/models inside each
    # task block. All 81 remain in the denominator of the complete experiment.
    rng=random.Random(SEED)
    ids=sorted(CASES,key=lambda c:(0 if c.startswith('ch') else 1 if int(c[3:])>48 else 2,c))
    jobs=[]
    for cid in ids:
        block=[dict(model=m['id'],case_id=cid,condition=c) for m in models for c in experiment.CONDITIONS]
        rng.shuffle(block);jobs.extend(block)
    return jobs


def freeze(output,commands):
    output.mkdir(parents=True,exist_ok=False)
    tasks=load_tasks();config=configuration(tasks,commands)
    commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    for path,digest in config['source_sha256'].items():
        data=subprocess.check_output(['git','show',f'{commit}:{path}'],cwd=ROOT)
        assert hashlib.sha256(data).hexdigest()==digest,path
    manifest=dict(frozen_at_utc=datetime.now(timezone.utc).isoformat(),source_commit=commit,configuration=config)
    bench.write_json(output/'manifest.json',manifest)
    bench.write_json(output/'schedule.json',schedule(config['models']))
    print(json.dumps(dict(frozen=True,source_commit=commit,episodes=len(CASES)*len(MODELS)*len(experiment.CONDITIONS))))


def run(output):
    frozen=json.loads((output/'manifest.json').read_text());config=frozen['configuration']
    tasks=load_tasks()
    assert configuration(tasks,config['evaluator_commands'])==config,'Changed frozen inputs'
    jobs=json.loads((output/'schedule.json').read_text())
    assert jobs==schedule(config['models'])
    devices=[RemoteEvaluator(c).device() for c in config['evaluator_commands']]
    assert all(d['arch']=='gfx90a' for d in devices)
    experiment.saved_json(output/'devices.json',devices)
    evaluator=EvaluatorPool(config['evaluator_commands'])
    by_model={m['id']:m for m in config['models']}

    def job(item):
        model=by_model[item['model']];cid=item['case_id'];condition=item['condition']
        folder=output/'episodes'/condition/model_slug(model['id'])/cid
        base,protocol=model_route(model,GATEWAY)
        client=ChatClient(base,model['id'],'AMD_LLM_GATEWAY_KEY',timeout=300,protocol=protocol,
                         token_parameter='max_tokens' if protocol=='chat_stream' else 'max_completion_tokens',
                         auth_header='Ocp-Apim-Subscription-Key',auth_prefix='')
        client=experiment.JournalClient(client,folder/'api-calls')
        result=experiment.run_episode(cid,tasks[cid],condition,client,evaluator,folder)
        return dict(item,status=result['status'],success=result['success'],attempts=result['attempt_count'])

    results=[];errors=[];todo=iter(jobs)
    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        active={pool.submit(job,item):item for item in [next(todo) for _ in range(min(WORKERS,len(jobs)))]}
        while active:
            finished,_=wait(active,return_when=FIRST_COMPLETED)
            for future in finished:
                item=active.pop(future)
                try:
                    result=future.result();results.append(result);print(json.dumps(result),flush=True)
                except Exception as ex:
                    error=dict(item,type=type(ex).__name__,error=str(ex))
                    errors.append(error);print(json.dumps(error),flush=True)
            # Atomic progress updates make concurrent reporting safe.
            progress=output/'progress.tmp.json'
            bench.write_json(progress,dict(utc=datetime.now(timezone.utc).isoformat(),completed=len(results),
                             scheduled=len(jobs),errors=errors,results=results))
            progress.replace(output/'progress.json')
            if not errors:
                for _ in range(WORKERS-len(active)):
                    item=next(todo,None)
                    if item is not None:active[pool.submit(job,item)]=item
    if errors:raise RuntimeError('Infrastructure error stopped scheduling; saved responses must be resumed, not resampled.')
    bench.write_json(output/'sealed.json',dict(completed=len(results),scheduled=len(jobs),
        sealed_at_utc=datetime.now(timezone.utc).isoformat(),manifest_sha256=bench.digest(output/'manifest.json')))


if __name__=='__main__':
    install()
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('action',choices=['freeze','run'])
    p.add_argument('--output',type=Path,default=ROOT/'runs/ablation-mi250-20261118')
    p.add_argument('--commands',type=Path)
    a=p.parse_args()
    if a.action=='freeze':
        if a.commands is None:p.error('freeze requires --commands')
        freeze(a.output,json.loads(a.commands.read_text()))
    else:run(a.output)
