#!/usr/bin/env python3
"""Exercise the actual remote worker protocol without a model API call."""
import json
from pathlib import Path
import subprocess
import sys

folder=Path('integration');folder.mkdir(exist_ok=False)
checks=[]
for cid in ('amd001','amd055','amd060','amd065'):
    for variant in (('healthy',) if cid=='amd001' else ('healthy','faulty')):
        if cid=='amd001':
            import bench
            source=bench.CASES[cid]['source']
        else:source=(Path('corpus-queue')/'private'/cid/variant/'kernel.hip').read_text()
        request=dict(case_id=cid,source=source,split='visible')
        proc=subprocess.run([sys.executable,'remote_worker.py'],input=json.dumps(request),capture_output=True,text=True,timeout=180)
        prefix=folder/f'{cid}-{variant}'
        prefix.with_suffix('.stdout').write_text(proc.stdout)
        prefix.with_suffix('.stderr').write_text(proc.stderr)
        if proc.returncode:raise RuntimeError(proc.stderr[-2000:])
        report=json.loads(proc.stdout)
        prefix.with_suffix('.json').write_text(json.dumps(report,indent=2)+'\n')
        passed=report.get('status')=='executed' and all(t['passed'] for t in report['tests'])
        if passed!=(variant=='healthy'):raise RuntimeError((cid,variant,report.get('status')))
        checks.append(dict(case_id=cid,variant=variant,passed=passed,trials=sum(len(t['trials']) for t in report['tests'])))
(folder/'summary.json').write_text(json.dumps(dict(status='pass',checks=checks,llm_evaluation_performed=False),indent=2)+'\n')
print(json.dumps(checks))
