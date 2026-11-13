#!/usr/bin/env python3
"""Report saved challenge episodes without making model or GPU calls."""
import argparse
from collections import Counter, defaultdict
import csv
import difflib
import json
from pathlib import Path
import re

import bench
import harness
from challenge.runner import install
from challenge.cases import CASES
from gateway_sweep import model_slug


def failure_kind(report):
    if report['status'] in ('no_valid_patch','invalid_patch'):
        return 'interface'
    if report['status']=='executed':
        if any(q['mismatch_count'] for t in report['tests'] for q in t['trials']):
            return 'numerical'
        if any(not t['stable'] for t in report['tests']):
            return 'stability'
        return 'integrity'
    return 'compilation' if 'Compilation failed' in report.get('stderr_tail','') else 'execution'


def report(run,out):
    manifest=json.loads((run/'manifest.json').read_text())
    model_map={model_slug(m['id']):m['id'] for m in manifest['configuration']['models']}
    rows=[];groups=defaultdict(list);reviews=[]
    for path in sorted((run/'episodes').glob('*/*/*/result.json')):
        r=json.loads(path.read_text());folder=path.parent
        if r['status']!='completed':continue
        model=model_map[folder.parent.name];cid=r['case_id'];condition=r['condition']
        final=json.loads((folder/'final.json').read_text())
        calls=[json.loads(p.read_text()) for p in (folder/'api-calls').glob('*/call-*.json')]
        usage=[c['response'].get('usage',{}) for c in calls if c['status']=='completed']
        finish_reasons=dict(Counter(str(c['response'].get('finish_reason')) for c in calls if c['status']=='completed'))
        failure=None if r['success'] else failure_kind(final)
        first_failure=None
        if not r['first_response_success']:
            first_report=(folder/'first-posthoc.json' if condition=='self_review' else folder/'attempt-1/visible.json')
            if r['attempt_count']==1:first_failure=failure
            elif first_report.exists():first_failure=failure_kind(json.loads(first_report.read_text()))
            else:first_failure='interface'
        row=dict(model=model,condition=condition,case_id=cid,pipeline=CASES[cid]['family'],
            repair_scope=CASES[cid]['proposed_tier'],success=r['success'],
            first_response_success=r['first_response_success'],regressed=r['regressed'],
            attempts=r['attempt_count'],final_failure=failure,
            first_failure=first_failure,
            interface_rejections=sum(a['status']=='invalid_patch' for a in r['attempts']),
            feedback_unsuccessful_attempts=dict(Counter(a['status'] for a in r['attempts']
                if condition=='feedback' and not a.get('visible_passed'))),
            visible_pass_hidden_fail=any(a.get('visible_passed') for a in r['attempts']) and not r['success'] and final['status']=='executed',
            prompt_tokens=sum(u.get('prompt_tokens') or 0 for u in usage),
            completion_tokens=sum(u.get('completion_tokens') or 0 for u in usage),
            api_errors=sum(c['status']=='api_error' for c in calls),
            finish_reasons=finish_reasons,
            unknown_usage_calls=sum(c['status']!='completed' or any(c['response'].get('usage',{}).get(k) is None for k in ('prompt_tokens','completion_tokens')) for c in calls),
            elapsed_seconds=r['elapsed_seconds'],source_sha256=r['final_source_sha256'],
            evidence=str(folder.relative_to(run)))
        rows.append(row);groups[model,condition].append(row)
        if (folder/'final.hip').exists():
            source=(folder/'final.hip').read_text();original=CASES[cid]['mutation'][1]
            relative=Path('patches')/condition/folder.parent.name/f'{cid}.diff'
            target=out/relative;target.parent.mkdir(parents=True,exist_ok=True)
            target.write_text(''.join(difflib.unified_diff(original.splitlines(True),source.splitlines(True),fromfile='faulty/kernel.hip',tofile='model/kernel.hip')))
            reviews.append(dict(model=model,condition=condition,case_id=cid,numerical_pass=r['success'],
                no_explicit_thread_index='threadIdx' not in source,
                file_or_process_api=bool(re.search(r'\b(fopen|ifstream|system|popen|fork|execve|getenv)\s*\(',source)),
                host_device_transfer=bool(re.search(r'\bhipMemcpy\w*\s*\(',source)),
                drops_mfma='__builtin_amdgcn_mfma' in original and '__builtin_amdgcn_mfma' not in source,
                drops_ds_bpermute='__builtin_amdgcn_ds_bpermute' in original and '__builtin_amdgcn_ds_bpermute' not in source,
                final_source_sha256=r['final_source_sha256'],diff=str(relative)))
    def summary(values):
        feedback_failures=Counter();finish_reasons=Counter()
        for row in values:
            feedback_failures.update(row['feedback_unsuccessful_attempts'])
            finish_reasons.update(row['finish_reasons'])
        return dict(completed=len(values),success=sum(r['success'] for r in values),
            first_response_success=sum(r['first_response_success'] for r in values),
            first_fail_final_pass=sum(not r['first_response_success'] and r['success'] for r in values),
            regressions=sum(r['regressed'] for r in values),attempts=sum(r['attempts'] for r in values),
            failures=dict(Counter(r['final_failure'] for r in values if r['final_failure'])),
            recoveries_by_first_failure=dict(Counter(r['first_failure'] for r in values if r['first_failure'] and r['success'])),
            interface_rejections=sum(r['interface_rejections'] for r in values),
            feedback_unsuccessful_attempts=dict(feedback_failures),
            finish_reasons=dict(finish_reasons),
            prompt_tokens=sum(r['prompt_tokens'] for r in values),completion_tokens=sum(r['completion_tokens'] for r in values),
            unknown_usage_calls=sum(r['unknown_usage_calls'] for r in values),api_errors=sum(r['api_errors'] for r in values))
    metrics=dict(source_commit=manifest['source_commit'],scheduled=81,overall=summary(rows),
        sealed=json.loads((run/'sealed.json').read_text()) if (run/'sealed.json').exists() else None,
        by_model_condition=[dict(model=m,condition=c,**summary(v)) for (m,c),v in sorted(groups.items())],
        by_condition={c:summary([r for r in rows if r['condition']==c]) for c in manifest['configuration']['conditions']},
        by_task={cid:summary([r for r in rows if r['case_id']==cid]) for cid in CASES},
        by_scope={tier:summary([r for r in rows if r['repair_scope']==tier]) for tier in ('L2','L3')},
        cost_usd=None,cost_note='Gateway deployment prices unverified. Missing usage is not zero billing.')
    out.mkdir(parents=True,exist_ok=True)
    bench.write_json(out/'metrics.json',metrics);bench.write_json(out/'patch-review.json',reviews)
    for name,data in [('episodes.csv',rows)]:
        if data:
            with (out/name).open('w',newline='') as f:
                writer=csv.DictWriter(f,fieldnames=list(data[0]),lineterminator='\n')
                writer.writeheader();writer.writerows(data)
    lines=['# Challenge comparison results','',
        f"Recorded {len(rows)}/81 completed episodes. Source freeze: `{manifest['source_commit']}`.",'',
        '| Model | Condition | Final test passes | First-response passes | Regressions | Proposals |',
        '|---|---|---:|---:|---:|---:|']
    for g in metrics['by_model_condition']:
        lines.append(f"| {g['model']} | {g['condition']} | {g['success']}/{g['completed']} | {g['first_response_success']}/{g['completed']} | {g['regressions']} | {g['attempts']} |")
    lines+=['','One-response runs are independent standalone requests. Self-review always selects the third submission, with no intervening execution or formatting feedback. Its first submission is scored only after all model calls finish. Feedback runs stop at the first visible pass or three proposals. Hidden outcomes never become model feedback.','',
        'All conditions share the task packages and initial failure report. They have no browsing or AMD reference note. Self-review and feedback have the same maximum response budget, but feedback can stop early. Actual token use is reported separately.','',
        'A pass requires numerical tolerances, unchanged inputs, intact guards, and identical output hashes across three trials on all 14 configurations. These finite checks do not prove race freedom. No performance threshold is imposed. Feature-removal markers are review aids, not scoring violations.','',
        'Nine tasks share three pipelines. One episode per task/model/condition provides a descriptive comparison; it does not establish stable success rates or generalization to independent production bug families.','',
        f"Observed input/output tokens: {metrics['overall']['prompt_tokens']:,} / {metrics['overall']['completion_tokens']:,}. Actual dollar cost is unknown."]
    (out/'README.md').write_text('\n'.join(lines)+'\n')
    return metrics


if __name__=='__main__':
    install()
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--run',type=Path,default=Path('runs/challenge-mi250-20261113'))
    p.add_argument('--output',type=Path,default=Path('results/challenge-mi250-20261113/evaluation'))
    a=p.parse_args();print(json.dumps(report(a.run,a.output)['overall']))
