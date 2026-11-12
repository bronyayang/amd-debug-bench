#!/usr/bin/env python3
"""Run bounded LLM kernel repairs and score the final patch on separate inputs."""
import argparse
from collections import defaultdict
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import shutil
import time

import bench
from model_client import ChatClient, ModelError

PACKAGE_FILES = ('TASK.md', 'contract.json', 'device.json', 'kernel.hip', 'failure.json')
SYSTEM_PROMPT = '''You are repairing one AMD HIP task. Follow the supplied operation contract.
Return the complete corrected kernel.hip in one fenced C++ code block. You may
briefly explain the bug before the block. Preserve the exported signatures and GPU
implementation. Do not hard-code answers, change tests, read external files, or
use a host-side reference implementation. You receive compiler and test feedback
after each proposed patch. The final patch is also checked on additional inputs
that you will not see. You have at most three proposed patches. No browsing or
other tools are available.'''


def fingerprint(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()


def load_task(packages, cid):
    folder = packages / cid
    files = {name: (folder/name).read_text() for name in PACKAGE_FILES}
    contract, device = json.loads(files['contract.json']), json.loads(files['device.json'])
    if contract.get('case_id') != cid:
        raise ValueError(f'{cid}: package contract has the wrong case ID')
    failure = json.loads(files['failure.json'])
    if failure.get('case_id') != cid or not failure.get('tests'):
        raise ValueError(f'{cid}: missing visible failure evidence')
    if any(not t['test_id'].startswith('visible-') for t in failure['tests']):
        raise ValueError(f'{cid}: package contains non-visible evidence')
    return files, device


def task_messages(files, note, max_attempts):
    prompt = SYSTEM_PROMPT.replace('at most three proposed patches',
                                   f'at most {max_attempts} proposed patches')
    if note is not None:
        prompt += '\n\nAMD reference note:\n' + note
    supplied = '\n\n'.join(f'--- {name} ---\n{files[name]}' for name in PACKAGE_FILES)
    return [{'role': 'system', 'content': prompt}, {'role': 'user', 'content': supplied}]


def extract_kernel(content):
    blocks = re.findall(r'```(?:cpp|c\+\+|hip|c)?[ \t]*\n(.*?)```', content, re.S | re.I)
    if len(blocks) != 1:
        raise ValueError('Return exactly one fenced C++ block containing the full kernel.')
    source = blocks[0].strip() + '\n'
    legacy = re.search(r'\bcandidate_kernel\s*\(', source)
    operator = (re.search(r'\bbench_launch\s*\(', source)
                and re.search(r'\bbench_workspace_bytes\s*\(', source))
    if len(source.encode()) > 128_000 or not (legacy or operator):
        raise ValueError('The patch must contain the task kernel or operator ABI and be under 128 KB.')
    # Keep includes within the HIP/standard headers used for these compact tasks.
    allowed = {'hip/hip_runtime.h', 'hip/hip_runtime_api.h', 'stdint.h', 'cstdint',
               'limits.h', 'climits', 'stddef.h', 'cstddef', 'math.h', 'cmath', 'limits',
               'hipcub/hipcub.hpp'}
    for line in source.splitlines():
        if re.match(r'\s*#\s*include', line):
            match = re.fullmatch(r'\s*#\s*include\s*<([^>]+)>\s*(?://.*)?', line)
            if not match or match[1] not in allowed:
                raise ValueError('Use only HIP runtime and standard numeric headers.')
    return source


def passed(report, cid, split):
    if report.get('status') != 'executed' or report.get('case_id') != cid:
        return False
    subsets = ('visible', 'heldout') if split == 'all' else (split,)
    expected = [f'{s}-{i+1:02d}' for s in subsets for i in range(len(bench.CASES[cid][s]))]
    tests = report.get('tests', [])
    if [t.get('test_id') for t in tests] != expected:
        return False
    return all(t.get('passed') is True and t.get('stable') is True and t.get('trials')
               and all(r.get('passed') is True and all(r.get('checks', {}).get(k) is True
                       for k in (('exact_output', 'output_guards', 'inputs_unchanged', 'workspace_guards')
                                 if bench.CASES[cid].get('backend') == 'operator'
                                 else ('exact_output', 'output_guards', 'inputs_unchanged')))
                       for r in t['trials']) for t in tests)


def visible_feedback(report):
    if report.get('status') != 'executed':
        return {'status': report.get('status'), 'exit_code': report.get('exit_code'),
                'compiler_or_runtime_error': report.get('stderr_tail', '')[-6000:]}
    tests = report.get('tests', [])
    if any(not t['test_id'].startswith('visible-') for t in tests):
        raise ValueError('Refusing to send hidden test results to the model.')
    return {'status': 'executed', 'tests': [
        {'test_id': t['test_id'], 'passed': t['passed'], 'shape': t['shape'],
         'checks': t['trials'][0]['checks'],
         'mismatch_count': t['trials'][0]['mismatch_count'],
         'first_mismatches': t['trials'][0]['first_mismatches']}
        for t in tests]}


class Evaluator:
    def __init__(self, root):
        self.root = root

    def __call__(self, cid, candidate, output, split):
        repeats = 5 if bench.CASES[cid].get('intermittent') else 1
        return bench.run_isolated(self.root, cid, candidate, output, split, repeats)


def run_episode(cid, files, note, client, evaluate, output, max_attempts=3,
                max_tokens=4096, condition='baseline', repetition=1):
    output.mkdir(parents=True, exist_ok=False)
    messages = task_messages(files, note, max_attempts)
    bench.write_json(output/'initial_messages.json', messages)
    started = time.monotonic()
    attempts, final_candidate = [], None
    result = {'case_id': cid, 'condition': condition, 'repetition': repetition,
              'status': 'completed', 'success': False, 'attempts': attempts}
    for index in range(1, max_attempts+1):
        attempt_dir = output/f'attempt-{index}'
        attempt_dir.mkdir()
        bench.write_json(attempt_dir/'request.json', {'messages': messages, 'max_tokens': max_tokens})
        attempt = {'number': index}
        attempts.append(attempt)
        call_started = time.monotonic()
        try:
            response = client.complete(messages, max_tokens)
        except ModelError as exc:
            attempt.update(status='api_error', error=str(exc))
            result['status'] = 'api_error'
            break
        finally:
            attempt['model_seconds'] = time.monotonic()-call_started
        bench.write_json(attempt_dir/'response.json', response)
        attempt['usage'] = response['usage']
        attempt['finish_reason'] = response.get('finish_reason')
        messages.append({'role': 'assistant', 'content': response['content']})
        final_candidate = None
        try:
            source = extract_kernel(response['content'])
            final_candidate = attempt_dir/'kernel.hip'
            final_candidate.write_text(source)
            attempt['source_sha256'] = bench.digest(final_candidate)
            check_started = time.monotonic()
            report = evaluate(cid, final_candidate, attempt_dir/'visible.json', 'visible')
            attempt['test_seconds'] = time.monotonic()-check_started
            if report['status'] == 'remote_error':
                result['status'] = 'evaluator_error'
                attempt['status'] = 'evaluator_error'
                bench.write_json(attempt_dir/'attempt.json', attempt)
                break
            attempt['visible_passed'] = passed(report, cid, 'visible')
            attempt['status'] = report['status']
            feedback = visible_feedback(report)
        except ValueError as exc:
            attempt['status'] = 'invalid_patch'
            feedback = {'status': 'invalid_patch', 'error': str(exc)}
        bench.write_json(attempt_dir/'feedback.json', feedback)
        bench.write_json(attempt_dir/'attempt.json', attempt)
        if attempt.get('visible_passed'):
            break
        messages.append({'role': 'user', 'content': json.dumps(feedback) +
                         '\nRevise the kernel using this feedback. Return the full file.'})
    # Once scoring begins there are no further calls to the model.
    if final_candidate is not None and result['status'] == 'completed':
        shutil.copy2(final_candidate, output/'final.hip')
        final = evaluate(cid, output/'final.hip', output/'final.json', 'all')
        if final['status'] == 'remote_error':
            result['status'] = 'evaluator_error'
        result['success'] = bool(passed(final, cid, 'all'))
        result['final_status'] = final['status']
        result['final_source_sha256'] = bench.digest(output/'final.hip')
    else:
        result['final_status'] = result['status'] if result['status'] != 'completed' else 'no_valid_patch'
    result['attempt_count'] = len(attempts)
    result['elapsed_seconds'] = time.monotonic()-started
    for key in ('prompt_tokens', 'completion_tokens'):
        values = [a.get('usage', {}).get(key) for a in attempts]
        result[key] = sum(values) if all(v is not None for v in values) else None
    bench.write_json(output/'result.json', result)
    return result


def summarize(results, scheduled):
    conditions = defaultdict(list)
    for result in results:
        conditions[result['condition']].append(result)
    summary = {'scheduled_runs': scheduled, 'recorded_runs': len(results),
               'complete': len(results) == scheduled and all(r['status'] == 'completed' for r in results),
               'conditions': {}}
    for name, items in conditions.items():
        completed = [r for r in items if r['status'] == 'completed']
        groups = defaultdict(list)
        for r in completed:
            groups[bench.CASES[r['case_id']]['family']].append(r)
        stats = {'runs': len(items), 'completed': len(completed),
                 'api_errors': sum(r['status'] == 'api_error' for r in items),
                 'evaluator_errors': sum(r['status'] == 'evaluator_error' for r in items),
                 'successful_repairs': sum(r['success'] for r in completed),
                 'success_rate': sum(r['success'] for r in completed)/len(completed) if completed else None,
                 'mean_attempts': sum(r['attempt_count'] for r in completed)/len(completed) if completed else None,
                 'elapsed_seconds': sum(r['elapsed_seconds'] for r in items),
                 'groups': {g: {'runs': len(rs), 'successes': sum(r['success'] for r in rs)} for g, rs in groups.items()}}
        for key in ('prompt_tokens', 'completion_tokens'):
            values = [r[key] for r in items]
            stats[key] = sum(values) if all(v is not None for v in values) else None
        summary['conditions'][name] = stats
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, required=True)
    parser.add_argument('--packages', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--cases', help='Comma-separated case IDs. Select IDs present in --root.')
    parser.add_argument('--conditions', default='baseline,reference')
    parser.add_argument('--reference', type=Path, default=bench.HERE/'amd_reference.md')
    parser.add_argument('--repetitions', type=int, default=2)
    parser.add_argument('--max-attempts', type=int, choices=(1, 2, 3), default=3)
    parser.add_argument('--max-output-tokens', type=int, default=4096)
    parser.add_argument('--base-url', required=True)
    parser.add_argument('--model', required=True)
    parser.add_argument('--api-key-env', default='BENCH_API_KEY')
    parser.add_argument('--auth-header', default='Authorization')
    parser.add_argument('--auth-prefix', default='Bearer ')
    parser.add_argument('--api-version')
    parser.add_argument('--protocol', choices=('chat', 'chat_stream', 'responses', 'anthropic'), default='chat')
    parser.add_argument('--api-timeout', type=float, default=120)
    parser.add_argument('--temperature', type=float)
    parser.add_argument('--reasoning-effort')
    parser.add_argument('--token-parameter', choices=('max_completion_tokens', 'max_tokens'), default='max_completion_tokens')
    args = parser.parse_args()
    if args.repetitions < 1 or args.max_output_tokens < 1 or args.api_timeout <= 0:
        parser.error('Repetitions, token limits, and timeout must be positive.')
    conditions = args.conditions.split(',')
    if len(set(conditions)) != len(conditions) or not set(conditions) <= {'baseline', 'reference'}:
        parser.error('Conditions must be baseline, reference, or baseline,reference.')
    selected = bench.select_root_cases(args.root, args.cases)
    bench.verify_definitions(args.root, selected)
    arch = bench.gpu()
    tasks = {cid: load_task(args.packages, cid) for cid in selected}
    for cid, (files, device) in tasks.items():
        if device['arch'] != arch:
            raise ValueError(f'{cid}: package GPU {device["arch"]} differs from runtime {arch}; validate and export on this GPU first.')
        for name in ('contract.json', 'kernel.hip'):
            if files[name] != (args.root/'tasks'/cid/name).read_text():
                raise ValueError(f'{cid}: package {name} differs from the benchmark.')
    note = args.reference.read_text() if 'reference' in conditions else None
    client = ChatClient(args.base_url, args.model, args.api_key_env, args.api_timeout,
                        args.temperature, args.reasoning_effort, args.token_parameter,
                        args.protocol, args.auth_header, args.auth_prefix, args.api_version)
    args.output.mkdir(parents=True, exist_ok=False)
    # Alternate condition order across tasks/repetitions while keeping runs independent.
    schedule = [(cid, condition, rep) for rep in range(1, args.repetitions+1)
                for index, cid in enumerate(selected)
                for condition in (conditions if (index+rep) % 2 else conditions[::-1])]
    config = {key: str(value) if isinstance(value, Path) else value for key, value in vars(args).items()}
    config.update(utc=datetime.now(timezone.utc).isoformat(), arch=arch,
                  package_sha256={cid: fingerprint(files) for cid, (files, _) in tasks.items()},
                  definitions={cid: bench.definition_digest(cid) for cid in selected},
                  sources={name: bench.digest(bench.HERE/name) for name in
                           bench.SOURCE_FILES + ['harness.py', 'model_client.py']},
                  reference_sha256=hashlib.sha256(note.encode()).hexdigest() if note else None,
                  schedule=schedule)
    bench.write_json(args.output/'config.json', config)
    if note:
        (args.output/'reference.md').write_text(note)
    results = []
    evaluator = Evaluator(args.root)
    for cid, condition, repetition in schedule:
        result = run_episode(cid, tasks[cid][0], note if condition == 'reference' else None,
                             client, evaluator, args.output/f'{cid}-{condition}-{repetition}',
                             args.max_attempts, args.max_output_tokens, condition, repetition)
        results.append(result)
        bench.write_json(args.output/'summary.json', summarize(results, len(schedule)))
        print(json.dumps({k: result[k] for k in ('case_id', 'condition', 'repetition', 'status', 'success', 'attempt_count')}), flush=True)
        if result['status'] in ('api_error', 'evaluator_error'):
            # Preserve partial work and avoid repeating a broken/billable request 192 times.
            return 2
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
