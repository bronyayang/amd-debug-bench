"""Audit and aggregate measured GPU latency ratios without launching GPU work."""
import csv
import hashlib
import json
import math
import statistics
from collections import Counter
from pathlib import Path

import bench
from ablation.runner import CASES, install
from performance.prepare import OUTPUT

COLLECTED=bench.HERE/'runs/performance-mi250-20261129/collected'


def read(p):return json.loads(p.read_text())


def geo(values):
    return math.exp(statistics.fmean(math.log(x) for x in values)) if values else None


def summarize(rows):
    ratios=[r['ratio'] for r in rows if r['ratio'] is not None]
    return dict(eligible=len(rows),measured=len(ratios),geomean_ratio=geo(ratios),
        median_ratio=statistics.median(ratios) if ratios else None,
        faster_10pct=sum(x<1/1.1 for x in ratios),within_10pct=sum(1/1.1<=x<=1.1 for x in ratios),
        slower_10pct=sum(x>1.1 for x in ratios),slower_2x=sum(x>2 for x in ratios),
        slower_5x=sum(x>5 for x in ratios),max_ratio=max(ratios) if ratios else None,
        min_ratio=min(ratios) if ratios else None)


def audit_result(folder,result,settings):
    if result['status']!='measured':return None
    assert result['settings_sha256']==hashlib.sha256(json.dumps(settings,sort_keys=True).encode()).hexdigest()
    cid=result['case_id']
    expected=[f'{subset}-{i+1:02d}' for subset in ('visible','heldout') for i in range(len(CASES[cid][subset]))]
    assert [t['test_id'] for t in result['configurations']]==expected
    for config in result['configurations']:
        attempts=[read(folder/f"{config['test_id']}-attempt-{n}.json") for n in range(1,config['attempts']+1)]
        for attempt in attempts:
            phases=attempt['phases'];assert [p['variant'] for p in phases]==settings['phase_order']
            for field in ('input_sha256','reference_sha256'):
                assert len({json.dumps(p[field],sort_keys=True) for p in phases})==1
            for phase in phases:
                t=phase['timing']
                assert t['graph_operations']==settings.get('batch_operations',{}).get(cid,{}).get(config['test_id'],settings['graph_operations'])
                assert len(t['samples_us'])==settings['samples_per_phase']
                assert all(math.isfinite(x) and x>0 for x in t['samples_us'])
                assert statistics.median(t['samples_us'])==t['median_us']
                assert phase['correct']==all(phase['checks'].values())
            base=[p for p in phases if p['variant']=='working']
            repair=[p for p in phases if p['variant']=='repair']
            stable=all(len({p['output_sha256'] for p in q})==1 for q in (base,repair))
            assert attempt['correct']==(all(p['correct'] for p in phases) and stable)
            before,after=[p['timing']['median_us'] for p in base]
            assert attempt['baseline_drift']==max(before/after,after/before)
            assert attempt['accepted']==(attempt['correct'] and attempt['baseline_drift']<=settings['max_baseline_drift'])
            a=statistics.median([x for p in base for x in p['timing']['samples_us']])
            b=statistics.median([x for p in repair for x in p['timing']['samples_us']])
            assert (a,b,b/a)==(attempt['working_us'],attempt['repair_us'],attempt['latency_ratio'])
        last=attempts[-1]
        assert config['accepted']==last['accepted']
        assert config['latency_ratio']==(last['latency_ratio'] if last['accepted'] else None)
        assert len(attempts)==1 or (not attempts[0]['accepted'] and attempts[0]['correct'])
    assert result['complete']==all(t['accepted'] for t in result['configurations'])
    return geo([t['latency_ratio'] for t in result['configurations']]) if result['complete'] else None


def analyze():
    install()
    m=read(OUTPUT/'manifest.json');settings=m['settings']
    original=list(csv.DictReader((bench.HERE/'results/course-mi250-20261127/analysis/patches.csv').open()))
    patches={(r['model'],r['condition'],r['case_id']):r for r in original}
    rows=[];unique=[];missing=[];config_rows=[];control_rows=[]
    for cid,entry in m['cases'].items():
        p=COLLECTED/'performance-controls'/cid/'working'
        control=read(p/'result.json');ratio=audit_result(p,control,settings)
        control_rows.append(dict(case_id=cid,ratio=ratio,complete=control.get('complete',False),
            min_config_ratio=min(t['latency_ratio'] for t in control.get('configurations',[]) if t['latency_ratio'] is not None),
            max_config_ratio=max(t['latency_ratio'] for t in control.get('configurations',[]) if t['latency_ratio'] is not None)))
        for source,metadata in entry['sources'].items():
            folder=COLLECTED/'performance-output'/cid/source
            if not (folder/'result.json').exists():missing.append((cid,source));continue
            result=read(folder/'result.json')
            assert result['source_sha256']==source and result['case_id']==cid
            ratio=audit_result(folder,result,settings)
            if result['status']=='measured':assert result['working_sha256']==entry['working_sha256']
            base=dict(case_id=cid,source_sha256=source,ratio=ratio,
                group='pipeline' if cid.startswith('ch') else 'operator' if CASES[cid].get('backend')=='operator' else 'compact',
                level=CASES[cid].get('proposed_tier','L1'),
                status=result['status'],complete=result.get('complete',False),
                unavailable_configs=[t['test_id'] for t in result.get('configurations',[]) if not t['accepted']],
                error=result.get('error'),seconds=result.get('seconds'))
            unique.append(base)
            for ep in metadata['episodes']:
                patch=patches[ep['model'],ep['condition'],cid]
                assert patch['success']=='True'
                rows.append(dict(model=ep['model'],condition=ep['condition'],**base,
                    features_present=json.loads(patch['features_present']),
                    removed_features=json.loads(patch['removed_features']),
                    matches_working_tokens=patch['matches_healthy_tokens']=='True'))
            for t in result.get('configurations',[]):config_rows.append(dict(case_id=cid,source_sha256=source,**t))
    conditions=['no_report','one_response','self_review','feedback']
    common={c:sorted(set.intersection(*[{r['case_id'] for r in rows if r['model']==model and r['condition']==c and r['ratio'] is not None}
                        for model in m['models']])) for c in conditions}
    metrics=dict(complete=not missing,eligible_episodes=m['successful_episodes'],unique_sources=m['unique_sources'],
        missing=missing,controls=control_rows,unique_summary=summarize(unique),
        episode_summary=summarize(rows),common_tasks=common,
        by_model_condition=[dict(model=model,condition=c,**summarize([r for r in rows if r['model']==model and r['condition']==c]),
            common_task_summary=summarize([r for r in rows if r['model']==model and r['condition']==c and r['case_id'] in common[c]]))
            for model in m['models'] for c in conditions],
        by_group={g:summarize([r for r in rows if r['group']==g]) for g in ('compact','operator','pipeline')},
        by_condition={c:summarize([r for r in rows if r['condition']==c]) for c in conditions},
        by_feature={feature:{action:summarize([r for r in rows if feature in r['features_present']
            and (feature in r['removed_features'])==(action=='removed')]) for action in ('retained','removed')}
            for feature in ('mfma','buffer_load','dpp','ds_bpermute','ballot','readfirstlane')},
        unavailable=[r for r in unique if r['ratio'] is None],
        configurations=len(config_rows),accepted_configurations=sum(t['accepted'] for t in config_rows),
        expected_configurations=sum(len(entry['sources'])*(len(CASES[cid]['visible'])+len(CASES[cid]['heldout']))
                                    for cid,entry in m['cases'].items()),
        repeated_blocks=sum(t['attempts']>1 for t in config_rows),
        interpretation=m['settings']['interpretation'])
    assert len(rows)+sum(len(m['cases'][cid]['sources'][source]['episodes']) for cid,source in missing)==m['successful_episodes']
    assert len(unique)+len(missing)==m['unique_sources']
    out=OUTPUT/'analysis';out.mkdir(exist_ok=True)
    bench.write_json(out/'metrics.json',metrics)
    for name,values in [('episodes',rows),('unique-sources',unique),('configurations',config_rows)]:
        if values:
            with (out/(name+'.csv')).open('w',newline='') as f:
                w=csv.DictWriter(f,fieldnames=list(values[0]),lineterminator='\n');w.writeheader()
                w.writerows({k:json.dumps(v) if isinstance(v,(dict,list)) else v for k,v in row.items()} for row in values)
    print(json.dumps({k:metrics[k] for k in ['complete','episode_summary','unique_summary','configurations','accepted_configurations','repeated_blocks']},indent=2))
    return metrics


if __name__=='__main__':analyze()
