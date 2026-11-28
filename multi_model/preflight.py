"""Unscored connectivity checks for every catalog text-generation endpoint."""
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
import json
from pathlib import Path
import time

import bench
from ablation.experiment import JournalClient
from gateway_sweep import model_slug
from multi_model.client import client, route


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--catalog', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--workers', type=int, default=12)
    parser.add_argument('--models', help='Optional comma-separated subset for recorded follow-up checks')
    parser.add_argument('--max-output-tokens', type=int, default=16384)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    catalog = json.loads(args.catalog.read_text())
    models = [m for m in catalog['models']
              if m['capabilities'].get('chat') or m['capabilities'].get('responses')]
    if args.models:
        selected = set(args.models.split(','))
        models = [m for m in models if m['id'] in selected]
        assert {m['id'] for m in models} == selected
    results = []

    def check(model):
        folder = args.output / model_slug(model['id'])
        path = folder / 'result.json'
        if path.exists():
            return json.loads(path.read_text())
        start = time.monotonic()
        value = dict(model=model['id'], protocol=route(model)[1],
                     utc=datetime.now(timezone.utc).isoformat(), max_output_tokens=args.max_output_tokens)
        try:
            response = JournalClient(client(model), folder / 'api-calls', retries=1).complete(
                [{'role': 'user', 'content': 'Reply with exactly OK.'}], args.max_output_tokens)
            value.update(status='completed', response=response,
                         usable=bool(response['content'].strip())
                         and response['finish_reason'] not in ('length', 'max_tokens'))
        except Exception as exc:
            value.update(status='api_error', usable=False,
                         error=str(exc), type=type(exc).__name__)
        value['elapsed_seconds'] = time.monotonic() - start
        bench.write_json(path, value)
        print(json.dumps({k: v for k, v in value.items() if k != 'response'}), flush=True)
        return value

    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        futures = [pool.submit(check, model) for model in models]
        for future in as_completed(futures):
            results.append(future.result())
            summary = dict(catalog_sha256=bench.digest(args.catalog),
                purpose='Connectivity only, no benchmark tasks or repair scoring.',
                scheduled=len(models), checked=len(results),
                usable=sum(r['usable'] for r in results),
                results=sorted(results, key=lambda r: r['model']))
            temporary = args.output / 'summary.tmp.json'
            bench.write_json(temporary, summary)
            temporary.replace(args.output / 'summary.json')


if __name__ == '__main__':
    main()
