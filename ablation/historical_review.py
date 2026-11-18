"""Analyze saved earlier patches without pooling their different experiments."""
from collections import Counter, defaultdict
import csv
import json
from pathlib import Path
import re
import statistics

import bench
import harness
from ablation.report import FEATURES, patch_metrics, without_comments
from ablation.runner import CASES, install
from ablation.suite import package_path
from gateway_sweep import model_slug


def main():
    out=bench.HERE/'results/ablation-mi250-20261118/historical-patch-analysis'
    out.mkdir(parents=True,exist_ok=True);rows=[]
    for label,name in [('original_72','evaluation-mi250-20261112'),('pipelines_9','challenge-mi250-20261113')]:
        run=bench.HERE/'runs'/name;manifest=json.loads((run/'manifest.json').read_text())
        config=manifest.get('configuration',manifest)
        models={model_slug(m['id']):m['id'] for m in config['models']}
        for path in sorted((run/'episodes').glob('*/*/*/result.json')):
            r=json.loads(path.read_text());cid=r['case_id'];folder=path.parent
            assert r['status']=='completed'
            final=folder/'final.hip'
            if not final.exists():continue
            files,_=harness.load_task(package_path(cid),cid)
            assert harness.fingerprint(files)==config['package_sha256'][cid]
            spec=CASES[cid];old,new=spec['mutation'];faulty=spec['source'].replace(old,new,1)
            assert faulty==files['kernel.hip']
            source=final.read_text();facts=patch_metrics(faulty,spec['source'],source)
            rows.append(dict(experiment=label,model=models[folder.parent.name],condition=r['condition'],
                case_id=cid,success=r['success'],level=spec.get('proposed_tier','L1'),
                eligible_features=[n for n,p in FEATURES.items() if re.search(p,without_comments(faulty))],
                source_sha256=bench.digest(final),**facts))
    groups=defaultdict(list)
    for r in rows:groups[r['experiment'],r['model'],r['condition']].append(r)
    summaries=[]
    for (experiment,model,condition),values in sorted(groups.items()):
        passed=[r for r in values if r['success']]
        summaries.append(dict(experiment=experiment,model=model,condition=condition,
            submitted_final_sources=len(values),passing_final_sources=len(passed),
            matches_healthy_tokens=sum(r['matches_healthy_tokens'] for r in passed),
            passing_sources_removing_any_feature=sum(bool(r['removed_features']) for r in passed),
            removed_feature_counts=dict(Counter(n for r in passed for n in r['removed_features'])),
            eligible_feature_counts=dict(Counter(n for r in passed for n in r['eligible_features'])),
            median_added_plus_deleted_lines=statistics.median(r['added_lines']+r['deleted_lines'] for r in passed)))
    bench.write_json(out/'metrics.json',dict(total_final_sources=len(rows),groups=summaries,
        note='Historical experiments remain separate. Features are lexical source markers, not compiled ISA. Reference-token equality is descriptive, not a correctness metric. Line changes include formatting.'))
    with (out/'patches.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
    lines=['# Historical patch analysis','',
        'This analysis reuses saved repairs. It makes no model/GPU calls and does not combine the different historical protocols into one accuracy estimate.','',
        '| Experiment | Model | Condition | Passing sources | Same tokens as healthy source | Remove an original GPU feature |',
        '|---|---|---|---:|---:|---:|']
    for s in summaries:
        lines.append(f"| {s['experiment']} | {s['model']} | {s['condition']} | {s['passing_final_sources']} | {s['matches_healthy_tokens']} | {s['passing_sources_removing_any_feature']} |")
    lines+=['','Feature disappearance is detected after stripping comments while preserving inline-assembly strings. It indicates a source change worth reviewing, not a speed regression or violation of the score.',
        'A correct alternative algorithm need not match the healthy implementation. Conversely, numerical success does not establish race freedom or absence of invalid memory accesses.',
        'Models can remove an intrinsic while leaving an equivalent implementation elsewhere; compiled instruction behavior requires separate measurement. See the prior experiment analyses for manual findings.']
    (out/'README.md').write_text('\n'.join(lines)+'\n')
    print(json.dumps(summaries,indent=2))


if __name__=='__main__':install();main()
