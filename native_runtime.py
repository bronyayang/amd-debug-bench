"""Mixed-storage operator evaluator; byte guards and independent output fields.

Selected explicitly by native task definitions. The original evaluator is kept
unchanged so its recorded definitions and historical evidence remain usable.
"""
import hashlib
import importlib

from operator_runtime import configure_library, json_number


def tensor_bytes(tensor):
    # NumPy does not expose torch.bfloat16. Hash the representation, not a cast.
    return tensor.contiguous().view(__import__('torch').uint8).numpy().tobytes()


def execute_test(torch, lib, cid, spec, test, test_id, repeats):
    data = importlib.import_module(spec['input_module']).make_inputs(cid, test)
    inputs = {name: torch.tensor(desc['values'], dtype=getattr(torch, desc['dtype']))
              for name, desc in data['inputs'].items()}
    references = [(desc, torch.tensor(desc['values'], dtype=getattr(torch, desc['dtype'])))
                  for desc in data['outputs']]
    import ctypes
    params = (ctypes.c_int64 * len(test['params']))(*test['params'])
    requested = lib.bench_workspace_bytes(params)
    if requested > 64 * 1024**2:
        raise ValueError('Workspace query exceeds the 64 MiB per-call resource bound.')
    output_bytes = data['output_bytes']
    occupied = set()
    for desc, ref in references:
        start = desc['byte_offset']
        end = start + ref.numel() * ref.element_size()
        if start % ref.element_size() or start < 0 or end > output_bytes:
            raise ValueError('Invalid output field storage.')
        span = set(range(start, end))
        if occupied.intersection(span):
            raise ValueError('Output fields overlap.')
        occupied.update(span)

    def guarded(nbytes, values=None):
        storage = torch.full((nbytes + 512,), 173, dtype=torch.uint8, device='cuda')
        logical = storage[256:-256]
        logical.fill_(255)
        if values is not None:
            logical.copy_(values.contiguous().view(torch.uint8))
        return storage, logical

    trials = []
    for repeat in range(repeats):
        allocations = {name: guarded(value.numel()*value.element_size(), value)
                       for name, value in inputs.items()}
        before = {name: storage.clone() for name, (storage, _) in allocations.items()}
        out_storage, out = guarded(output_bytes)
        start = 512 + test['workspace_offset']
        scratch = torch.full((start + requested + 512,), 173, dtype=torch.uint8, device='cuda')
        scratch[start:start+requested].fill_(test['workspace_poison'])
        status = lib.bench_launch(*(allocations[n][1].data_ptr() for n in ('x', 'y', 'z')),
                                 out.data_ptr(), scratch.data_ptr()+start, params,
                                 torch.cuda.current_stream().cuda_stream)
        if status:
            raise RuntimeError(f'HIP launch returned status {status}')
        torch.cuda.synchronize()
        raw = out.cpu()
        fields, mismatches = [], []
        mismatch_count = 0
        for desc, reference in references:
            first = desc['byte_offset']
            actual = raw[first:first+reference.numel()*reference.element_size()].view(reference.dtype)
            tolerance = desc.get('tolerance', {})
            a, r = actual.to(torch.float64), reference.to(torch.float64)
            equal = (torch.isclose(a, r, rtol=tolerance.get('rtol', 0),
                                   atol=tolerance.get('atol', 0), equal_nan=False)
                     if tolerance else actual == reference)
            wrong = (~equal).nonzero().flatten().tolist()
            mismatch_count += len(wrong)
            mismatches.extend({'output': desc['name'], 'index': i,
                               'actual': json_number(actual[i].item()),
                               'expected': json_number(reference[i].item())} for i in wrong[:8])
            fields.append({'name': desc['name'], 'dtype': desc['dtype'],
                           'shape': desc['shape'], 'passed': not wrong,
                           'max_abs_error': json_number((a-r).abs().max().item()),
                           'comparison_tolerance': tolerance})
        checks = {'exact_output': mismatch_count == 0,
                  'output_guards': bool((out_storage[:256] == 173).all() and
                                        (out_storage[-256:] == 173).all()),
                  'inputs_unchanged': all(torch.equal(storage, before[name])
                                          for name, (storage, _) in allocations.items()),
                  'workspace_guards': bool((scratch[:start] == 173).all() and
                                           (scratch[start+requested:] == 173).all())}
        trials.append({'repeat': repeat+1, 'passed': all(checks.values()), 'checks': checks,
                       'mismatch_count': mismatch_count, 'first_mismatches': mismatches[:8],
                       'outputs': fields, 'output_sha256': hashlib.sha256(tensor_bytes(raw)).hexdigest()})
    return {'test_id': test_id, 'shape': [d['shape'] for d in data['outputs']],
            'params': test['params'], 'workspace_offset': test['workspace_offset'],
            'workspace_bytes': requested, 'workspace_poison': test['workspace_poison'],
            'physical_input_bytes': {n: v.numel()*v.element_size() for n, v in inputs.items()},
            'tensor_dtypes': {n: str(v.dtype) for n, v in inputs.items()},
            'output_layout': [{k: v for k, v in d.items() if k != 'values'} for d in data['outputs']],
            'input_preview': {n: [json_number(x) for x in v.tolist()[:24]] for n, v in inputs.items()},
            'input_sha256': {n: hashlib.sha256(tensor_bytes(v)).hexdigest() for n, v in inputs.items()},
            'reference_sha256': {d['name']: hashlib.sha256(tensor_bytes(v)).hexdigest() for d, v in references},
            'passed': all(t['passed'] for t in trials),
            'stable': len({t['output_sha256'] for t in trials}) == 1, 'trials': trials}
