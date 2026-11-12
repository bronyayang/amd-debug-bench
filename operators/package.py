#!/usr/bin/env python3
"""Package a cohort from explicit validation runs, preserving each case's origin."""
import argparse
import json
from pathlib import Path
import shutil
import sys
import tempfile
from types import SimpleNamespace

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import bench


def package(root, runs, destination, output):
    selected=[c['case_id'] for c in json.loads((root/'manifest.json').read_text())['cases']]
    bench.verify_definitions(root,selected)
    summaries={run:json.loads((root/'validation'/run/'summary.json').read_text()) for run in runs}
    origins={}
    for run,summary in summaries.items():
        for entry in summary['cases']:
            cid=entry['case_id']
            if cid in selected and entry['admitted'] and entry['definition_sha256']==bench.definition_digest(cid):
                origins[cid]=(run,entry)
    missing=set(selected)-origins.keys()
    if missing:
        raise ValueError('No current passing validation for: '+','.join(sorted(missing)))
    if destination.exists():
        raise FileExistsError(destination)
    destination.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=destination.parent) as temp:
        temporary=Path(temp)
        ready=temporary/'ready'; ready.mkdir()
        for run in runs:
            ids=[cid for cid,(origin,_) in origins.items() if origin==run]
            if not ids: continue
            bench.pack(SimpleNamespace(root=root,run=run,cases=','.join(ids),destination=temporary/run))
            for cid in ids:
                shutil.move(str(temporary/run/cid),ready/cid)
        ready.rename(destination)
    entries=[dict(origins[cid][1],validation_run=origins[cid][0]) for cid in selected]
    report={'admitted_count':len(entries),'all_admitted':True,'cases':entries,
            'operator_invocations':sum(v.get('operator_invocations',0) for c in entries for v in c['variants'].values()),
            'total_attempted_operator_invocations':sum(s.get('operator_invocations',0) for s in summaries.values()),
            'validation_runs':{run:str(root/'validation'/run/'summary.json') for run in runs},
            'environments':{run:s['environment'] for run,s in summaries.items()},
            'package_hashes':{cid:{p.name:bench.digest(p) for p in sorted((destination/cid).iterdir())} for cid in selected},
            'llm_evaluation_performed':False,
            'repair_scope':'L1: local semantic repair; L2: operator repair; L3: repair across stages or interfaces.',
            'model_performance':'Measured separately from repair-scope classification.'}
    bench.write_json(output,report)
    print(json.dumps({'packaged':len(entries),'destination':str(destination),
                      'operator_invocations':report['operator_invocations']}))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',type=Path,required=True)
    p.add_argument('--runs',nargs='+',required=True,help='Chronological order; last current admitted result wins.')
    p.add_argument('--destination',type=Path,required=True)
    p.add_argument('--output',type=Path,required=True)
    a=p.parse_args()
    package(a.root,a.runs,a.destination,a.output)
