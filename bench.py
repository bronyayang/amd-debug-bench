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

from cases import CASES

HERE = Path(__file__).resolve().parent


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, allow_nan=False) + '\n')


def build(root):
    root.mkdir(parents=True, exist_ok=False)
    for cid, spec in CASES.items():
        old, new = spec['mutation']
        assert spec['source'].count(old) == 1
        offset = spec['source'].index(old)
        faulty = spec['source'][:offset] + new + spec['source'][offset+len(old):]
        restored = faulty[:offset] + old + faulty[offset+len(new):]
        assert restored == spec['source']
        for variant, src in [('healthy', spec['source']), ('faulty', faulty), ('restored', restored)]:
            folder = root / 'private' / cid / variant
            folder.mkdir(parents=True)
            (folder / 'kernel.hip').write_text(src)
        public = root / 'tasks' / cid
        public.mkdir(parents=True)
        (public / 'kernel.hip').write_text(faulty)
        write_json(public / 'contract.json', {
            'case_id': cid, 'operation': spec['operation'], 'aux_contract': spec['aux_contract'],
            'shape': '[rows, 64]', 'dtype': 'int32', 'layout': 'contiguous',
            'signature': 'candidate_kernel(const int32_t* x, const int32_t* aux, int32_t* out, int n)',
            'launch': 'One 64-thread block per row; all 64 lanes participate.',
            'requirements': ['Write all output elements.', 'Do not modify inputs or access outside logical tensors.',
                             'Preserve the signature and GPU implementation. Modify only kernel.hip.'],
            'comparison': 'Exact integer equality against an independent reference.',
        })
        (public / 'TASK.md').write_text(
            'Repair kernel.hip to satisfy contract.json. Use the supplied failure report and visible-test tool.\n'
            'The final checker uses additional inputs. Return the full corrected kernel.hip.\n')
        write_json(root / 'private' / cid / 'ground_truth.json', {
            'family': spec['family'], 'mechanism': spec['mechanism'], 'explanation': spec['explanation'],
            'mutation': {'before': old, 'after': new, 'source_offset': offset},
            'visible': spec['visible'], 'heldout': spec['heldout'],
        })
    print(json.dumps({'built': str(root), 'mutations': len(CASES)}), flush=True)


def gpu():
    global torch
    import torch
    if not torch.cuda.is_available() or not torch.version.hip:
        raise RuntimeError('A ROCm PyTorch environment and AMD GPU are required.')
    props = torch.cuda.get_device_properties(0)
    arch = props.gcnArchName.split(':')[0]
    if arch != 'gfx950':
        raise RuntimeError(f'This initial cohort is validated only for gfx950; found {arch}.')
    return arch


def compile_candidate(candidate, cache, arch):
    hipcc = shutil.which('hipcc') or '/opt/rocm/bin/hipcc'
    compiler = subprocess.check_output([hipcc, '--version'], text=True, stderr=subprocess.STDOUT)
    key = hashlib.sha256((digest(candidate) + digest(HERE/'bridge.hip.cpp') + arch + compiler + '-O2').encode()).hexdigest()
    folder = cache / key
    folder.mkdir(parents=True, exist_ok=True)
    library = folder / 'kernel.so'
    if not library.exists():
        shutil.copy2(candidate, folder/'kernel.hip')
        shutil.copy2(HERE/'bridge.hip.cpp', folder/'bridge.hip.cpp')
        command = [hipcc, '-O2', '-std=c++17', '-shared', '-fPIC', f'--offload-arch={arch}',
                   str(folder/'bridge.hip.cpp'), '-o', str(library)]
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
                       'first_mismatches': [{'row': int(i)//64, 'lane': int(i)%64,
                                            'actual': int(actual.flatten()[i]), 'expected': int(reference.flatten()[i])}
                                           for i in mismatch[:8]]})
    return {'test_id': test_id, 'shape': list(x_cpu.shape), 'passed': all(t['passed'] for t in trials),
            'stable': len({(t['passed'], t['output_sha256'], json.dumps(t['checks'], sort_keys=True)) for t in trials}) == 1,
            'trials': trials, 'inputs': {'x': x_cpu.tolist(), 'aux': aux_cpu.tolist()},
            'reference_first_row': reference[0].tolist()}


def worker(args):
    arch = gpu()
    library, compiler = compile_candidate(args.candidate, args.cache, arch)
    lib = ctypes.CDLL(str(library.resolve()))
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
    selected = args.cases.split(',') if args.cases else list(CASES)
    if any(cid not in CASES for cid in selected):
        raise ValueError('Unknown case ID')
    report_dir = args.root/'validation'/args.run
    report_dir.mkdir(parents=True, exist_ok=False)
    environment = {'utc': datetime.now(timezone.utc).isoformat(), 'gpu': props.name,
                   'arch': arch, 'torch': torch.__version__, 'hip': torch.version.hip,
                   'python': sys.version, 'visible_devices': torch.cuda.device_count(),
                   'sources': {p: digest(HERE/p) for p in ['bench.py', 'cases.py', 'bridge.hip.cpp']}}
    write_json(report_dir/'environment.json', environment)
    cases = []
    for cid in selected:
        spec = CASES[cid]
        item = {'case_id': cid, 'family': spec['family'], 'mechanism': spec['mechanism'], 'variants': {}}
        for variant in ['healthy', 'faulty', 'restored']:
            candidate = args.root/'private'/cid/variant/'kernel.hip'
            output = report_dir/cid/f'{variant}.json'
            report = run_isolated(args.root, cid, candidate, output, 'all', args.repeats)
            checks = []
            if report['status'] == 'executed':
                configs = spec['visible']+spec['heldout']
                for result, config in zip(report['tests'], configs):
                    expected = not config['faulty_should_fail'] if variant == 'faulty' else True
                    checks.append(result['stable'] and result['passed'] == expected)
                stats = {'passed': sum(t['passed'] for t in report['tests']), 'total': len(report['tests']),
                         'kernel_executions': sum(len(t['trials']) for t in report['tests']),
                         'expected_behavior': len(checks) == len(configs) and all(checks),
                         'status': 'executed', 'source_sha256': digest(candidate)}
                if variant == 'faulty':
                    visible = [t for t in report['tests'] if t['test_id'].startswith('visible-')]
                    write_json(args.root/'tasks'/cid/'failure.json', {'case_id': cid, 'tests': visible})
                    write_json(args.root/'tasks'/cid/'device.json', {'gpu': props.name, 'arch': arch, 'wave_size': 64, 'dtype': 'int32'})
            else:
                stats = {'status': report['status'], 'expected_behavior': False}
            item['variants'][variant] = stats
            print(json.dumps({'case_id': cid, 'variant': variant, **stats}), flush=True)
        item['admitted'] = all(v['expected_behavior'] for v in item['variants'].values())
        cases.append(item)
    summary = {'run': args.run, 'environment': environment, 'cases': cases,
               'all_admitted': all(c['admitted'] for c in cases), 'mutations': len(cases),
               'mechanism_groups': sorted({c['family'] for c in cases}), 'llm_evaluation_performed': False,
               'kernel_executions': sum(v.get('kernel_executions', 0) for c in cases for v in c['variants'].values())}
    write_json(report_dir/'summary.json', summary)
    print(json.dumps({'all_admitted': summary['all_admitted'], 'kernel_executions': summary['kernel_executions']}), flush=True)
    return 0 if summary['all_admitted'] else 1


def pack(args):
    summary = json.loads((args.root/'validation'/args.run/'summary.json').read_text())
    admitted = {c['case_id']: c for c in summary['cases'] if c['admitted']}
    selected = args.cases.split(',') if args.cases else [c['case_id'] for c in summary['cases']]
    if not selected or any(cid not in admitted for cid in selected):
        raise ValueError('Only GPU-admitted cases from the selected validation run may be exported.')
    for cid in selected:
        recorded = admitted[cid]['variants']['faulty']['source_sha256']
        if digest(args.root/'tasks'/cid/'kernel.hip') != recorded:
            raise ValueError(f'{cid}: source changed after validation')
    args.destination.mkdir(parents=True, exist_ok=False)
    for cid in selected:
        target = args.destination/cid
        target.mkdir()
        for name in ['kernel.hip', 'contract.json', 'TASK.md', 'failure.json', 'device.json']:
            shutil.copy2(args.root/'tasks'/cid/name, target/name)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    p = sub.add_parser('build'); p.add_argument('--root', type=Path, required=True)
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
    if args.command == 'build': build(args.root)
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
