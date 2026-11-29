"""Analyze the completed seven-model panel from saved files; no API/GPU calls.

Run: python3 -m multi_model.analyze_course
Outputs are separate from every frozen run and earlier publication directory.
"""
import csv
import json
import re
from collections import Counter
from pathlib import Path
from statistics import median

import bench
import harness
from ablation import experiment
from ablation.report import FEATURES, patch_metrics, submission_issue, without_comments
from ablation.runner import CASES, install
from gateway_sweep import model_slug
from multi_model import panel
from report_challenge import failure_kind

ROOT = bench.HERE
OUT = ROOT / 'results/course-mi250-20261127/analysis'
BASE = ROOT / 'runs/ablation-mi250-20261118'
ADDED = ROOT / 'runs/course-mi250-20261127'
CONDITIONS = experiment.CONDITIONS


def read(path):
    return json.loads(path.read_text())


def classify_response(response):
    issue = submission_issue(response)
    if issue == 'empty_at_output_limit':
        return issue
    if not response.get('content', '').strip():
        return 'empty_other'
    return issue


def interface_detail(response):
    if classify_response(response) is None:
        return None
    content = response.get('content', '')
    blocks = re.findall(r'```(?:cpp|c\+\+|hip|c)?[ \t]*\n(.*?)```', content, re.S | re.I)
    return ('empty' if not content.strip() else 'multiple_cpp_blocks' if len(blocks) > 1
            else 'no_complete_cpp_block' if not blocks else 'ABI_or_header')


def summary(rows):
    passed = sum(r['success'] for r in rows)
    return dict(n=len(rows), passed=passed, percent=100*passed/len(rows) if rows else None,
        proposals=sum(r['proposals'] for r in rows),
        first_passed=sum(r['first_success'] for r in rows),
        recovered=sum(not r['first_success'] and r['success'] for r in rows),
        regressed=sum(r['first_success'] and not r['success'] for r in rows),
        recoveries_by_first_failure=dict(Counter(r['first_failure'] for r in rows
            if not r['first_success'] and r['success'])),
        failures=dict(Counter(r['failure'] for r in rows if not r['success'])),
        final_submission_issues=dict(Counter(r['final_submission_issue'] for r in rows
            if r['final_submission_issue'])),
        interface_details=dict(Counter(r['interface_detail'] for r in rows if r['interface_detail'])),
        final_finish_reasons=dict(Counter(str(r['final_finish_reason']) for r in rows)),
        visible_pass_hidden_fail=sum(r['visible_pass_hidden_fail'] for r in rows),
        prompt_tokens=sum(r['prompt_tokens'] for r in rows),
        completion_tokens=sum(r['completion_tokens'] for r in rows),
        unknown_usage_proposals=sum(r['unknown_usage_proposals'] for r in rows),
        empty_output_limit_proposals=sum(r['empty_output_limit_proposals'] for r in rows),
        api_errors=sum(r['api_errors'] for r in rows),
        unknown_usage_calls=sum(r['unknown_usage_calls'] for r in rows),
        median_output_tokens=median(r['completion_tokens'] for r in rows) if rows else None)


def paired(rows, model, a, b):
    index = {(r['condition'], r['case_id']): r['success'] for r in rows if r['model'] == model}
    return dict(model=model, a=a, b=b, n=len(CASES),
        both_pass=sum(index[a, cid] and index[b, cid] for cid in CASES),
        a_only=[cid for cid in CASES if index[a, cid] and not index[b, cid]],
        b_only=[cid for cid in CASES if index[b, cid] and not index[a, cid]],
        both_fail=sum(not index[a, cid] and not index[b, cid] for cid in CASES))


def write_csv(path, rows):
    with path.open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows({k: json.dumps(v, sort_keys=True) if isinstance(v, (dict, list)) else v
                         for k, v in row.items()} for row in rows)


def analyze():
    install()
    selection = panel.load()
    models = selection['models']
    configs = {run: read(run/'manifest.json')['configuration'] for run in (BASE, ADDED)}
    tasks = read(ADDED/'tasks.json')
    assert configs[BASE]['package_sha256'] == configs[ADDED]['package_sha256']
    assert configs[BASE]['definition_sha256'] == configs[ADDED]['definition_sha256']
    assert set(tasks) == set(CASES) and len(tasks) == 81
    for cid in CASES:
        assert bench.definition_digest(cid) == configs[BASE]['definition_sha256'][cid], cid
        assert harness.fingerprint(tasks[cid]) == configs[BASE]['package_sha256'][cid], cid
    rows, patches, provenance = [], [], {}
    # Each selected deployment has a single, predeclared source of episodes.
    for model in models:
        run = BASE if model in ('Claude-Sonnet-5-5', 'GPT-oss-20B') else ADDED
        for condition in CONDITIONS:
            folder = run/'episodes'/condition/model_slug(model)
            assert {p.parent.name for p in folder.glob('*/result.json')} == set(CASES)
            for cid, spec in CASES.items():
                episode = folder/cid
                record = read(episode/'result.json')
                final = read(episode/'final.json')
                assert record['status'] == 'completed'
                assert record['case_id'] == cid and record['condition'] == condition
                assert record['success'] == harness.passed(final, cid, 'all')
                count = record['attempt_count']
                assert count == (1 if condition in ('no_report', 'one_response') else
                                 3 if condition == 'self_review' else count)
                assert 1 <= count <= 3
                responses = [read(episode/f'attempt-{i}/response.json') for i in range(1, count+1)]
                history = experiment.messages(tasks[cid], condition)
                assert read(episode/'initial_messages.json') == history
                for i, response in enumerate(responses, 1):
                    assert read(episode/f'attempt-{i}/request.json') == dict(messages=history, max_tokens=16384)
                    history.append(dict(role='assistant', content=response['content']))
                    if i < count:
                        feedback = read(episode/f'attempt-{i}/feedback.json') if condition == 'feedback' else None
                        history.append(dict(role='user', content=experiment.SELF_REVIEW if condition == 'self_review'
                            else json.dumps(feedback)+'\nRevise the kernel. Return the full file.'))
                failure = None if record['success'] else failure_kind(final)
                first_failure = None
                if not record['first_response_success']:
                    first_failure = classify_response(responses[0])
                    if first_failure is None:
                        report_path = (episode/'final.json' if count == 1 else
                            episode/'first-posthoc.json' if condition == 'self_review' else
                            episode/'attempt-1/visible.json')
                        first_failure = failure_kind(read(report_path))
                visible = dict(final, tests=[t for t in final.get('tests', []) if t['test_id'].startswith('visible-')])
                calls = [read(p) for p in sorted((episode/'api-calls').glob('*/call-*.json'))]
                assert all(c['status'] in ('completed', 'api_error') for c in calls)
                completed_calls = [c for c in calls if c['status'] == 'completed']
                assert len(completed_calls) == count
                # Usage is proposal-level observed usage; errors keep unknown billing separately.
                usage = [r.get('usage', {}) for r in responses]
                row = dict(model=model, condition=condition, case_id=cid,
                    level=spec.get('proposed_tier', 'L1'), family=spec['family'],
                    group='pipeline' if cid.startswith('ch') else 'operator' if spec.get('backend') == 'operator' else 'compact',
                    success=record['success'], first_success=record['first_response_success'],
                    proposals=count, first_failure=first_failure, failure=failure,
                    final_submission_issue=classify_response(responses[-1]),
                    interface_detail=interface_detail(responses[-1]),
                    final_finish_reason=responses[-1].get('finish_reason'),
                    visible_pass_hidden_fail=harness.passed(visible, cid, 'visible') and not record['success'],
                    prompt_tokens=sum(u.get('prompt_tokens') or 0 for u in usage),
                    completion_tokens=sum(u.get('completion_tokens') or 0 for u in usage),
                    unknown_usage_proposals=sum(any(u.get(k) is None for k in ('prompt_tokens','completion_tokens')) for u in usage),
                    empty_output_limit_proposals=sum(classify_response(r) == 'empty_at_output_limit' for r in responses),
                    api_errors=sum(c['status'] == 'api_error' for c in calls),
                    unknown_usage_calls=sum(c['status'] != 'completed' or any(c['response'].get('usage', {}).get(k) is None
                        for k in ('prompt_tokens', 'completion_tokens')) for c in calls),
                    source_sha256=record['final_source_sha256'], evidence=str(episode.relative_to(ROOT)))
                assert record['regressed'] == (row['first_success'] and not row['success'])
                rows.append(row)
                candidate = episode/'final.hip'
                first_path = episode/'first-posthoc.json'
                first_passed = (harness.passed(read(first_path), cid, 'all') if first_path.exists()
                                else record['success'] if count == 1 else False)
                assert first_passed == record['first_response_success']
                if candidate.exists():
                    assert bench.digest(candidate) == record['final_source_sha256']
                    assert candidate.read_bytes() == (episode/f'attempt-{count}/kernel.hip').read_bytes()
                    source = candidate.read_text()
                    faulty = tasks[cid]['kernel.hip']
                    assert faulty == spec['source'].replace(*spec['mutation'], 1)
                    patches.append(dict(model=model, condition=condition, case_id=cid,
                        level=row['level'], group=row['group'], success=row['success'],
                        features_present=[name for name, pattern in FEATURES.items() if re.search(pattern, without_comments(faulty))],
                        **patch_metrics(faulty, spec['source'], source)))
                for p in [episode/'result.json', episode/'final.json',
                          *episode.glob('*.hip'), *episode.glob('first-posthoc.json'),
                          *episode.glob('attempt-*/response.json'), *episode.glob('attempt-*/kernel.hip'),
                          *episode.glob('api-calls/*/call-*.json')]:
                    provenance[str(p.relative_to(ROOT))] = bench.digest(p)
    assert len(rows) == 2268
    completion = read(ROOT/'results/course-mi250-20261127/completion.json')
    for model in completion['models']:
        for cell in model['by_condition']:
            subset = [r for r in rows if r['model'] == model['model'] and r['condition'] == cell['condition']]
            assert len(subset) == cell['completed'] == 81
            assert sum(r['success'] for r in subset) == cell['successful_repairs']
    metrics = dict(models=models, conditions=list(CONDITIONS), n=len(rows),
        by_model_condition=[dict(model=m, condition=c, **summary([r for r in rows if r['model'] == m and r['condition'] == c]))
                            for m in models for c in CONDITIONS],
        by_condition={c: summary([r for r in rows if r['condition'] == c]) for c in CONDITIONS},
        breakdown=[dict(model=m, condition=c, dimension=d, value=v,
            **summary([r for r in rows if r['model'] == m and r['condition'] == c and r[d] == v]))
            for m in models for c in CONDITIONS for d in ('level','group','family')
            for v in sorted({r[d] for r in rows})],
        paired=[paired(rows,m,a,b) for m in models for a,b in [('no_report','one_response'),
            ('one_response','self_review'),('one_response','feedback'),('self_review','feedback')]],
        features=[dict(feature=f, successful_eligible=sum(p['success'] and f in p['features_present'] for p in patches),
            successful_removed=sum(p['success'] and f in p['removed_features'] for p in patches)) for f in FEATURES],
        patch_summary=dict(submitted=len(patches), successful=sum(p['success'] for p in patches),
            successful_token_exact_restoration=sum(p['success'] and p['matches_healthy_tokens'] for p in patches),
            successful_removed_any_feature=sum(p['success'] and bool(p['removed_features']) for p in patches),
            api_flags=[p for p in patches if p['file_or_process_api'] or p['host_device_transfer']]),
        interpretation='One independent episode per task/model/condition. Policies differ in generation, feedback, '
            'and stopping. Related tasks are not independent production bugs. Usage is observed, not billed cost. '
            'No timed kernel-performance experiment is included. Model selection and Qwen withdrawal followed observation.')
    OUT.mkdir(parents=True, exist_ok=True)
    bench.write_json(OUT/'metrics.json', metrics)
    write_csv(OUT/'episodes.csv', rows)
    write_csv(OUT/'patches.csv', patches)
    write_csv(OUT/'breakdown.csv', metrics['breakdown'])
    bench.write_json(OUT/'provenance.json', dict(
        analyzer_sha256=bench.digest(Path(__file__)),
        manifests={str(r.relative_to(ROOT)): bench.digest(r/'manifest.json') for r in (BASE, ADDED)},
        panel_sha256=bench.digest(panel.SELECTION),
        completion_sha256=bench.digest(ROOT/'results/course-mi250-20261127/completion.json'),
        verified='2,268 cells; frozen definitions/packages; exact requests; recomputed final scores; completion totals',
        artifacts=provenance))
    lines=['# WaveFix final seven-model analysis', '',
        'Complete selected panel: 2,268 episodes; 81 per model and condition. No new model or GPU calls.', '',
        '| Model | No report | One response | Self-review | Feedback |', '|---|---:|---:|---:|---:|']
    for model in models:
        cells=[g for g in metrics['by_model_condition'] if g['model'] == model]
        lines.append('| '+model+' | '+' | '.join(f"{g['passed']}/81 ({g['percent']:.1f}%)" for g in cells)+' |')
    lines += ['', 'Numbers are selected-final-submission success, not pooled pass@1. All conditions retain the same operation contract.', '',
        '## Reproduction', '', '`python3 -m multi_model.analyze_course` reads the two preserved runs and regenerates this directory.',
        'The script checks task and package hashes, exact requests, final scores, complete cell coverage, and agreement with completion.json.',
        '`python3 -m multi_model.plot_course` generates the paper figures and tables from metrics.json (requires matplotlib).', '',
        '- `episodes.csv`: per-episode scores, failures, recovery, tokens, and evidence paths.',
        '- `metrics.json` and `breakdown.csv`: model/condition, scope, implementation group, and raw mechanism-family summaries.',
        '- `patches.csv`: lexical source comparisons for every submitted final source; feature removal is not proof of a slowdown.',
        '- `provenance.json`: source hashes for the saved evidence used here.', '',
        metrics['interpretation'], '',
        'Token totals include provider-reported completion/reasoning usage where provided. Unknown usage remains separately counted;',
        'neither unavailable prices nor interrupted requests are treated as zero cost. No new significance claims or hidden-driven patch selection are made.']
    (OUT/'README.md').write_text('\n'.join(lines)+'\n')
    return metrics


if __name__ == '__main__':
    result = analyze()
    print(json.dumps(dict(n=result['n'], by_condition=result['by_condition'], patch_summary=result['patch_summary']), indent=2))
