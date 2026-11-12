#!/usr/bin/env python3
"""Case construction and independent execution for the AMD debugging study."""
import argparse
import ctypes
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import shutil
import struct
import subprocess
import sys
import time
from collections import Counter

from cases import CASES
from case_data import make_inputs

HERE = Path(__file__).resolve().parent
SUPPORTED_ARCHES = {'gfx90a', 'gfx950'}


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, allow_nan=False) + '\n')


SOURCE_FILES = ['bench.py', 'cases.py', 'expanded_cases.py', 'case_data.py', 'bridge.hip.cpp']
SOURCE_FILES += ['operator_cases.py', 'operator_data.py', 'operator_runtime.py']
SOURCE_FILES += ['queue_cases.py', 'queue_data.py']
SOURCE_FILES += ['native_cases.py', 'native_data.py', 'native_runtime.py']


def definition_digest(cid):
    payload = json.dumps(CASES[cid], sort_keys=True) + digest(HERE/'case_data.py')
    if CASES[cid].get('backend') == 'operator':
        payload += digest(HERE/'operator_data.py') + digest(HERE/'operator_runtime.py')
        for name in CASES[cid].get('reference_files', []):
            payload += digest(HERE/name)
    return hashlib.sha256(payload.encode()).hexdigest()


def inventory(selected=None):
    specs = [CASES[cid] for cid in (selected if selected is not None else CASES)]
    return {'candidate_cases': len(specs),
            'mechanism_groups': dict(sorted(Counter(s['family'] for s in specs).items())),
            'mutation_mechanisms': len({s['mechanism'] for s in specs}),
            'kernel_contexts': len({s['context'] for s in specs}),
            'note': 'Candidates are not GPU-admitted cases. Related mechanisms and repeated contexts are explicitly retained.'}


def build(root, refresh=False, selected=None):
    root.mkdir(parents=True, exist_ok=refresh)
    manifest = []
    for cid, spec in CASES.items():
        if selected is not None and cid not in selected:
            continue
        old, new = spec['mutation']
        assert spec['source'].count(old) == 1
        offset = spec['source'].index(old)
        faulty = spec['source'][:offset] + new + spec['source'][offset+len(old):]
        restored = faulty[:offset] + old + faulty[offset+len(new):]
        assert restored == spec['source']
        for variant, src in [('healthy', spec['source']), ('faulty', faulty), ('restored', restored)]:
            folder = root / 'private' / cid / variant
            folder.mkdir(parents=True, exist_ok=refresh)
            (folder / 'kernel.hip').write_text(src)
        public = root / 'tasks' / cid
        public.mkdir(parents=True, exist_ok=refresh)
        (public / 'kernel.hip').write_text(faulty)
        write_json(public / 'contract.json', spec.get('contract') or {
            'case_id': cid, 'operation': spec['operation'], 'aux_contract': spec['aux_contract'],
            'shape': f'[rows, {spec["row_width"]}]', 'dtype': 'int32', 'layout': 'contiguous',
            'signature': 'candidate_kernel(const int32_t* x, const int32_t* aux, int32_t* out, int n)',
            'launch': f'One {spec["row_width"]}-thread block per row, partitioned into full 64-lane waves.',
            'requirements': ['Write all output elements.', 'Do not modify inputs or access outside logical tensors.',
                             'Preserve the signature and GPU implementation. Modify only kernel.hip.'],
            'comparison': 'Exact integer equality against an independent reference.',
        })
        (public / 'TASK.md').write_text(
            'Repair kernel.hip to satisfy contract.json. Use the supplied failure report and visible-test tool.\n'
            'The final checker uses additional inputs. Return the full corrected kernel.hip.\n')
        write_json(root / 'private' / cid / 'ground_truth.json', {
            'family': spec['family'], 'mechanism': spec['mechanism'], 'context': spec['context'], 'explanation': spec['explanation'],
            'mutation': {'before': old, 'after': new, 'source_offset': offset},
            'visible': spec['visible'], 'heldout': spec['heldout'],
        })
        manifest.append({'case_id':cid, 'family':spec['family'], 'mechanism':spec['mechanism'],
                         'context':spec['context'], 'row_width':spec['row_width'],
                         'definition_sha256':definition_digest(cid),
                         'healthy_sha256':digest(root/'private'/cid/'healthy'/'kernel.hip'),
                         'faulty_sha256':digest(public/'kernel.hip'),
                         'contract_sha256':digest(public/'contract.json'),
                         'status':'candidate_pending_gpu_validation'})
    write_json(root/'manifest.json', {'inventory':inventory(selected), 'cases':manifest})
    print(json.dumps({'built': str(root), **inventory(selected)}), flush=True)


def gpu():
    global torch
    import torch
    if not torch.cuda.is_available() or not torch.version.hip:
        raise RuntimeError('A ROCm PyTorch environment and AMD GPU are required.')
    props = torch.cuda.get_device_properties(0)
    arch = props.gcnArchName.split(':')[0]
    if arch not in SUPPORTED_ARCHES:
        raise RuntimeError(f'Expected MI250 (gfx90a) or MI355X (gfx950); found {arch}.')
    return arch


def compile_candidate(candidate, cache, arch, cid):
    hipcc = shutil.which('hipcc') or '/opt/rocm/bin/hipcc'
    compiler = subprocess.check_output([hipcc, '--version'], text=True, stderr=subprocess.STDOUT)
    row_width = CASES[cid]['row_width']
    operator = CASES[cid].get('backend') == 'operator'
    key = hashlib.sha256((digest(candidate) + digest(HERE/'bridge.hip.cpp') + arch + compiler + '-O2' + str(row_width)).encode()).hexdigest()
    folder = cache / key
    folder.mkdir(parents=True, exist_ok=True)
    library = folder / 'kernel.so'
    if not library.exists():
        shutil.copy2(candidate, folder/'kernel.hip')
        shutil.copy2(HERE/'bridge.hip.cpp', folder/'bridge.hip.cpp')
        command = [hipcc, '-O2', '-std=c++17', '-shared', '-fPIC', f'--offload-arch={arch}', f'-DBENCH_ROW_WIDTH={row_width}',
                   str(folder/('kernel.hip' if operator else 'bridge.hip.cpp')), '-o', str(library)]
        started = time.monotonic()
        try:
            proc = subprocess.run(command, capture_output=True, text=True, timeout=90)
            (folder/'compile.stdout').write_text(proc.stdout)
            (folder/'compile.stderr').write_text(proc.stderr)
            write_json(folder/'compile.json', {'command': command, 'returncode': proc.returncode,
                'elapsed_seconds': time.monotonic()-started, 'compiler': compiler, 'source_sha256': digest(candidate)})
            if proc.returncode:
                raise RuntimeError(f'Compilation failed: {proc.stderr[-5000:]}')
        except subprocess.TimeoutExpired as exc:
            raise RuntimeError('HIP compilation exceeded 90 seconds.') from exc
    return library, compiler


def inputs_and_reference(cid, test):
    if 'data' in CASES[cid]:
        return tuple(torch.tensor(a, dtype=torch.int32) for a in make_inputs(CASES[cid],test))
    rows, pattern = test['groups'], test['pattern']
    rng = torch.Generator().manual_seed(test['seed'])
    lane = torch.arange(64, dtype=torch.int32).repeat(rows, 1)
    if cid in ('amd001', 'amd004'):
        x = torch.zeros((rows, 64), dtype=torch.int32)
        positives = torch.randint(1, 9, (rows, 64), generator=rng, dtype=torch.int32)
        if pattern == 'lower': x[:, :32] = positives[:, :32]
        elif pattern == 'upper': x[:, 32:] = positives[:, 32:]
        elif pattern == 'all': x = positives
        elif pattern == 'mixed':
            x = positives * torch.randint(0, 2, (rows, 64), generator=rng, dtype=torch.int32)
            x[:, 47] = 3
        elif pattern.startswith('lane'): x[:, int(pattern[4:])] = 3
        elif pattern != 'none': raise ValueError(pattern)
        aux = torch.zeros_like(x)
        values = (x > 0).sum(1) if cid == 'amd001' else x.sum(1)
        reference = values.to(torch.int32)[:, None].expand(-1, 64).clone()
    elif cid == 'amd005':
        width = test['width']
        x = torch.zeros((rows, 64), dtype=torch.int32)
        for row in range(rows):
            for group in range(64 // width):
                count = 1 if pattern == 'balanced' else (group + row) % width + 1
                x[row, group*width:group*width+count] = 1
        aux = torch.full_like(x, width)
        counts = (x.reshape(rows, 64//width, width) > 0).sum(2)
        reference = counts[:, :, None].expand(-1, -1, width).reshape(rows, 64).to(torch.int32)
    else:
        # Unique, nonzero values ensure wrong-lane reads cannot accidentally agree.
        offsets = torch.randint(1, 100, (rows, 1), generator=rng, dtype=torch.int32) * 100
        x = offsets + lane + 1
        if pattern == 'zero': aux = torch.zeros_like(lane)
        elif pattern == 'last': aux = torch.full_like(lane, 63)
        elif pattern == 'identity': aux = lane
        elif pattern == 'reverse': aux = 63-lane
        elif pattern == 'rotate': aux = (lane+17) % 64
        elif pattern == 'upper': aux = 32 + lane % 32
        elif pattern == 'low': aux = lane % 16
        elif pattern == 'uniform': aux = torch.randint(0, 64, (rows, 1), generator=rng, dtype=torch.int32).expand(-1, 64).clone()
        elif pattern == 'permute': aux = torch.stack([torch.randperm(64, generator=rng).to(torch.int32) for _ in range(rows)])
        else: raise ValueError(pattern)
        reference = torch.gather(x, 1, aux.to(torch.int64))
    return x.contiguous(), aux.contiguous(), reference.contiguous()


def guarded(values):
    storage = torch.full((values.numel()+64,), -123456789, dtype=torch.int32, device='cuda')
    logical = storage[32:-32].view(values.shape)
    logical.copy_(values)
    return storage, logical


def execute_test(lib, cid, test, test_id, repeats):
    x_cpu, aux_cpu, reference = inputs_and_reference(cid, test)
    trials = []
    for repeat in range(repeats):
        xs, x = guarded(x_cpu)
        auxs, aux = guarded(aux_cpu)
        outs, out = guarded(torch.full_like(x_cpu, -987654321))
        x_before, aux_before = xs.clone(), auxs.clone()
        status = lib.bench_launch(x.data_ptr(), aux.data_ptr(), out.data_ptr(), x.numel(), torch.cuda.current_stream().cuda_stream)
        if status:
            raise RuntimeError(f'HIP launch returned status {status}')
        torch.cuda.synchronize()
        actual = out.cpu()
        mismatch = (actual != reference).flatten().nonzero().flatten()
        guard_changed = torch.cat([(outs[:32] != -123456789).nonzero().flatten()-32,
                                   (outs[-32:] != -123456789).nonzero().flatten()+out.numel()]).cpu().tolist()
        checks = {'exact_output': mismatch.numel() == 0, 'output_guards': not guard_changed,
                  'inputs_unchanged': torch.equal(xs, x_before) and torch.equal(auxs, aux_before)}
        trials.append({'repeat': repeat+1, 'passed': all(checks.values()), 'checks': checks,
                       'output_sha256': hashlib.sha256(struct.pack(f'<{actual.numel()}i', *actual.flatten().tolist())).hexdigest(),
                       'mismatch_count': mismatch.numel(), 'changed_guard_offsets': guard_changed,
                       'first_mismatches': [{'row': int(i)//x_cpu.shape[1], 'column': int(i)%x_cpu.shape[1],
                                            'actual': int(actual.flatten()[i]), 'expected': int(reference.flatten()[i])}
                                           for i in mismatch[:8]]})
    return {'test_id': test_id, 'shape': list(x_cpu.shape), 'passed': all(t['passed'] for t in trials),
            'stable': len({(t['passed'], t['output_sha256'], json.dumps(t['checks'], sort_keys=True)) for t in trials}) == 1,
            'trials': trials, 'inputs': {'x': x_cpu.tolist(), 'aux': aux_cpu.tolist()},
            'reference_first_row': reference[0].tolist()}


def worker(args):
    arch = gpu()
    library, compiler = compile_candidate(args.candidate, args.cache, arch, args.case)
    lib = ctypes.CDLL(str(library.resolve()))
    if CASES[args.case].get('backend') == 'operator':
        import importlib
        runtime = importlib.import_module(CASES[args.case].get('runtime_module', 'operator_runtime'))
        runtime.configure_library(lib)
        tests = [runtime.execute_test(torch, lib, args.case, CASES[args.case], test, f'{subset}-{i+1:02d}', args.repeats)
                 for subset in (['visible', 'heldout'] if args.split == 'all' else [args.split])
                 for i,test in enumerate(CASES[args.case][subset])]
        write_json(args.output, {'case_id':args.case,'source_sha256':digest(args.candidate),
                                'library_sha256':digest(library),'compiler':compiler,'arch':arch,
                                'wave_size':64,'tests':tests,'status':'executed'})
        return
    lib.bench_launch.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_int, ctypes.c_void_p]
    lib.bench_launch.restype = ctypes.c_int
    lib.bench_wave_size.restype = ctypes.c_int
    if lib.bench_wave_size() != 64:
        raise RuntimeError('A 64-lane wave is required.')
    tests = []
    for subset in (['visible', 'heldout'] if args.split == 'all' else [args.split]):
        for i, test in enumerate(CASES[args.case][subset]):
            tests.append(execute_test(lib, args.case, test, f'{subset}-{i+1:02d}', args.repeats))
    write_json(args.output, {'case_id': args.case, 'source_sha256': digest(args.candidate),
                            'library_sha256': digest(library), 'compiler': compiler, 'arch': arch,
                            'wave_size': 64, 'tests': tests, 'status': 'executed'})


def run_isolated(root, cid, candidate, output, split, repeats):
    command = [sys.executable, str(HERE/'bench.py'), '_worker', '--case', cid,
               '--candidate', str(candidate.resolve()), '--cache', str((root/'cache').resolve()),
               '--split', split, '--repeats', str(repeats), '--output', str(output.resolve())]
    output.parent.mkdir(parents=True, exist_ok=True)
    started = time.monotonic()
    try:
        proc = subprocess.run(command, capture_output=True, text=True, timeout=150)
        stdout, stderr, code = proc.stdout, proc.stderr, proc.returncode
    except subprocess.TimeoutExpired as exc:
        stdout = exc.stdout or b''
        stderr = exc.stderr or b''
        stdout = stdout.decode(errors='replace') if isinstance(stdout, bytes) else stdout
        stderr = stderr.decode(errors='replace') if isinstance(stderr, bytes) else stderr
        code = 'timeout'
    output.with_suffix('.stdout').write_text(stdout)
    output.with_suffix('.stderr').write_text(stderr)
    record = {'command': command, 'exit_code': code, 'elapsed_seconds': time.monotonic()-started}
    write_json(output.with_suffix('.process.json'), record)
    if code != 0 or not output.exists():
        failure = {'case_id': cid, 'status': 'process_failed', 'exit_code': code, 'stderr_tail': stderr[-6000:]}
        write_json(output, failure)
        return failure
    return json.loads(output.read_text())


def validate(args):
    arch = gpu()
    props = torch.cuda.get_device_properties(0)
    selected = select_root_cases(args.root, args.cases)
    verify_definitions(args.root, selected)
    report_dir = args.root/'validation'/args.run
    report_dir.mkdir(parents=True, exist_ok=False)
    environment = {'utc': datetime.now(timezone.utc).isoformat(), 'gpu': props.name,
                   'arch': arch, 'torch': torch.__version__, 'hip': torch.version.hip,
                   'python': sys.version, 'visible_devices': torch.cuda.device_count(),
                   'sources': {p: digest(HERE/p) for p in SOURCE_FILES}}
    write_json(report_dir/'environment.json', environment)
    cases = []
    for cid in selected:
        spec = CASES[cid]
        item = {'case_id': cid, 'family': spec['family'], 'mechanism': spec['mechanism'],
                'context': spec['context'], 'definition_sha256':definition_digest(cid),
                'contract_sha256':digest(args.root/'tasks'/cid/'contract.json'), 'variants': {}}
        for variant in ['healthy', 'faulty', 'restored']:
            candidate = args.root/'private'/cid/variant/'kernel.hip'
            output = report_dir/cid/f'{variant}.json'
            output.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(candidate, output.with_suffix('.kernel.hip'))
            report = run_isolated(args.root, cid, candidate, output, 'all', args.repeats)
            checks = []
            if report['status'] == 'executed':
                configs = spec['visible']+spec['heldout']
                for result, config in zip(report['tests'], configs):
                    expected = not config['faulty_should_fail'] if variant == 'faulty' else True
                    allowed = set(spec.get('expected_fault_checks', [])) if variant == 'faulty' and not expected else set()
                    integrity = all(all(t['checks'].get(k, True) for k in
                                        ('output_guards','inputs_unchanged','workspace_guards') if k not in allowed)
                                    for t in result['trials'])
                    if variant == 'faulty' and spec.get('intermittent') and not expected:
                        checks.append(any(not t['passed'] for t in result['trials']) and integrity)
                    else:
                        checks.append(result['stable'] and result['passed'] == expected and integrity)
                stats = {'passed': sum(t['passed'] for t in report['tests']), 'total': len(report['tests']),
                         ('operator_invocations' if spec.get('backend') == 'operator' else 'kernel_executions'): sum(len(t['trials']) for t in report['tests']),
                         'expected_behavior': len(report['tests']) == len(checks) == len(configs) and all(checks),
                         'status': 'executed', 'source_sha256': digest(candidate)}
                if variant == 'faulty':
                    visible = [t for t in report['tests'] if t['test_id'].startswith('visible-')]
                    write_json(report_dir/cid/'failure.json', {'case_id': cid, 'tests': visible})
                    write_json(report_dir/cid/'device.json', {'gpu': props.name, 'arch': arch, 'wave_size': 64, 'dtype': spec.get('dtype', 'int32')})
            else:
                stats = {'status': report['status'], 'expected_behavior': False}
            item['variants'][variant] = stats
            print(json.dumps({'case_id': cid, 'variant': variant, **stats}), flush=True)
        item['admitted'] = all(v['expected_behavior'] for v in item['variants'].values())
        cases.append(item)
    summary = {'run': args.run, 'environment': environment, 'cases': cases,
               'all_admitted': all(c['admitted'] for c in cases), 'mutations': len(cases),
               'mechanism_groups': sorted({c['family'] for c in cases}), 'llm_evaluation_performed': False,
               'admitted_count': sum(c['admitted'] for c in cases),
               'operator_invocations': sum(v.get('operator_invocations', 0) for c in cases for v in c['variants'].values()),
               'kernel_executions': sum(v.get('kernel_executions', 0) for c in cases for v in c['variants'].values())}
    write_json(report_dir/'summary.json', summary)
    print(json.dumps({k:summary[k] for k in ('all_admitted','kernel_executions','operator_invocations')}), flush=True)
    return 0 if summary['all_admitted'] else 1


def pack(args):
    summary = json.loads((args.root/'validation'/args.run/'summary.json').read_text())
    admitted = {c['case_id']: c for c in summary['cases'] if c['admitted']}
    selected = args.cases.split(',') if args.cases else [c['case_id'] for c in summary['cases']]
    if not selected or any(cid not in admitted for cid in selected):
        raise ValueError('Only GPU-admitted cases from the selected validation run may be exported.')
    for cid in selected:
        if admitted[cid].get('definition_sha256') != definition_digest(cid):
            raise ValueError(f'{cid}: case definition changed after validation')
        if admitted[cid].get('contract_sha256') != digest(args.root/'tasks'/cid/'contract.json'):
            raise ValueError(f'{cid}: operation contract changed after validation')
        recorded = admitted[cid]['variants']['faulty']['source_sha256']
        if digest(args.root/'tasks'/cid/'kernel.hip') != recorded:
            raise ValueError(f'{cid}: source changed after validation')
    args.destination.mkdir(parents=True, exist_ok=False)
    for cid in selected:
        target = args.destination/cid
        target.mkdir()
        for name in ['kernel.hip', 'contract.json', 'TASK.md']:
            shutil.copy2(args.root/'tasks'/cid/name, target/name)
        for name in ['failure.json','device.json']:
            shutil.copy2(args.root/'validation'/args.run/cid/name, target/name)


def select_cases(value):
    selected = value.split(',') if value else list(CASES)
    if not selected or len(set(selected)) != len(selected) or any(cid not in CASES for cid in selected):
        raise ValueError('Case selection must contain distinct, known IDs.')
    return selected


def select_root_cases(root, value):
    if value:
        return select_cases(value)
    ids = [c['case_id'] for c in json.loads((root/'manifest.json').read_text())['cases']]
    return select_cases(','.join(ids))


def verify_definitions(root, selected):
    manifest = {c['case_id']: c for c in json.loads((root/'manifest.json').read_text())['cases']}
    for cid in selected:
        if manifest[cid]['definition_sha256'] != definition_digest(cid):
            raise ValueError(f'{cid}: rebuild the corpus after changing case definitions')
        if digest(root/'tasks'/cid/'contract.json') != manifest[cid]['contract_sha256']:
            raise ValueError(f'{cid}: generated contract changed')
        for variant in ('healthy','faulty','restored'):
            expected = manifest[cid]['faulty_sha256' if variant=='faulty' else 'healthy_sha256']
            if digest(root/'private'/cid/variant/'kernel.hip') != expected:
                raise ValueError(f'{cid}/{variant}: generated source changed')


def compile_corpus(args):
    selected = select_root_cases(args.root, args.cases)
    verify_definitions(args.root,selected)
    reports=[]
    for cid in selected:
        item={'case_id':cid,'arch':args.arch,'variants':{}}
        for variant in ('healthy','faulty'):
            try:
                lib,compiler=compile_candidate(args.root/'private'/cid/variant/'kernel.hip',args.root/'cache',args.arch,cid)
                value={'compiled':True,'library':str(lib),'compiler':compiler}
            except (RuntimeError,OSError,subprocess.SubprocessError) as exc:
                value={'compiled':False,'error':str(exc)}
            item['variants'][variant]=value
            print(json.dumps({'case_id':cid,'variant':variant,**value}),flush=True)
        reports.append(item)
    write_json(args.output,{'arch':args.arch,'cases':reports,'gpu_execution_performed':False})
    return 0 if all(v['compiled'] for r in reports for v in r['variants'].values()) else 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    p = sub.add_parser('build'); p.add_argument('--root', type=Path, required=True)
    p.add_argument('--cases', help='Build only these comma-separated case IDs.')
    p.add_argument('--refresh', action='store_true', help='Regenerate sources while preserving previous validation evidence.')
    sub.add_parser('inventory')
    p = sub.add_parser('compile')
    p.add_argument('--root', type=Path, required=True); p.add_argument('--arch', default='gfx950')
    p.add_argument('--cases'); p.add_argument('--output', type=Path, required=True)
    p = sub.add_parser('validate')
    p.add_argument('--root', type=Path, required=True); p.add_argument('--run', required=True)
    p.add_argument('--cases'); p.add_argument('--repeats', type=int, default=3)
    p = sub.add_parser('pack')
    p.add_argument('--root', type=Path, required=True); p.add_argument('--destination', type=Path, required=True)
    p.add_argument('--cases'); p.add_argument('--run', required=True)
    for name in ['evaluate', '_worker']:
        p = sub.add_parser(name)
        p.add_argument('--case', choices=CASES, required=True); p.add_argument('--candidate', type=Path, required=True)
        p.add_argument('--split', choices=['visible', 'heldout', 'all'], default='visible')
        p.add_argument('--repeats', type=int, default=1); p.add_argument('--output', type=Path, required=True)
        p.add_argument('--cache' if name == '_worker' else '--root', type=Path, required=True)
    args = parser.parse_args()
    if hasattr(args, 'repeats') and args.repeats < 1:
        parser.error('--repeats must be positive')
    if hasattr(args, 'run') and not re.fullmatch(r'[a-zA-Z0-9_-]+', args.run):
        parser.error('--run must be a simple identifier')
    if args.command == 'build':
        # Preserve the established 48-task default; operators use explicit --cases.
        selected = select_cases(args.cases) if args.cases else [cid for cid,s in CASES.items() if s.get('backend') != 'operator']
        build(args.root,args.refresh,selected)
    elif args.command == 'inventory': print(json.dumps(inventory(),indent=2))
    elif args.command == 'compile': return compile_corpus(args)
    elif args.command == 'validate': return validate(args)
    elif args.command == 'pack': pack(args)
    elif args.command == '_worker': worker(args)
    else:
        report = run_isolated(args.root, args.case, args.candidate, args.output, args.split, args.repeats)
        passed = report['status'] == 'executed' and all(t['passed'] for t in report['tests'])
        print(json.dumps({'passed': passed, 'status': report['status']}))
        return 0 if passed else 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
