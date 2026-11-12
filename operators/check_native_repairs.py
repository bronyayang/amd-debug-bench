#!/usr/bin/env python3
"""Check worker integration, alternative repairs, and plausible incomplete patches.

These are author-written checker challenges, not model repair measurements.
"""
import json
from pathlib import Path
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import bench
import harness

folder = Path('native-checks')
folder.mkdir(exist_ok=False)
results = []


def worker(cid, source, name, split, expected):
    request = dict(case_id=cid, source=source, split=split)
    (folder/f'{name}.hip').write_text(source)
    proc = subprocess.run([sys.executable, 'remote_worker.py'], input=json.dumps(request),
                          capture_output=True, text=True, timeout=190)
    (folder/f'{name}.stderr').write_text(proc.stderr)
    (folder/f'{name}.stdout').write_text(proc.stdout)
    if proc.returncode:
        raise RuntimeError(proc.stderr[-2000:])
    report = json.loads(proc.stdout)
    bench.write_json(folder/f'{name}.json', report)
    actual = harness.passed(report, cid, split)
    if report['status'] != 'executed' or actual != expected:
        raise RuntimeError((name, report.get('status'), actual, expected))
    result = dict(name=name, case_id=cid, split=split, expected_pass=expected,
                  passed=actual, invocations=sum(len(t['trials']) for t in report['tests']))
    results.append(result)
    print(json.dumps(result), flush=True)


for cid in ('amd055', 'amd057', 'amd059'):
    for variant in ('healthy', 'faulty'):
        source = (Path('corpus-native/private')/cid/variant/'kernel.hip').read_text()
        worker(cid, source, f'{cid}-{variant}-visible', 'visible', variant=='healthy')

source = bench.CASES['amd055']['source']
incomplete = source.replace('mask{keys.rows}', 'mask{keys.rows < 96 ? keys.rows : 96}')
worker('amd055', incomplete, 'attention-capped-visible', 'visible', True)
worker('amd055', incomplete, 'attention-capped-final', 'all', False)
alternative = source.replace('return col < columns;', 'return true;')
worker('amd055', alternative, 'attention-alternative-mask', 'all', True)

source = bench.CASES['amd057']['source']
incomplete = source.replace('if(first+j<columns) result.element[j]=row[first+j];',
                            'if(false) result.element[j]=row[first+j];')
worker('amd057', incomplete, 'quantization-discard-tail', 'all', False)

source = bench.CASES['amd059']['source']
incomplete = source.replace('out[index]=accumulator[j]+residual[index];',
    'out[index]=__builtin_bit_cast(float,__builtin_bit_cast(uint32_t,accumulator[j]+residual[index]) & 0xffff0000u);')
worker('amd059', incomplete, 'gemm-round-output-to-bf16', 'all', False)

# Exercise the unchanged evaluator through the same dispatcher.
worker('amd001', bench.CASES['amd001']['source'], 'legacy-integer', 'visible', True)
worker('amd056', bench.CASES['amd056']['source'], 'legacy-operator', 'visible', True)

bench.write_json(folder/'summary.json', dict(status='pass', checks=results,
                 invocations=sum(r['invocations'] for r in results), llm_evaluation_performed=False))
