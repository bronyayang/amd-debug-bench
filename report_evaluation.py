#!/usr/bin/env python3
"""Summarize recorded full-suite episodes, including failures and transport costs."""
import argparse
from collections import Counter, defaultdict
import csv
import difflib
import json
from pathlib import Path
import re

import bench
import harness


def summarize_rows(rows):
    complete = [r for r in rows if r['status'] == 'completed']
    extra=Counter()
    for row in complete:
        extra.update(row.get('unsuccessful_attempt_statuses',{}))
    return {'recorded': len(rows), 'completed': len(complete),
            'successful': sum(r['success'] for r in complete),
            'first_attempt_successful': sum(r['first_attempt_success'] for r in complete),
            'visible_pass_hidden_fail': sum(r['visible_pass_hidden_fail'] for r in complete),
            'visible_pass_final_execution_failure': sum(r['visible_pass_final_execution_failure'] for r in complete),
            'errors': dict(Counter(r['status'] for r in rows if r['status'] != 'completed')),
            'mean_attempts': sum(r['attempts'] for r in complete)/len(complete) if complete else None,
            'unsuccessful_attempt_statuses': dict(extra),
            'prompt_tokens_observed': sum(r['prompt_tokens'] or 0 for r in rows),
            'completion_tokens_observed': sum(r['completion_tokens'] or 0 for r in rows),
            'api_error_calls': sum(r['api_error_calls'] for r in rows),
            'interrupted_unknown_calls': sum(r.get('interrupted_unknown_calls',0) for r in rows),
            'unknown_usage_calls': sum(r['unknown_usage_calls'] for r in rows)}


def report(run, output):
    manifest = json.loads((run/'manifest.json').read_text())
    output.mkdir(parents=True, exist_ok=True)
    rows, groups, patches, token_reviews = [], defaultdict(list), [], []
    returned_models = defaultdict(Counter)
    for path in sorted((run/'episodes').glob('*/*/*/result.json')):
        result = json.loads(path.read_text())
        cid, condition = result['case_id'], result['condition']
        model_slug = path.parent.parent.name
        from gateway_sweep import model_slug as slug
        model = next(m['id'] for m in manifest['models'] if slug(m['id']) == model_slug)
        tier = bench.CASES[cid].get('proposed_tier', 'L1')
        final_path = path.parent/'final.json'
        final = json.loads(final_path.read_text()) if final_path.exists() else {}
        hidden_failed = any(not t.get('passed') or not t.get('stable') for t in final.get('tests', [])
                            if t['test_id'].startswith('heldout-'))
        final_visible_ok = harness.passed(dict(final, tests=[t for t in final.get('tests', [])
                                                            if t['test_id'].startswith('visible-')]), cid, 'visible')
        calls = [json.loads(p.read_text()) for p in (path.parent/'api-calls').glob('call-*.json')]
        for call in calls:
            if call['status']=='completed':
                returned_models[model][str(call['response'].get('model'))] += 1
        api_errors = sum(c['status'] == 'api_error' for c in calls)
        unknown = sum(c['status'] != 'completed' or
                      any(c.get('response', {}).get('usage', {}).get(k) is None
                          for k in ('prompt_tokens', 'completion_tokens')) for c in calls)
        row = dict(model=model, condition=condition, case_id=cid, tier=tier,
            family=bench.CASES[cid]['family'], status=result['status'], success=result['success'],
            attempts=result['attempt_count'], first_attempt_success=result['success'] and result['attempt_count']==1,
            unsuccessful_attempt_statuses=dict(Counter(a['status'] for a in result['attempts'] if not a.get('visible_passed'))),
            visible_pass=any(a.get('visible_passed') for a in result['attempts']),
            visible_pass_hidden_fail=final_visible_ok and hidden_failed,
            visible_pass_final_execution_failure=any(a.get('visible_passed') for a in result['attempts']) and final.get('status')!='executed',
            final_status=result['final_status'],
            prompt_tokens=sum(c.get('response', {}).get('usage', {}).get('prompt_tokens') or 0 for c in calls),
            completion_tokens=sum(c.get('response', {}).get('usage', {}).get('completion_tokens') or 0 for c in calls),
            elapsed_seconds=result['elapsed_seconds'],
            model_seconds=sum(c.get('seconds') or 0 for c in calls),
            api_error_calls=api_errors, unknown_usage_calls=unknown,
            interrupted_unknown_calls=sum(c['status'] in ('inflight','interrupted_unknown') for c in calls),
            final_source_sha256=result.get('final_source_sha256'), evidence=str(path.parent.relative_to(run)))
        rows.append(row)
        groups[model, condition, tier].append(row)
        candidate = path.parent/'final.hip'
        if candidate.exists():
            source = candidate.read_text()
            healthy = bench.CASES[cid]['source']
            package = bench.HERE/('packages/mi250-native' if bench.CASES[cid].get('backend')=='operator' else 'packages/mi250')/cid/'kernel.hip'
            original = package.read_text()
            normalize = lambda x: re.sub(r'\s+', '', re.sub(r'//[^\n]*|/\*.*?\*/', '', x, flags=re.S))
            def tokens(text):
                text = re.sub(r'//[^\n]*|/\*.*?\*/', '', text, flags=re.S)
                return re.findall(r'[A-Za-z_]\w*|\d+(?:\.\d*)?(?:[eE][+-]?\d+)?[a-zA-Z]*|==|!=|<=|>=|<<|>>|&&|\|\||\+\+|--|->|::|\S', text)
            before, after = tokens(original), tokens(source)
            changes = [{'before': ' '.join(before[i:j]), 'after': ' '.join(after[k:l])}
                       for tag,i,j,k,l in difflib.SequenceMatcher(None,before,after,autojunk=False).get_opcodes()
                       if tag != 'equal']
            token_reviews.append(dict(model=model,condition=condition,case_id=cid,changes=changes))
            diff = ''.join(difflib.unified_diff(original.splitlines(True), source.splitlines(True), fromfile='faulty/kernel.hip', tofile='model/kernel.hip'))
            diff_path = output/'patches'/condition/model_slug/f'{cid}.diff'
            diff_path.parent.mkdir(parents=True, exist_ok=True)
            diff_path.write_text(diff)
            flags = [name for name, pattern in {
                'file_or_process_api': r'\b(fopen|ifstream|system|popen|fork|execve|getenv)\s*\(',
                'host_device_transfer': r'\bhipMemcpy\w*\s*\(',
                'source_drops_mfma': r'__builtin_amdgcn_mfma',
            }.items() if (name=='source_drops_mfma' and re.search(pattern,original) and not re.search(pattern,source)) or
                             (name!='source_drops_mfma' and re.search(pattern,source))]
            patches.append(dict(model=model, condition=condition, case_id=cid, success=result['success'],
                matches_healthy_ignoring_comments_whitespace=normalize(source)==normalize(healthy),
                unchanged_faulty=normalize(source)==normalize(original), review_flags=flags,
                removed_gpu_features=[name for name,pattern in {
                    'mfma': r'__builtin_amdgcn_mfma', 'raw_buffer_load': r'__builtin_amdgcn_raw_buffer_load',
                    'dpp': r'__builtin_amdgcn_(?:mov|update)_dpp', 'ds_bpermute': r'__builtin_amdgcn_ds_bpermute',
                    'readfirstlane': r'__builtin_amdgcn_readfirstlane',
                    'ballot': r'__ballot', 'hipcub': r'hipcub::',
                }.items() if re.search(pattern, original) and not re.search(pattern, source)],
                diff=str(diff_path.relative_to(output)), source_lines=len(source.splitlines())))
    for name, values in [('episodes.csv', rows), ('patch-review.csv', patches)]:
        with (output/name).open('w', newline='') as f:
            if values:
                writer=csv.DictWriter(f, fieldnames=list(values[0]));writer.writeheader();writer.writerows(values)
    paired = []
    for model in [m['id'] for m in manifest['models']]:
        by_condition = {c: {r['case_id']:r for r in rows if r['model']==model and r['condition']==c and r['status']=='completed'}
                        for c in ('baseline','reference')}
        paired_ids = by_condition['baseline'].keys() & by_condition['reference'].keys()
        paired.append(dict(model=model, paired_tasks=len(paired_ids),
            reference_only_success=sum(by_condition['reference'][cid]['success'] and not by_condition['baseline'][cid]['success'] for cid in paired_ids),
            baseline_only_success=sum(by_condition['baseline'][cid]['success'] and not by_condition['reference'][cid]['success'] for cid in paired_ids),
            reference_only_first_attempt_success=sum(by_condition['reference'][cid]['first_attempt_success'] and not by_condition['baseline'][cid]['first_attempt_success'] for cid in paired_ids),
            baseline_only_first_attempt_success=sum(by_condition['baseline'][cid]['first_attempt_success'] and not by_condition['reference'][cid]['first_attempt_success'] for cid in paired_ids)))
    stats = {'benchmark_commit': manifest['benchmark_commit'], 'scheduled': 432,
        'overall': summarize_rows(rows),
        'by_model_condition_tier': [dict(model=m, condition=c, tier=t, **summarize_rows(rs)) for (m,c,t),rs in sorted(groups.items())],
        'paired_conditions': paired, 'cost_usd': None,
        'provider_returned_model_ids': {m: dict(counts) for m,counts in returned_models.items()},
        'cost_note': 'Gateway prices are unverified; unknown usage on errored calls is not zero.',
        'preflight_usage': json.loads((run/'preflight-complete.json').read_text()) if (run/'preflight-complete.json').exists() else None}
    review_path=output/'manual-review-flags.json'
    stats['manual_review_findings']=json.loads(review_path.read_text()) if review_path.exists() else []
    bench.write_json(output/'metrics.json', stats)
    bench.write_json(output/'token-changes.json', token_reviews)
    lines = ['# Frozen MI250 evaluation', '', f"Benchmark commit: `{manifest['benchmark_commit']}`.", '',
             f"Recorded {len(rows)} of 432 scheduled episodes. Completed {stats['overall']['completed']}; successful {stats['overall']['successful']}.", '',
             '| Model | Condition | Level | Completed | First attempt | Final success | Visible pass / hidden fail |',
             '|---|---|---|---:|---:|---:|---:|']
    for g in stats['by_model_condition_tier']:
        lines.append(f"| {g['model']} | {g['condition']} | {g['tier']} | {g['completed']} | {g['first_attempt_successful']} | {g['successful']} | {g['visible_pass_hidden_fail']} |")
    if stats['manual_review_findings']:
        lines += ['', '**These are numerical test passes.** Manual review found concerns in some passing patches; see `manual-review-flags.json`. Those findings remain separate from the original frozen scores.']
    lines += ['', '## Interpretation', '',
        'One independent episode per model, task and condition, up to three patches, 16,384 output tokens per response. The first visible-passing patch ends repair; only then is it scored on hidden inputs. First-attempt success means that first patch passes final scoring. Temperature and reasoning effort use provider defaults.', '',
        'Levels describe repair scope, not empirical difficulty. These are authored fault injections; task variants share mechanisms and are not independent production bugs. Hidden tests are finite evidence, not a proof of correctness. There is no performance threshold, and alternative GPU algorithms are allowed.', '',
        'The reference condition runs after baseline. Paired changes from one sample are descriptive and may reflect sampling or Gateway changes as well as the note. The existing note mainly covers low-level AMD semantics; it does not specifically teach every operator mechanism.', '',
        'Token counts are observed API usage. Dollar costs are unknown because Gateway deployment pricing was not verified. Retried transport errors remain in the call records and may have unknown billed usage. API and evaluator errors are excluded from repair-success denominators.', '',
        'Patch diffs and automated review flags are in `patch-review.csv` and `patches/`. Automated flags are review aids, not additional scoring rules. The hand-reviewed interpretation is recorded separately in `ANALYSIS.md`.']
    (output/'README.md').write_text('\n'.join(lines)+'\n')
    return stats


if __name__ == '__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--run',type=Path,required=True)
    p.add_argument('--output',type=Path,required=True)
    a=p.parse_args()
    print(json.dumps(report(a.run,a.output)['overall']))
