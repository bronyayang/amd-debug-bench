"""Preflight checks that timing uses the selected source and all operation stages."""
import json
from pathlib import Path

import bench
from ablation.runner import CASES, install
from performance.measure import load_library, phase, atomic


class Twice:
    def __init__(self,lib):self.lib=lib
    def __getattr__(self,name):return getattr(self.lib,name)
    def bench_launch(self,*args):
        first=self.lib.bench_launch(*args)
        return first or self.lib.bench_launch(*args)


def main():
    install();assert bench.gpu()=='gfx90a'
    torch=bench.torch;torch.set_num_threads(1)
    settings=json.loads(Path('performance-input/manifest.json').read_text())['settings']
    stream=torch.cuda.Stream();out=Path('performance-probes');out.mkdir(exist_ok=True)
    results=[]
    for cid in ('amd004','amd055','ch001'):
        spec=CASES[cid]
        healthy=Path('performance-input')/cid/'working.hip'
        bad=out/(cid+'-faulty.hip');bad.write_text(spec['source'].replace(*spec['mutation'],1))
        working,_=load_library(healthy,cid,Path('performance-cache'))
        faulty,_=load_library(bad,cid,Path('performance-cache'))
        index,test=next((i,t) for i,t in enumerate(spec['visible']) if t['faulty_should_fail'])
        test_id=f'visible-{index+1:02d}'
        effective=dict(settings,graph_operations=settings.get('batch_operations',{}).get(cid,{}).get(test_id,settings['graph_operations']))
        a=phase(torch,working,cid,test,test_id,effective,stream)
        b=phase(torch,Twice(working),cid,test,test_id,effective,stream)
        f=phase(torch,faulty,cid,test,test_id,effective,stream)
        ratio=b['timing']['median_us']/a['timing']['median_us']
        record=dict(case_id=cid,working=a,twice=b,faulty=f,double_latency_ratio=ratio,
            healthy_source_sha256=bench.digest(healthy),faulty_source_sha256=bench.digest(bad))
        atomic(out/(cid+'.json'),record)
        assert a['correct'] and b['correct'] and not f['correct'],cid
        assert 1.6<ratio<2.5,(cid,ratio)
        results.append(dict(case_id=cid,correct_source_dispatch=True,double_latency_ratio=ratio))
    atomic(out/'summary.json',dict(status='passed',checks=results))
    print(json.dumps(results),flush=True)


if __name__=='__main__':main()
