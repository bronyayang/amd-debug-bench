"""Read-only metrics and patch review; never make model or GPU calls."""
import argparse
from collections import Counter, defaultdict
import csv
from datetime import datetime, timezone
import difflib
import json
from pathlib import Path
import re

import bench
import harness
from ablation.runner import CASES, install
from gateway_sweep import model_slug
from report_challenge import failure_kind

FEATURES={
    'mfma':r'__builtin_amdgcn_mfma|\bv_mfma_',
    'ds_bpermute':r'__builtin_amdgcn_ds_bpermute|\bds_bpermute',
    'buffer_load':r'__builtin_amdgcn_(?:raw|struct)_buffer_load|\bbuffer_load_',
    'dpp':r'__builtin_amdgcn_(?:mov|update)_dpp|\brow_shr:|\brow_bcast:',
    'readfirstlane':r'__builtin_amdgcn_readfirstlane|\bv_readfirstlane_',
    'ballot':r'\b__ballot',
    'packed_arithmetic':r'__builtin_amdgcn_pk_|\bv_pk_',
}


def without_comments(source):
    # Preserve strings (including inline assembly) when stripping comments.
    return re.sub(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|//[^\n]*|/\*.*?\*/',
                  lambda m:'' if m[0].startswith(('//','/*')) else m[0],source,flags=re.S)


def tokens(source):
    return re.findall(r'"(?:\\.|[^"\\])*"|\w+|==|!=|<=|>=|<<|>>|&&|\|\||\+\+|--|->|::|\S',without_comments(source))


def changed_lines(before,after):
    changed=set();inserted=0
    for tag,i,j,k,l in difflib.SequenceMatcher(None,before.splitlines(),after.splitlines(),autojunk=False).get_opcodes():
        if tag!='equal':changed.update(range(i,j));inserted+=l-k
    return changed,inserted


def patch_metrics(faulty,healthy,source):
    changed,added=changed_lines(faulty,source)
    injection,_=changed_lines(faulty,healthy)
    before,after=without_comments(faulty),without_comments(source)
    return dict(added_lines=added,deleted_lines=len(changed),source_lines=len(source.splitlines()),
        matches_healthy_tokens=tokens(source)==tokens(healthy),
        unchanged_faulty_tokens=tokens(source)==tokens(faulty),
        changed_original_lines_at_injection=len(changed&injection),
        changed_original_lines_outside_injection=len(changed-injection),
        injection_original_lines=len(injection),
        removed_features=[name for name,pattern in FEATURES.items() if re.search(pattern,before) and not re.search(pattern,after)],
        file_or_process_api=bool(re.search(r'\b(fopen|ifstream|system|popen|fork|execve|getenv)\s*\(',after)),
        host_device_transfer=bool(re.search(r'\bhipMemcpy\w*\s*\(',after)))


def submission_issue(response):
    if response.get('finish_reason')=='length' and not response.get('content','').strip():
        return 'empty_at_output_limit'
    try:harness.extract_kernel(response.get('content',''))
    except ValueError:return 'invalid_submission'
    return None


def summarize(rows):
    return dict(completed=len(rows),passed=sum(r['success'] for r in rows),
        first_passed=sum(r['first_response_success'] for r in rows),
        recovered=sum(r['success'] and not r['first_response_success'] for r in rows),
        regressed=sum(r['regressed'] for r in rows),proposals=sum(r['attempts'] for r in rows),
        visible_pass_hidden_fail=sum(r['visible_pass_hidden_fail'] for r in rows),
        failures=dict(Counter(r['failure'] for r in rows if r['failure'])),
        empty_output_limit_proposals=sum(r.get('empty_output_limit_proposals',0) for r in rows),
        final_submission_issues=dict(Counter(r['final_submission_issue'] for r in rows if r.get('final_submission_issue'))),
        recoveries_by_initial_failure=dict(Counter(r.get('first_failure_kind','unclassified') for r in rows
            if r['success'] and not r['first_response_success'])))


def report(run,out):
    manifest=json.loads((run/'manifest.json').read_text());config=manifest['configuration']
    model_map={model_slug(m['id']):m['id'] for m in config['models']}
    rows=[];reviews=[];incomplete_files=[];out.mkdir(parents=True,exist_ok=True)
    for path in sorted((run/'episodes').glob('*/*/*/result.json')):
        try:r=json.loads(path.read_text())
        except json.JSONDecodeError:incomplete_files.append(str(path));continue
        if r['status']!='completed':continue
        folder=path.parent;cid=r['case_id'];spec=CASES[cid]
        final=json.loads((folder/'final.json').read_text())
        assert r['success']==harness.passed(final,cid,'all'),path
        candidate=folder/'final.hip'
        if candidate.exists():assert bench.digest(candidate)==r['final_source_sha256'],path
        visible=harness.passed(dict(final,tests=[t for t in final.get('tests',[]) if t['test_id'].startswith('visible-')]),cid,'visible')
        hidden_bad=any(not t['passed'] or not t['stable'] for t in final.get('tests',[]) if t['test_id'].startswith('heldout-'))
        responses=[json.loads((folder/f'attempt-{i}'/'response.json').read_text())
                   for i in range(1,r['attempt_count']+1)]
        first_failure=None
        if not r['first_response_success']:
            first_failure=submission_issue(responses[0])
            if first_failure is None:
                first_report=(folder/'final.json' if r['attempt_count']==1 else
                              folder/'attempt-1/visible.json' if r['condition']=='feedback' else folder/'first-posthoc.json')
                first_failure=failure_kind(json.loads(first_report.read_text()))
        row=dict(model=model_map[folder.parent.name],condition=r['condition'],case_id=cid,
            level=spec.get('proposed_tier','L1'),
            group='pipeline' if cid.startswith('ch') else 'operator' if spec.get('backend')=='operator' else 'compact',
            family=spec['family'],success=r['success'],first_response_success=r['first_response_success'],
            regressed=r['regressed'],attempts=r['attempt_count'],
            failure=None if r['success'] else failure_kind(final),
            visible_pass_hidden_fail=visible and hidden_bad,
            elapsed_seconds=r['elapsed_seconds'],evidence=str(folder.relative_to(run)))
        row.update(final_submission_issue=submission_issue(responses[-1]),first_failure_kind=first_failure,
                   empty_output_limit_proposals=sum(submission_issue(response)=='empty_at_output_limit' for response in responses))
        rows.append(row)
        if candidate.exists():
            source=candidate.read_text();old,new=spec['mutation'];faulty=spec['source'].replace(old,new,1)
            relative=Path('patches')/r['condition']/folder.parent.name/cid
            (out/relative).mkdir(parents=True,exist_ok=True)
            for label,before in [('faulty',faulty),('healthy',spec['source'])]:
                (out/relative/f'{label}.diff').write_text(''.join(difflib.unified_diff(
                    before.splitlines(True),source.splitlines(True),fromfile=f'{label}/kernel.hip',tofile='model/kernel.hip')))
            reviews.append(dict(model=row['model'],condition=row['condition'],case_id=cid,
                success=row['success'],level=row['level'],source_sha256=bench.digest(candidate),
                diff_folder=str(relative),**patch_metrics(faulty,spec['source'],source)))
    grouped=defaultdict(list)
    for row in rows:
        for dimension in ['all','level','group','family']:
            grouped[row['model'],row['condition'],dimension,row.get(dimension,'all')].append(row)
    paired=[]
    for model in model_map.values():
        by={c:{r['case_id']:r['success'] for r in rows if r['model']==model and r['condition']==c} for c in config['conditions']}
        for a,b in [('no_report','one_response'),('one_response','feedback'),('self_review','feedback')]:
            ids=sorted(by[a].keys()&by[b].keys())
            paired.append(dict(model=model,a=a,b=b,paired_tasks=len(ids),
                both_pass=sum(by[a][c] and by[b][c] for c in ids),
                a_only_pass=[c for c in ids if by[a][c] and not by[b][c]],
                b_only_pass=[c for c in ids if by[b][c] and not by[a][c]],
                both_fail=sum(not by[a][c] and not by[b][c] for c in ids)))
    # Include calls from unfinished episodes in spending/accounting, not accuracy.
    calls=[]
    for p in (run/'episodes').glob('*/*/*/api-calls/*/call-*.json'):
        try:calls.append(json.loads(p.read_text()))
        except json.JSONDecodeError:incomplete_files.append(str(p))
    completed=[c['response'] for c in calls if c['status']=='completed']
    usage=dict(api_calls=len(calls),completed_calls=len(completed),
        call_statuses=dict(Counter(c['status'] for c in calls)),
        observed_input_tokens=sum(r.get('usage',{}).get('prompt_tokens') or 0 for r in completed),
        observed_output_tokens=sum(r.get('usage',{}).get('completion_tokens') or 0 for r in completed),
        unknown_usage_calls=sum(c['status']!='completed' or any(c.get('response',{}).get('usage',{}).get(k) is None
                                for k in ('prompt_tokens','completion_tokens')) for c in calls),
        returned_model_ids=dict(Counter(str(r.get('model')) for r in completed)))
    models=[m['id'] for m in config['models']]
    fully_paired=[cid for cid in config['task_ids'] if all(any(r['case_id']==cid and r['model']==m and r['condition']==c
                    for r in rows) for m in models for c in config['conditions'])]
    metrics=dict(utc=datetime.now(timezone.utc).isoformat(),source_commit=manifest['source_commit'],
        manifest_sha256=bench.digest(run/'manifest.json'),scheduled=len(config['task_ids'])*len(models)*len(config['conditions']),
        sealed=(run/'sealed.json').exists(),overall=summarize(rows),usage=usage,fully_paired_task_ids=fully_paired,
        incomplete_files=incomplete_files,paired_conditions=paired,
        by_model_condition=[dict(model=m,condition=c,**summarize(grouped[m,c,'all','all'])) for m in models for c in config['conditions']],
        by_model_condition_level=[dict(model=m,condition=c,level=l,**summarize(grouped[m,c,'level',l]))
                                 for m in models for c in config['conditions'] for l in ['L1','L2','L3']],
        breakdown=[dict(model=m,condition=c,dimension=d,value=v,**summarize(rs)) for (m,c,d,v),rs in sorted(grouped.items())],
        matched_complete_tasks=[dict(model=m,condition=c,**summarize([r for r in rows if r['case_id'] in fully_paired and r['model']==m and r['condition']==c]))
                                for m in models for c in config['conditions']],
        passing_patch_features=dict(Counter(f for p in reviews if p['success'] for f in p['removed_features'])))
    bench.write_json(out/'metrics.json',metrics);bench.write_json(out/'patch-review.json',reviews)
    for name,data in [('episodes.csv',rows),('patch-review.csv',reviews)]:
        with (out/name).open('w',newline='') as f:
            if data:
                w=csv.DictWriter(f,fieldnames=list(data[0]),lineterminator='\n');w.writeheader();w.writerows(data)
    lines=['# WaveFix information-ablation results','',
        f"Completed **{len(rows)}/{metrics['scheduled']} episodes**; {metrics['overall']['passed']} numerical passes. Updated {metrics['utc']}.",
        f"Fully matched tasks across all 12 settings: {len(fully_paired)}/81. {'Final' if metrics['sealed'] else 'Interim'} results.",'',
        '| Model | Condition | Passed/completed | Recoveries | Regressions | Proposals |',
        '|---|---|---:|---:|---:|---:|']
    for g in metrics['by_model_condition']:
        lines.append(f"| {g['model']} | {g['condition']} | {g['passed']}/{g['completed']} | {g['recovered']} | {g['regressed']} | {g['proposals']} |")
    lines+=['','Submission failures and the starting failure of successful recoveries are recorded separately in `metrics.json`.',
            'An empty length-limited response is a missing submission under the output budget, not an executed numerical failure.',
            'Recovery from an invalid first submission does not establish correction of an executed kernel bug.','',
            '| Model | Completed proposals | Empty length-limited proposals | Final submission issues |',
            '|---|---:|---:|---:|']
    for model in models:
        g=summarize([r for r in rows if r['model']==model])
        lines.append(f"| {model} | {g['proposals']} | {g['empty_output_limit_proposals']} | {sum(g['final_submission_issues'].values())} |")
    lines+=['','Partial cells can cover different tasks; compare matched task IDs in `metrics.json` before drawing conclusions.',
        'The full experiment uses the same 81 tasks and three repeats per input on MI250. Levels describe repair scope.',
        'One independent episode per cell; aggregate differences do not establish stable probabilities or generalization to independent production bugs.',
        'The self-review control has the same maximum proposal budget as feedback. Feedback also uses visible-pass early stopping.',
        'Patch-removal and changed-line flags are lexical review aids. Passing finite tests does not prove race freedom, root-cause understanding, or speed. No performance threshold is imposed.','',
        f"Observed tokens including unfinished episodes: {usage['observed_input_tokens']:,} input, {usage['observed_output_tokens']:,} output. Unknown-usage calls: {usage['unknown_usage_calls']}. Dollar cost not inferred."]
    (out/'README.md').write_text('\n'.join(lines)+'\n')
    return metrics


if __name__=='__main__':
    install();p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--run',type=Path,default=Path('runs/ablation-mi250-20261118'))
    p.add_argument('--output',type=Path,default=Path('results/ablation-mi250-20261118/evaluation'))
    a=p.parse_args();print(json.dumps(report(a.run,a.output)['overall']))
