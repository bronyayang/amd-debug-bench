#!/usr/bin/env python3
"""Recover infrastructure-interrupted episodes without resampling saved patches."""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import shutil
import sys
import threading
import time

import bench
import evaluate_suite as suite
import harness
from model_client import ModelError

RECOVERY_MAP = {}
STOP = threading.Event()


def prepare_recovery(run, label):
    archive = run/'recoveries'/label
    if archive.exists():
        raise FileExistsError('Recovery label already exists; use its ledger to resume.')
    archive.mkdir(parents=True)
    records=[]
    for folder in sorted((run/'episodes').glob('*/*/*')):
        result_path=folder/'result.json'
        result=json.loads(result_path.read_text()) if result_path.exists() else None
        if result and result['status']=='completed':
            continue  # Preserve completed successes AND failures.
        relative=folder.relative_to(run)
        destination=archive/relative
        destination.parent.mkdir(parents=True,exist_ok=True)
        records.append({'episode':str(relative),'saved':str(destination.relative_to(run)),
                        'previous_status':result['status'] if result else 'interrupted'})
        shutil.move(str(folder),destination)
    value={'utc':datetime.now(timezone.utc).isoformat(),'label':label,'records':records,
           'policy':'Reuse all completed API responses and non-transport GPU reports. Retry only pending infrastructure work; do not reset the three-patch budget.',
           'adapter_sha256':bench.digest(__file__)}
    bench.write_json(archive/'ledger.json',value)
    return value


class RecoveringClient(suite.RecordedClient):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.saved=RECOVERY_MAP.get(str(self.folder.parent.resolve()))
        self.ready=False
        self.responses={}

    def initialize(self):
        if self.ready:
            return
        self.ready=True
        self.folder.mkdir(parents=True,exist_ok=True)
        if self.saved:
            pending_recorded=set()
            for path in sorted((self.saved/'api-calls').glob('call-*.json')):
                value=json.loads(path.read_text())
                if value['status']=='inflight':
                    pending_recorded.add(value['request_sha256'])
                    value.update(status='interrupted_unknown',possibly_billed=True,
                                 note='The pre-send journal exists, but the prior process saved no response.')
                bench.write_json(self.folder/path.name,value)
                self.count=max(self.count,int(path.stem.split('-')[1]))
                if value['status']=='completed':
                    self.responses[value['request_sha256']]=value['response']
            # A process can stop after receiving a response but before recording an attempt.
            for path in self.saved.glob('attempt-*/response.json'):
                request=json.loads((path.parent/'request.json').read_text())
                key=harness.fingerprint(request)
                response=json.loads(path.read_text())
                if key in self.responses:
                    assert self.responses[key]==response
                else:
                    self.count+=1
                    bench.write_json(self.folder/f'call-{self.count:02d}.json',{
                        'request_sha256':key,'status':'completed','response':response,
                        'reconstructed_from':str(path),'seconds':None})
                    self.responses[key]=response
            # An incomplete request may have been billed even if no response was saved.
            if not (self.saved/'result.json').exists():
                pending=sorted(self.saved.glob('attempt-*/request.json'))
                if pending:
                    key=harness.fingerprint(json.loads(pending[-1].read_text()))
                    if key not in self.responses and key not in pending_recorded:
                        self.count+=1
                        bench.write_json(self.folder/f'call-{self.count:02d}.json',{
                            'request_sha256':key,'status':'interrupted_unknown','usage':None,
                            'possibly_billed':True,'seconds':None,
                            'note':'Previous process ended with a pending request; whether it reached the provider is unknown.'})

    def complete(self,messages,max_tokens):
        self.initialize()
        key=harness.fingerprint({'messages':messages,'max_tokens':max_tokens})
        if key in self.responses:
            response=self.responses.pop(key)
            return response
        if STOP.is_set():
            raise ModelError('Infrastructure circuit breaker is open; no new request sent.')
        for retry in range(self.retries+1):
            self.count+=1
            path=self.folder/f'call-{self.count:02d}.json'
            record={'utc':datetime.now(timezone.utc).isoformat(),'retry':retry,
                    'request_sha256':key,'status':'inflight','usage':None,'possibly_billed':True}
            bench.write_json(path,record)
            started=time.monotonic()
            try:
                response=self.client.complete(messages,max_tokens)
            except ModelError as exc:
                record.update(status='api_error',error=str(exc),seconds=time.monotonic()-started)
                bench.write_json(path,record)
                if retry==self.retries:
                    STOP.set()
                    raise
                time.sleep(self.delay)
            else:
                record.update(status='completed',response=response,seconds=time.monotonic()-started)
                record.pop('usage',None)
                bench.write_json(path,record)
                return response


class RecoveringEvaluator:
    def __init__(self,evaluate,output,saved):
        self.evaluate,self.output,self.saved=evaluate,output,saved

    def __call__(self,cid,candidate,output,split):
        old=self.saved/output.relative_to(self.output)
        if old.exists():
            value=json.loads(old.read_text())
            if value.get('status')!='remote_error':
                old_source=old.parent/('final.hip' if old.name=='final.json' else 'kernel.hip')
                assert old_source.read_bytes()==candidate.read_bytes(), 'Cannot replay different patch'
                bench.write_json(output,value)
                bench.write_json(output.with_suffix('.replayed.json'),{'saved_report':str(old)})
                return value
        return self.evaluate(cid,candidate,output,split)


ORIGINAL_RUN_EPISODE=harness.run_episode


def recovering_episode(cid,files,note,client,evaluate,output,**kwargs):
    if STOP.is_set():
        raise RuntimeError('Infrastructure failed; queued episodes remain unstarted.')
    saved=RECOVERY_MAP.get(str(output.resolve()))
    if saved:
        evaluate=RecoveringEvaluator(evaluate,output,saved)
    result=ORIGINAL_RUN_EPISODE(cid,files,note,client,evaluate,output,**kwargs)
    if result['status'] in ('api_error','evaluator_error'):
        STOP.set()
    return result


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--run',type=Path,required=True)
    p.add_argument('--commands',type=Path,required=True)
    p.add_argument('--label',required=True)
    p.add_argument('--prepare-only',action='store_true')
    args=p.parse_args()
    ledger=args.run/'recoveries'/args.label/'ledger.json'
    value=json.loads(ledger.read_text()) if ledger.exists() else prepare_recovery(args.run,args.label)
    assert value['adapter_sha256']==bench.digest(__file__), 'Recovery adapter changed'
    for record in value['records']:
        RECOVERY_MAP[str((args.run/record['episode']).resolve())]=args.run/record['saved']
    if args.prepare_only:
        print(json.dumps(value))
        return
    suite.RecordedClient=RecoveringClient
    harness.run_episode=recovering_episode
    sys.argv=['evaluate_suite.py','--output',str(args.run),'--commands',str(args.commands),'--resume']
    suite.main()


if __name__=='__main__':
    main()
