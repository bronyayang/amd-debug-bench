"""GPU execution for variable-shaped, multi-launch operator task submissions."""
import ctypes
import hashlib
import math
import importlib

from operator_data import make_operator_inputs


def json_number(value):
    if isinstance(value, float) and not math.isfinite(value):
        return 'NaN' if math.isnan(value) else ('Infinity' if value > 0 else '-Infinity')
    return value


def execute_test(torch, lib, cid, spec, test, test_id, repeats):
    factory = (importlib.import_module(spec['input_module']).make_inputs
               if spec.get('input_module') else make_operator_inputs)
    arrays = factory(cid, test)
    dtype = getattr(torch, spec['dtype'])
    x_cpu,y_cpu,z_cpu,ref = [torch.tensor(a,dtype=dtype) for a in arrays[:4]]
    params = (ctypes.c_int64 * len(test['params']))(*test['params'])
    requested = lib.bench_workspace_bytes(params)
    if requested > 64*1024*1024:
        raise ValueError('Workspace query exceeds the 64 MiB per-call resource bound.')
    offset = test['workspace_offset']
    def guarded(values, name=None):
        layout=spec.get('large_strided_input',{})
        physical_size=values.numel()
        if name is not None and layout.get('name')==name:
            rows=test['params'][layout['rows_parameter']]
            cols=test['params'][layout['columns_parameter']]
            stride=test['params'][layout['byte_stride_parameter']]//values.element_size()
            physical_size=(rows-1)*stride+cols
            if physical_size*values.element_size()>4*1024**3:
                raise ValueError('Physical input span exceeds the 4 GiB case resource bound.')
        storage=torch.full((physical_size+64,),-123456789,dtype=dtype,device='cuda')
        logical=storage[32:-32]
        if name is not None and layout.get('name')==name:
            logical.as_strided((rows,cols),(stride,1)).copy_(values.reshape(rows,cols))
        else:
            logical.copy_(values)
        return storage,logical
    trials=[]
    for _ in range(repeats):
        xs,x=guarded(x_cpu,'x'); ys,y=guarded(y_cpu,'y'); zs,z=guarded(z_cpu,'z')
        os,out=guarded(torch.full_like(ref,-987654321))
        before=[s.clone() for s in (xs,ys,zs)]
        # 512-byte prefix keeps the base aligned; offset deliberately tests suballocation.
        start=512+offset
        scratch=torch.full((start+requested+512,),173,dtype=torch.uint8,device='cuda')
        scratch[start:start+requested].fill_(test['workspace_poison'])
        status=lib.bench_launch(x.data_ptr(),y.data_ptr(),z.data_ptr(),out.data_ptr(),
                               scratch.data_ptr()+start,params,torch.cuda.current_stream().cuda_stream)
        if status:
            raise RuntimeError(f'HIP launch returned status {status}')
        torch.cuda.synchronize()
        actual=out.cpu()
        tolerance = spec.get('tolerance', {})
        equal=(torch.isclose(actual,ref,rtol=tolerance.get('rtol',0),
                             atol=tolerance.get('atol',0),equal_nan=False)
               if tolerance else actual==ref)
        mismatch=(~equal).nonzero().flatten()
        # The stable report key means the declared output comparison passed.
        checks={'exact_output':bool(equal.all()),
                'output_guards':bool((os[:32]==-123456789).all() and (os[-32:]==-123456789).all()),
                'inputs_unchanged':all(torch.equal(a,b) for a,b in zip((xs,ys,zs),before)),
                'workspace_guards':bool((scratch[:start]==173).all() and (scratch[start+requested:]==173).all())}
        trials.append({'passed':all(checks.values()),'checks':checks,
                       'mismatch_count':mismatch.numel(),
                       'first_mismatches':[{'index':i,'actual':json_number(actual[i].item()),
                                            'expected':json_number(ref[i].item())} for i in mismatch[:8].tolist()],
                       'output_sha256':hashlib.sha256(actual.numpy().tobytes()).hexdigest()})
    return {'test_id':test_id,'shape':arrays[4],'params':test['params'],
            'workspace_offset':offset,'workspace_bytes':requested,
            'physical_input_bytes':dict(zip(('x','y','z'),[a.numel()*a.element_size() for a in (x,y,z)])),
            'workspace_poison':test['workspace_poison'], 'comparison_tolerance':spec.get('tolerance',{}),
            'passed':all(t['passed'] for t in trials),
            'stable':len({t['output_sha256'] for t in trials})==1,
            'trials':trials,
            'input_preview':{name:[json_number(v) for v in arr[:24]]
                             for name,arr in zip(('x','y','z'),arrays[:3])},
            'input_sha256':[hashlib.sha256(a.numpy().tobytes()).hexdigest() for a in (x_cpu,y_cpu,z_cpu)],
            'reference_sha256':hashlib.sha256(ref.numpy().tobytes()).hexdigest()}


def configure_library(lib):
    lib.bench_workspace_bytes.argtypes=[ctypes.POINTER(ctypes.c_int64)]
    lib.bench_workspace_bytes.restype=ctypes.c_size_t
    lib.bench_launch.argtypes=[ctypes.c_void_p]*5+[ctypes.POINTER(ctypes.c_int64),ctypes.c_void_p]
    lib.bench_launch.restype=ctypes.c_int
