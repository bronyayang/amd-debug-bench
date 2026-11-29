"""Freeze every successful selected source for matched performance measurement."""
import csv
import hashlib
import json
from pathlib import Path

import bench
from ablation.runner import CASES, install

ROOT = bench.HERE
OUTPUT = ROOT/'results/performance-mi250-20261129'
INPUT = ROOT/'runs/performance-mi250-20261129/input'
SETTINGS = dict(graph_operations=64, samples_per_phase=15, warmup_seconds=0.1,
                phase_order=['working','repair','repair','working'],
                max_baseline_drift=1.10, max_measurement_attempts=2,
                timer='HIP events around replay of 64 serial complete operations',
                aggregation='Geometric mean of per-configuration latency ratios per task; '
                            'geometric mean of task ratios within a model/condition.',
                inputs='All original visible and heldout configurations, unchanged.',
                eligibility='Every successful selected submission in the seven-model panel. '
                            'Byte-identical source for the same task shares a measurement.',
                correctness='Original CPU reference and guards checked after every timing phase. '
                            'Original repair scores never change.',
                interpretation='Warm repeated GPU execution on original benchmark input sizes. '
                               'Compilation, allocation, CPU launch submission and reference checks excluded. '
                               'No inference of production throughput or optimality of working source.')


def prepare():
    install()
    INPUT.mkdir(parents=True, exist_ok=False)
    OUTPUT.mkdir(parents=True, exist_ok=True)
    rows=list(csv.DictReader((ROOT/'results/course-mi250-20261127/analysis/episodes.csv').open()))
    config=json.loads((ROOT/'runs/course-mi250-20261127/manifest.json').read_text())['configuration']
    cases={cid:dict(definition_sha256=bench.definition_digest(cid),sources={}) for cid in CASES}
    for cid,spec in CASES.items():
        assert cases[cid]['definition_sha256']==config['definition_sha256'][cid]
        path=INPUT/cid/'working.hip';path.parent.mkdir()
        path.write_text(spec['source']);cases[cid]['working_sha256']=bench.digest(path)
    for row in rows:
        if row['success']!='True':continue
        cid,digest=row['case_id'],row['source_sha256']
        original=ROOT/row['evidence']/'final.hip'
        assert bench.digest(original)==digest
        dest=INPUT/cid/(digest+'.hip')
        if not dest.exists():dest.write_bytes(original.read_bytes())
        item=cases[cid]['sources'].setdefault(digest,dict(episodes=[]))
        item['episodes'].append(dict(model=row['model'],condition=row['condition'],
                                    evidence=row['evidence']))
    manifest=dict(version='wavefix-performance-v1',settings=SETTINGS,cases=cases,
        models=json.loads((ROOT/'results/course-mi250-20261127/panel.json').read_text())['models'],
        completed_episode_table_sha256=bench.digest(ROOT/'results/course-mi250-20261127/analysis/episodes.csv'),
        unique_sources=sum(len(v['sources']) for v in cases.values()),
        successful_episodes=sum(len(s['episodes']) for c in cases.values() for s in c['sources'].values()),
        failed_repairs_not_timed=sum(r['success']!='True' for r in rows))
    assert manifest['unique_sources']==1690 and manifest['successful_episodes']==1891
    for path in [INPUT/'manifest.json',OUTPUT/'manifest.json']:bench.write_json(path,manifest)
    print(json.dumps({k:v for k,v in manifest.items() if k not in ('cases','models','settings')}))


if __name__=='__main__':prepare()
