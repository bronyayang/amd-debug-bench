#!/usr/bin/env python3
"""Extra healthy-input coverage outside the ten scored task configurations."""
import ctypes
import json
from pathlib import Path
import random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import bench
from native_runtime import configure_library, execute_test
from operator_cases import test

arch = bench.gpu()
folder = Path('native-stress')
folder.mkdir(exist_ok=False)
rng = random.Random(20261112)
results = []
for cid in ('amd055', 'amd057', 'amd059'):
    source = Path('corpus-native/private')/cid/'healthy/kernel.hip'
    library, compiler = bench.compile_candidate(source, Path('corpus-native/cache'), arch, cid)
    lib = ctypes.CDLL(str(library.resolve()))
    configure_library(lib)
    configs = []
    for i in range(24):
        if cid == 'amd055':
            dims = [1, 7, 15, 16, 17, 31, 32, 33, 63, 65, 97, 129]
            p = [rng.choice(dims[:8]), rng.choice(dims), rng.choice(dims), rng.choice(dims[:10])]
        elif cid == 'amd057':
            cols = [1, 7, 8, 9, 63, 64, 127, 255, 2048, 2049, 4099, 8193][i%12]
            p = [rng.randint(1, 4), cols, (cols+7)//8*8+8*(i%3), i%2]
        else:
            k1 = rng.choice([1, 2, 4, 8])
            tile0 = rng.choice([16, 32, 64, 128])//k1
            base = rng.choice([1, max(1,tile0//2), tile0, 2*tile0, 3*tile0])
            delta = 0 if base<tile0 else rng.choice([0, tile0, 2*tile0])
            p = [rng.randint(1,3), rng.choice([1,7,16,17,31]), rng.choice([1,15,16,19,33]), base,k1,tile0,delta]
        configs.append(test(p, 10000+i, False, pattern='zero' if cid=='amd057' and i==23 else 'mixed'))
    for i, config in enumerate(configs):
        report = execute_test(bench.torch, lib, cid, bench.CASES[cid], config, f'stress-{i+1:02d}', 3)
        bench.write_json(folder/f'{cid}-{i+1:02d}.json', report)
        results.append(dict(case_id=cid, test=config, source_sha256=bench.digest(source),
                            passed=report['passed'], stable=report['stable'], invocations=3))
        if not report['passed'] or not report['stable']:
            bench.write_json(folder/'summary.json', dict(status='fail', tests=results))
            raise RuntimeError((cid, config, report['trials'][0]['first_mismatches']))
    print(json.dumps(dict(case_id=cid, extra_configurations=24, invocations=72)), flush=True)
bench.write_json(folder/'summary.json', dict(status='pass', tests=results,
                 invocations=sum(r['invocations'] for r in results), llm_evaluation_performed=False))
