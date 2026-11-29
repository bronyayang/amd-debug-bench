"""Time frozen shared libraries through the unchanged reference/guard checkers.

Each task runs in its own process on one assigned GPU. The timing proxy adds
graph replay before the original checker's post-launch validation, preserving
the reference inputs, allocation layout, output comparisons and guard checks.
"""
import argparse
import ctypes
import hashlib
import importlib
import json
import statistics
import time
import traceback
from pathlib import Path

import bench
from ablation.runner import CASES, install


def atomic(path,value):
    path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_suffix(path.suffix+'.tmp')
    tmp.write_text(json.dumps(value,indent=2,allow_nan=False)+'\n');tmp.replace(path)


class TimedLibrary:
    def __init__(self,torch,lib,settings):
        self.torch,self.lib,self.settings=torch,lib,settings
        self.measurement=None

    def __getattr__(self,name):return getattr(self.lib,name)

    def bench_launch(self,*args):
        torch,lib=self.torch,self.lib
        # All data preparation happened before this call. The caller keeps its
        # input/output/workspace allocations alive throughout graph replay.
        status=lib.bench_launch(*args)
        if status:return status
        torch.cuda.synchronize()
        graph=torch.cuda.CUDAGraph()
        stream=torch.cuda.current_stream()
        n=self.settings['graph_operations']
        with torch.cuda.graph(graph,stream=stream):
            for _ in range(n):
                status=lib.bench_launch(*args)
                if status:raise RuntimeError(f'Captured HIP launch failed: {status}')
        # Warm the exact complete operation, including all stages, before sampling.
        until=time.monotonic()+self.settings['warmup_seconds']
        warmups=0
        while time.monotonic()<until or warmups<3:
            graph.replay();stream.synchronize();warmups+=1
        start=torch.cuda.Event(enable_timing=True)
        end=torch.cuda.Event(enable_timing=True)
        values=[]
        for _ in range(self.settings['samples_per_phase']):
            start.record(stream);graph.replay();end.record(stream)
            end.synchronize()
            elapsed=start.elapsed_time(end)*1000/n
            if not 0<elapsed<1e8:raise RuntimeError(f'Invalid event timing {elapsed}')
            values.append(elapsed)
        self.measurement=dict(samples_us=values,median_us=statistics.median(values),
            warmup_graph_replays=warmups,graph_operations=n)
        graph.reset()
        return 0


def load_library(path,cid,cache):
    library,compiler=bench.compile_candidate(path,cache,'gfx90a',cid)
    lib=ctypes.CDLL(str(library.resolve()))
    if CASES[cid].get('backend')=='operator':
        import operator_runtime
        operator_runtime.configure_library(lib)
    else:
        lib.bench_launch.argtypes=[ctypes.c_void_p,ctypes.c_void_p,ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p]
        lib.bench_launch.restype=ctypes.c_int
        lib.bench_wave_size.restype=ctypes.c_int
        assert lib.bench_wave_size()==64
    return lib,dict(library_sha256=bench.digest(library),compiler=compiler)


def phase(torch,lib,cid,test,test_id,settings,stream):
    proxy=TimedLibrary(torch,lib,settings)
    with torch.cuda.stream(stream):
        if CASES[cid].get('backend')=='operator':
            runtime=importlib.import_module(CASES[cid].get('runtime_module','operator_runtime'))
            check=runtime.execute_test(torch,proxy,cid,CASES[cid],test,test_id,1)
        else:
            check=bench.execute_test(proxy,cid,test,test_id,1)
    assert proxy.measurement is not None
    return dict(timing=proxy.measurement,correct=check['passed'] and check['stable'],
        checks=check['trials'][0]['checks'],output_sha256=check['trials'][0]['output_sha256'],
        mismatch_count=check['trials'][0]['mismatch_count'],
        first_mismatches=check['trials'][0]['first_mismatches'],
        input_sha256=check.get('input_sha256'),reference_sha256=check.get('reference_sha256'))


def measure_pair(torch,working,repair,cid,test,test_id,settings,stream,folder):
    effective=dict(settings,graph_operations=settings.get('batch_operations',{}).get(cid,{}).get(test_id,settings['graph_operations']))
    attempts=[]
    for attempt in range(1,settings['max_measurement_attempts']+1):
        destination=folder/f'{test_id}-attempt-{attempt}.json'
        if destination.exists():
            trial=json.loads(destination.read_text())
        else:
            phases=[]
            for label in settings['phase_order']:
                value=phase(torch,working if label=='working' else repair,cid,test,test_id,effective,stream)
                phases.append(dict(variant=label,**value))
            base=[v for v in phases if v['variant']=='working']
            cand=[v for v in phases if v['variant']=='repair']
            before,after=[v['timing']['median_us'] for v in base]
            drift=max(before/after,after/before)
            source_stability=all(len({v['output_sha256'] for v in group})==1 for group in (base,cand))
            correct=all(v['correct'] for v in phases) and source_stability
            base_us=statistics.median([x for v in base for x in v['timing']['samples_us']])
            repair_us=statistics.median([x for v in cand for x in v['timing']['samples_us']])
            trial=dict(test_id=test_id,attempt=attempt,phases=phases,baseline_drift=drift,
                correct=correct,source_stability=source_stability,
                working_us=base_us,repair_us=repair_us,
                latency_ratio=repair_us/base_us,
                accepted=correct and drift<=settings['max_baseline_drift'])
            atomic(destination,trial)
        attempts.append(trial)
        # Correctness failures are retained, never retried as timing noise.
        if trial['accepted'] or not trial['correct']:break
    final=attempts[-1]
    return dict(test_id=test_id,attempts=len(attempts),accepted=final['accepted'],
        correct=final['correct'],baseline_drift=final['baseline_drift'],
        working_us=final['working_us'],repair_us=final['repair_us'],
        latency_ratio=final['latency_ratio'] if final['accepted'] else None)


def run(args):
    install();arch=bench.gpu();torch=bench.torch
    torch.set_num_threads(1)
    assert arch=='gfx90a' and torch.cuda.device_count()==1
    manifest=json.loads((args.input/'manifest.json').read_text());settings=manifest['settings']
    cid=args.case;entry=manifest['cases'][cid]
    assert bench.definition_digest(cid)==entry['definition_sha256']
    working_path=args.input/cid/'working.hip'
    assert bench.digest(working_path)==entry['working_sha256']
    working,working_info=load_library(working_path,cid,args.cache)
    stream=torch.cuda.Stream()
    selected=([args.source] if args.source else sorted(entry['sources']))
    if args.control:selected=['working']
    for source in selected:
        folder=args.output/cid/source;result_path=folder/'result.json'
        if result_path.exists():continue
        start=time.monotonic()
        try:
            path=working_path if source=='working' else args.input/cid/(source+'.hip')
            assert bench.digest(path)==(entry['working_sha256'] if source=='working' else source)
            repair,repair_info=load_library(path,cid,args.cache)
            summaries=[]
            for subset in ('visible','heldout'):
                for i,test in enumerate(CASES[cid][subset]):
                    test_id=f'{subset}-{i+1:02d}'
                    summaries.append(measure_pair(torch,working,repair,cid,test,test_id,settings,stream,folder))
            result=dict(status='measured',case_id=cid,source_sha256=bench.digest(path),
                working_sha256=entry['working_sha256'],working_library=working_info,
                repair_library=repair_info,settings_sha256=hashlib.sha256(json.dumps(settings,sort_keys=True).encode()).hexdigest(),
                configurations=summaries,complete=all(t['accepted'] for t in summaries),
                seconds=time.monotonic()-start,device=str(torch.cuda.get_device_properties(0)))
        except Exception as exc:
            result=dict(status='measurement_error',case_id=cid,source_sha256=source,
                error=repr(exc),traceback=traceback.format_exc(),seconds=time.monotonic()-start)
        atomic(result_path,result)
        print(json.dumps({k:v for k,v in result.items() if k not in ('working_library','repair_library','configurations','traceback')}),flush=True)
        if result['status']=='measurement_error':
            # A bad HIP context must not contaminate the next source.
            raise RuntimeError(result['error'])


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--case',required=True)
    p.add_argument('--source')
    p.add_argument('--control',action='store_true')
    p.add_argument('--input',type=Path,default=Path('performance-input'))
    p.add_argument('--output',type=Path,default=Path('performance-output'))
    p.add_argument('--cache',type=Path,default=Path('performance-cache'))
    run(p.parse_args())
