"""Existing checker and frozen definitions, combined into one 81-task registry."""
import json
from pathlib import Path
import subprocess
import sys
import time
import uuid

import bench
from cases import CASES as ORIGINAL_CASES
from challenge.cases import CASES as PIPELINE_CASES

CASES=dict(ORIGINAL_CASES, **PIPELINE_CASES)
REPEATS=3


def run_isolated(root, cid, candidate, output, split, repeats):
    command=[sys.executable,'-m','ablation.runner','_worker','--case',cid,
             '--candidate',str(candidate.resolve()),'--cache',str((root/'cache').resolve()),
             '--split',split,'--repeats',str(repeats),'--output',str(output.resolve())]
    output.parent.mkdir(parents=True,exist_ok=True)
    started=time.monotonic()
    try:
        p=subprocess.run(command,capture_output=True,text=True,timeout=150,cwd=bench.HERE)
        stdout,stderr,code=p.stdout,p.stderr,p.returncode
    except subprocess.TimeoutExpired as e:
        stdout,stderr,code=e.stdout or b'',e.stderr or b'','timeout'
        stdout=stdout.decode(errors='replace') if isinstance(stdout,bytes) else stdout
        stderr=stderr.decode(errors='replace') if isinstance(stderr,bytes) else stderr
    output.with_suffix('.stdout').write_text(stdout)
    output.with_suffix('.stderr').write_text(stderr)
    bench.write_json(output.with_suffix('.process.json'),dict(command=command,exit_code=code,
        elapsed_seconds=time.monotonic()-started))
    if code!=0 or not output.exists():
        report=dict(case_id=cid,status='process_failed',exit_code=code,stderr_tail=stderr[-6000:])
        bench.write_json(output,report)
        return report
    return json.loads(output.read_text())


def install():
    # Do not mutate either archived registry. Repeated installation is idempotent.
    bench.CASES=dict(CASES)
    bench.run_isolated=run_isolated
    bench.SOURCE_FILES=list(dict.fromkeys(list(bench.SOURCE_FILES)+[
        'challenge/cases.py','challenge/data.py','ablation/runner.py','native_runtime.py']))


def remote():
    request=json.load(sys.stdin)
    if request.get('action')=='device':
        arch=bench.gpu()
        print(json.dumps(dict(arch=arch,gpu=bench.torch.cuda.get_device_name(0))))
        return
    cid,split=request['case_id'],request['split']
    if cid not in CASES or split not in ('visible','all'): raise ValueError('Invalid task/split')
    source=request['source']
    if not isinstance(source,str) or len(source.encode())>128000: raise ValueError('Invalid source')
    folder=Path('remote-runs')/uuid.uuid4().hex
    folder.mkdir(parents=True)
    candidate=folder/'kernel.hip';candidate.write_text(source)
    report=run_isolated(folder,cid,candidate,folder/'report.json',split,REPEATS)
    report['remote_evidence']=str(folder)
    print(json.dumps(report),flush=True)


if __name__=='__main__':
    install()
    if sys.argv[1:]==['remote']: remote()
    else:
        if sys.argv[1:2]==['build'] and '--cases' not in sys.argv:
            sys.argv.extend(['--cases',','.join(CASES)])
        sys.exit(bench.main())
