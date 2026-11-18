"""Recorded Qwen transport recovery; preserve prompts, patches, and scores.

Only the response delivery changes: nonstreaming chat -> streaming chat.
Never run preparation while the original driver is still active.
"""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import shutil
import subprocess

import bench
import harness
from ablation import suite, experiment
from ablation.runner import install
from model_client import ChatClient

MODEL='Qwen3.8-Flash-Next'
LABEL='qwen-streaming-r1'
OriginalJournal=experiment.JournalClient
LEDGER=None
RUN=None


def prepare(run):
    archive=run/'recoveries'/LABEL
    if archive.exists():raise FileExistsError('Recovery exists; use its recorded ledger.')
    archive.mkdir(parents=True)
    records=[];counts={};completed=[]
    for p in sorted((run/'episodes').glob('*/*/*/result.json')):
        completed.append(dict(path=str(p.relative_to(run)),sha256=bench.digest(p)))
    for p in sorted((run/'episodes').glob('*/*/*/api-calls/*/call-*.json')):
        if p.parents[3].name!=suite.model_slug(MODEL):continue
        r=json.loads(p.read_text());relative=p.relative_to(run)
        destination=archive/relative;destination.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(p,destination)
        key=str(p.parent.relative_to(run));counts[key]=counts.get(key,0)+1
        records.append(dict(path=str(relative),sha256=bench.digest(p),previous_status=r['status']))
        if r['status']=='inflight':
            r.update(status='interrupted_unknown',possibly_billed=True,
                recovery_note='Original driver explicitly stopped after repeated long-request timeouts. No response was saved; provider completion and billing are unknown.')
            bench.write_json(p,r)
    commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=bench.HERE,text=True).strip()
    value=dict(label=LABEL,utc=datetime.now(timezone.utc).isoformat(),model=MODEL,
        original_manifest_sha256=bench.digest(run/'manifest.json'),source_commit=commit,
        adapter_sha256=bench.digest(__file__),from_protocol='chat',to_protocol='chat_stream',
        api_timeout_seconds=300,output_token_parameter='max_completion_tokens',
        additional_transport_retries=2,prior_call_count_by_request=counts,
        preserved_completed_episodes=completed,prior_call_records=records,
        policy='Preserve every completed success and failure and all saved responses. Same messages, output cap, defaults, proposal limits, selection, and GPU checker. Allow up to three streaming transport attempts per pending request. Interrupted calls retain unknown billing; they are not scored repairs.')
    bench.write_json(archive/'ledger.json',value)
    return value


def new_client(base,model,*args,**kwargs):
    if model==MODEL:
        kwargs['protocol']='chat_stream'
        # Keep the same output-token parameter as the original Qwen requests.
        kwargs['token_parameter']='max_completion_tokens'
    return ChatClient(base,model,*args,**kwargs)


class RecoveryJournal(OriginalJournal):
    def complete(self,messages,max_tokens):
        if self.client.model==MODEL:
            key=harness.fingerprint(dict(messages=messages,max_tokens=max_tokens))
            relative=str((self.folder/key).relative_to(RUN))
            self.retries=2+LEDGER['prior_call_count_by_request'].get(relative,0)
        return super().complete(messages,max_tokens)


def run(output):
    global LEDGER,RUN
    RUN=output.resolve()
    ledger=RUN/'recoveries'/LABEL/'ledger.json'
    LEDGER=json.loads(ledger.read_text())
    assert LEDGER['adapter_sha256']==bench.digest(__file__)
    assert LEDGER['original_manifest_sha256']==bench.digest(RUN/'manifest.json')
    for item in LEDGER['preserved_completed_episodes']:
        assert bench.digest(RUN/item['path'])==item['sha256']
    suite.ChatClient=new_client
    experiment.JournalClient=RecoveryJournal
    suite.run(RUN)


if __name__=='__main__':
    install();p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output',type=Path,default=bench.HERE/'runs/ablation-mi250-20261118')
    p.add_argument('--prepare-only',action='store_true');a=p.parse_args()
    if a.prepare_only:print(json.dumps(prepare(a.output),indent=2))
    else:run(a.output)
