#!/usr/bin/env python3
"""Summarize model pilot runs, retaining the history of API-only retries."""
import argparse
import csv
import json
from pathlib import Path

import bench
import harness
from gateway_sweep import model_slug


def parser_defect(record):
    """Recognize runs that rejected a valid C++ block due to the old fence parser."""
    for case in record['cases']:
        result_path = Path(record['case_result_paths'][case['case_id']])
        result = json.loads(result_path.read_text())
        for attempt in result['attempts']:
            if attempt.get('status') != 'invalid_patch':
                continue
            response = json.loads((result_path.parent/f"attempt-{attempt['number']}"/'response.json').read_text())
            try:
                harness.extract_kernel(response['content'])
                return True
            except ValueError:
                pass
    return False


def summarize_runs(runs, output):
    selected, history, errors = {}, {}, []
    expected_cases = None
    for run in runs:
        config = json.loads((run/'config.json').read_text())['configuration']
        if expected_cases is None:
            expected_cases = config['cases']
        if config['cases'] != expected_cases:
            raise ValueError('Pilot runs must use the same task list.')
        summary = json.loads((run/'summary.json').read_text())
        errors.extend({'run': str(run), **e} for e in summary['errors'])
        for record in summary['results']:
            model = record['model']
            entry = {'run': str(run), **record,
                     'case_result_paths': {c['case_id']: str(run/model_slug(model)/c['case_id']/'result.json')
                                           for c in record['cases']}}
            history.setdefault(model, []).append(entry)
            if model in selected:
                previous = selected[model]['summary']['conditions']['baseline']
                # Never replace a scored model failure with another try.
                if previous['completed'] and not parser_defect(selected[model]):
                    if not (previous['api_errors'] or previous['evaluator_errors']):
                        raise ValueError(f'{model}: refusing to replace already scored tasks.')
                    # A failed API call can interrupt a model after earlier tasks
                    # have been scored. Preserve those scores, including failures.
                    old = selected[model]
                    entry['raw_retry_summary'] = entry['summary']
                    merged = {c['case_id']: c for c in old['cases']}
                    merged.update({c['case_id']: c for c in entry['cases']})
                    for cid, path in old['case_result_paths'].items():
                        entry['case_result_paths'].setdefault(cid, path)
                    for c in old['cases']:
                        if c['status'] == 'completed':
                            merged[c['case_id']] = c
                            entry['case_result_paths'][c['case_id']] = old['case_result_paths'][c['case_id']]
                    entry['cases'] = [merged[cid] for cid in expected_cases if cid in merged]
                    results = [json.loads(Path(entry['case_result_paths'][c['case_id']]).read_text())
                               for c in entry['cases']]
                    entry['summary'] = harness.summarize(results, len(expected_cases))
                    entry['supersedes_reason'] = 'API/evaluator retry; previously completed task scores retained.'
                else:
                    entry['supersedes_reason'] = ('Harness fence-parser defect; entire model pilot rerun.'
                                                  if previous['completed'] else 'Previous run had no completed model-task scores.')
            selected[model] = entry
    output.mkdir(parents=True, exist_ok=True)
    rows = []
    for model, record in sorted(selected.items()):
        s = record['summary']['conditions']['baseline']
        attempts = 0
        for case in record['cases']:
            path = Path(record['case_result_paths'][case['case_id']])
            attempts += json.loads(path.read_text())['attempt_count']
        rows.append({'model': model, 'completed_tasks': s['completed'],
                     'fixed_tasks': s['successful_repairs'], 'scheduled_tasks': len(expected_cases),
                     'api_errors': s['api_errors'], 'evaluator_errors': s['evaluator_errors'],
                     'attempts': attempts, 'input_tokens': s['prompt_tokens'],
                     'output_tokens': s['completion_tokens'],
                     'elapsed_seconds': round(s['elapsed_seconds'], 2), 'run': record['run']})
    report = {'tasks': expected_cases, 'models_tried': len(rows),
              'models_with_all_tasks_completed': sum(r['completed_tasks'] == len(expected_cases) for r in rows),
              'models_fixing_all_tasks': sum(r['fixed_tasks'] == len(expected_cases) for r in rows),
              'completed_model_tasks': sum(r['completed_tasks'] for r in rows),
              'fixed_model_tasks': sum(r['fixed_tasks'] for r in rows),
              'api_errors_in_selected_runs': sum(r['api_errors'] for r in rows),
              'evaluator_errors_in_selected_runs': sum(r['evaluator_errors'] for r in rows),
              'rows': rows, 'run_history': history, 'internal_errors': errors,
              'scope': 'Selected-task compatibility/repair pilot; no reference note; one run per model/task. Not the full benchmark experiment.'}
    bench.write_json(output/'summary.json', report)
    with (output/'models.csv').open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
        writer.writeheader(); writer.writerows(rows)
    lines = ['# Gateway repair pilot on MI250', '',
             f"Models tried: **{report['models_tried']}**. Tasks: `"+'`, `'.join(expected_cases)+'`.', '',
             f"**{report['models_with_all_tasks_completed']} models** completed all {len(expected_cases)} tasks; "
             f"**{report['models_fixing_all_tasks']}** repaired all {len(expected_cases)}.",
             f"Across completed model-task runs, **{report['fixed_model_tasks']}/{report['completed_model_tasks']}** "
             'final patches passed the supplied and additional tests.', '',
             'Each task allows three candidate patches and 4,096 requested output tokens per response. '
             'All runs use MI250, without the reference note. Model settings otherwise use provider defaults.', '',
             'API retries appear in the history. Runs affected by the documented C++ fence-parser '
             'defect are invalidated and rerun in full for that model. Other scored model failures '
             'are never replaced by a retry. When a retry follows a partially completed run, '
             'earlier completed task scores are retained. API errors and unattempted tasks do not count as failed kernel repairs. '
             'Token columns describe the selected task runs; missing usage is unknown. '
             'Transport probes and earlier rejected API requests are outside these columns. '
             'Elapsed time includes concurrent model calls and GPU checking; it is not kernel performance.', '',
             'This pilot checks compatibility and exercises the repair loop. It does not measure success '
             'on all 48 bugs, the effect of the AMD note, or reliability on production kernels.', '',
             '| Model | Fixed / completed | API errors | Attempts | Input tokens | Output tokens |',
             '|---|---:|---:|---:|---:|---:|']
    for r in rows:
        values = [r['model'], f"{r['fixed_tasks']} / {r['completed_tasks']}", r['api_errors'], r['attempts'],
                  r['input_tokens'] if r['input_tokens'] is not None else 'unknown',
                  r['output_tokens'] if r['output_tokens'] is not None else 'unknown']
        lines.append('| '+' | '.join(map(str, values))+' |')
    (output/'README.md').write_text('\n'.join(lines)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('rows','run_history')}, indent=2))


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--runs', nargs='+', type=Path, required=True)
    p.add_argument('--output', type=Path, required=True)
    args = p.parse_args()
    summarize_runs(args.runs, args.output)
