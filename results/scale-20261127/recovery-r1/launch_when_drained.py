import json, subprocess, sys, time
from pathlib import Path
from ablation.runner import install
install()
import bench
from multi_model.run import RUN, OUTPUT, ROOT, now
from multi_model.resume_r1 import prepare, verify
folder=OUTPUT/'recovery-r1'
started=time.monotonic()
while True:
    old=Path('/proc/71779/stat')
    ended=not old.exists() or old.read_text().split()[2]=='Z'
    progress=json.loads((RUN/'progress.json').read_text())
    if ended and not progress['active']:
        break
    if time.monotonic()-started > 3600:
        raise RuntimeError('Old controller did not drain within one hour; no overlapping restart')
    time.sleep(10)
ledger=prepare(RUN)
config,_=verify(RUN)
assert not (folder/'launch.json').exists()
with (folder/'supervisor.log').open('ab') as log:
    process=subprocess.Popen([sys.executable,'-m','multi_model.resume_r1','supervise'],cwd=ROOT,
        stdin=subprocess.DEVNULL,stdout=log,stderr=subprocess.STDOUT,start_new_session=True)
record=dict(utc=now(),supervisor_pid=process.pid,
    manifest_sha256=bench.digest(RUN/'manifest.json'),
    recovery_ledger_sha256=bench.digest(RUN/'recoveries/http-response-r1/ledger.json'),
    completed_preserved=ledger['completed_at_preparation'],
    artifacts_preserved=len(ledger['preserved_artifact_sha256']),
    closed_interrupted_requests=len(ledger['interrupted_calls']),
    extra_transport_attempts=0,global_workers=config['global_workers'],gpu_slots=len(config['devices']))
bench.write_json(folder/'launch.json',record)
print(json.dumps(record),flush=True)
