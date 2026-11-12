#!/usr/bin/env python3
"""JSON stdin/stdout bridge to the GPU evaluator; no model credentials needed."""
import json
from pathlib import Path
import sys
import uuid

import bench


def main():
    request = json.load(sys.stdin)
    if request.get('action') == 'device':
        arch = bench.gpu()
        print(json.dumps({'arch': arch, 'gpu': bench.torch.cuda.get_device_name(0)}))
        return
    cid, split = request['case_id'], request['split']
    if cid not in bench.CASES or split not in ('visible', 'all'):
        raise ValueError('Invalid case or test split')
    source = request['source']
    if not isinstance(source, str) or len(source.encode()) > 128_000:
        raise ValueError('Invalid candidate source')
    folder = Path('remote-runs')/uuid.uuid4().hex
    folder.mkdir(parents=True, exist_ok=False)
    candidate = folder/'kernel.hip'
    candidate.write_text(source)
    # A separate cache per request avoids compilation races between models.
    repeats = 5 if bench.CASES[cid].get('intermittent') else 1
    report = bench.run_isolated(folder, cid, candidate, folder/'report.json', split, repeats)
    report['remote_evidence'] = str(folder)
    print(json.dumps(report), flush=True)


if __name__ == '__main__':
    main()
