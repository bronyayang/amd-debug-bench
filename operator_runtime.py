"""GPU execution for variable-shaped, multi-launch operator task submissions."""
import ctypes
import hashlib
import math

from operator_data import make_operator_inputs


def json_number(value):
    if isinstance(value, float) and not math.isfinite(value):
        return 'NaN' if math.isnan(value) else ('Infinity' if value > 0 else '-Infinity')
    return value


def execute_test(torch, lib, cid, spec, test, test_id, repeats):
    arrays = make_operator_inputs(cid, test)
    dtype = getattr(torch, spec['dtype'])
    x_cpu,y_cpu,z_cpu,ref = [torch.tensor(a,dtype=dtype) for a in arrays[:4]]
    params = (ctypes.c_int64 * len(test['params']))(*test['params'])
    requested = lib.bench_workspace_bytes(params)
    if requested > 64*1024*1024:
        raise ValueError('Workspace query exceeds the 64 MiB per-call resource bound.')
    offset = test['workspace_offset']
    def guarded(values):
        storage=torch.full((values.numel()+64,),-123456789,dtype=dtype,device='cuda')
        logical=storage[32:-32]
        logical.copy_(values)
        return storage,logical
    trials=[]
    for _ in range(repeats):
        xs,x=guarded(x_cpu); ys,y=guarded(y_cpu); zs,z=guarded(z_cpu)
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
        equal=actual==ref
        mismatch=(~equal).nonzero().flatten()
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
            'workspace_poison':test['workspace_poison'],
            'passed':all(t['passed'] for t in trials),
            'stable':len({t['output_sha256'] for t in trials})==1,
            'trials':trials,
            'input_preview':{'x':arrays[0][:24],'y':arrays[1][:24],'z':arrays[2][:24]},
            'input_sha256':[hashlib.sha256(a.numpy().tobytes()).hexdigest() for a in (x_cpu,y_cpu,z_cpu)],
            'reference_sha256':hashlib.sha256(ref.numpy().tobytes()).hexdigest()}


def configure_library(lib):
    lib.bench_workspace_bytes.argtypes=[ctypes.POINTER(ctypes.c_int64)]
    lib.bench_workspace_bytes.restype=ctypes.c_size_t
    lib.bench_launch.argtypes=[ctypes.c_void_p]*5+[ctypes.POINTER(ctypes.c_int64),ctypes.c_void_p]
    lib.bench_launch.restype=ctypes.c_int
