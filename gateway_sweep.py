#!/usr/bin/env python3
"""Try each text-generation model in a saved Gateway catalog on the same tasks."""
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re

import bench
import harness
from model_client import ChatClient
from remote_evaluator import RemoteEvaluator


def model_route(model, gateway):
    caps = model['capabilities']
    if model.get('owned_by') == 'AzureOpenAI-Anthropic' and caps.get('chat'):
        return gateway.rstrip('/')+'/Anthropic/v1', 'anthropic'
    if model.get('owned_by') == 'VertexGenAI' and caps.get('chat'):
        return gateway.rstrip('/')+'/api/v1', 'chat_stream'
    if caps.get('responses') and not caps.get('chat'):
        return gateway.rstrip('/')+'/openai', 'responses'
    if caps.get('chat'):
        return gateway.rstrip('/')+'/api/v1', 'chat'
    return None


def model_slug(model_id):
    stem = re.sub(r'[^a-zA-Z0-9_-]', '-', model_id).strip('-')
    return stem + '-' + hashlib.sha256(model_id.encode()).hexdigest()[:8]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root', type=Path, required=True)
    p.add_argument('--packages', type=Path, required=True)
    p.add_argument('--catalog', type=Path, required=True)
    p.add_argument('--output', type=Path, required=True)
    p.add_argument('--gateway', required=True)
    p.add_argument('--api-key-env', default='AMD_LLM_GATEWAY_KEY')
    p.add_argument('--evaluator-command', type=Path, help='JSON array: fixed GPU worker command.')
    p.add_argument('--cases', default='amd001,amd002,amd006')
    p.add_argument('--workers', type=int, default=4)
    p.add_argument('--max-output-tokens', type=int, default=4096)
    p.add_argument('--api-timeout', type=float, default=120)
    p.add_argument('--resume', action='store_true')
    args = p.parse_args()
    if not 1 <= args.workers <= 8 or args.max_output_tokens < 1 or args.api_timeout <= 0:
        p.error('Use 1--8 workers and positive token/time limits.')
    selected = bench.select_cases(args.cases)
    bench.verify_definitions(args.root, selected)
    tasks = {cid: harness.load_task(args.packages, cid) for cid in selected}
    command = json.loads(args.evaluator_command.read_text()) if args.evaluator_command else None
    device = RemoteEvaluator(command).device() if command else {'arch': bench.gpu()}
    for cid, (files, metadata) in tasks.items():
        if metadata['arch'] != device['arch']:
            raise ValueError(f'{cid}: package GPU differs from evaluator GPU')
        for name in ('contract.json', 'kernel.hip'):
            if files[name] != (args.root/'tasks'/cid/name).read_text():
                raise ValueError(f'{cid}: stale or modified package {name}')
    catalog = json.loads(args.catalog.read_text())
    models = catalog.get('models', catalog.get('data', []))
    if not models or len({m['id'] for m in models}) != len(models):
        raise ValueError('Catalog must contain distinct model IDs.')
    usable = [m for m in models if model_route(m, args.gateway)]
    skipped = [{'model': m['id'], 'reason': 'No chat or Responses text-generation capability.'}
               for m in models if not model_route(m, args.gateway)]
    config = {'cases': selected, 'catalog_sha256': bench.digest(args.catalog),
              'gateway': args.gateway, 'max_attempts': 3, 'max_output_tokens': args.max_output_tokens,
              'api_timeout': args.api_timeout, 'workers': args.workers, 'device': device,
              'package_sha256': {cid: harness.fingerprint(files) for cid, (files, _) in tasks.items()},
              'definitions': {cid: bench.definition_digest(cid) for cid in selected},
              'sources': {name: bench.digest(bench.HERE/name) for name in bench.SOURCE_FILES +
                          ['harness.py', 'model_client.py', 'gateway_sweep.py', 'remote_evaluator.py', 'remote_worker.py']},
              'condition': 'baseline', 'repetitions': 1,
              'purpose': 'Model compatibility and repair pilot; not the full benchmark evaluation.'}
    if args.resume:
        previous = json.loads((args.output/'config.json').read_text())
        if previous['configuration'] != config:
            raise ValueError('Cannot resume with changed configuration, sources, or task packages.')
    else:
        args.output.mkdir(parents=True, exist_ok=False)
        bench.write_json(args.output/'config.json', {'utc': datetime.now(timezone.utc).isoformat(), 'configuration': config})
    bench.write_json(args.output/'skipped.json', skipped)

    def run_model(model):
        folder = args.output/model_slug(model['id'])
        existing = folder/'summary.json'
        if args.resume and existing.exists():
            return json.loads(existing.read_text())
        folder.mkdir(exist_ok=args.resume)
        base_url, protocol = model_route(model, args.gateway)
        client = ChatClient(base_url, model['id'], args.api_key_env, args.api_timeout,
                            token_parameter='max_tokens' if protocol == 'chat_stream' else 'max_completion_tokens',
                            protocol=protocol, auth_header='Ocp-Apim-Subscription-Key', auth_prefix='')
        evaluator = RemoteEvaluator(command) if command else harness.Evaluator(folder/'evaluator-cache')
        results = []
        for cid in selected:
            episode_dir = folder/cid
            if args.resume and (episode_dir/'result.json').exists():
                result = json.loads((episode_dir/'result.json').read_text())
            elif episode_dir.exists():
                raise RuntimeError(f'Interrupted episode {episode_dir}; preserve it and start a new sweep to avoid silently repeating model charges.')
            else:
                result = harness.run_episode(cid, tasks[cid][0], None, client, evaluator,
                                             episode_dir, max_tokens=args.max_output_tokens)
            results.append(result)
            print(json.dumps({'model': model['id'], 'case_id': cid, 'status': result['status'],
                              'success': result['success'], 'attempts': result['attempt_count']}), flush=True)
            if result['status'] in ('api_error', 'evaluator_error'):
                break
        result = {'model': model['id'], 'protocol': protocol,
                  'summary': harness.summarize(results, len(selected)),
                  'cases': [{'case_id': r['case_id'], 'status': r['status'],
                             'success': r['success'], 'attempts': r['attempt_count']} for r in results]}
        bench.write_json(existing, result)
        return result

    results, errors = [], []
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        futures = {pool.submit(run_model, model): model['id'] for model in usable}
        for future in as_completed(futures):
            try:
                results.append(future.result())
            except Exception as exc:
                errors.append({'model': futures[future], 'error': str(exc), 'type': type(exc).__name__})
            bench.write_json(args.output/'summary.json', {'models_scheduled': len(usable),
                             'models_recorded': len(results), 'skipped': skipped, 'errors': errors,
                             'results': sorted(results, key=lambda x: x['model'])})
    return 1 if errors else 0


if __name__ == '__main__':
    raise SystemExit(main())
