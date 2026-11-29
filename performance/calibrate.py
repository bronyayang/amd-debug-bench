"""Freeze per-configuration graph sizes using working-only calibration data."""
import json
import math
import statistics
import tarfile
from collections import Counter

import bench
from ablation.runner import install
from performance.analyze import audit_result
from performance.cluster import REMOTE, ssh, occupancy
from performance.prepare import INPUT, OUTPUT


def main():
    install()
    manifest=json.loads((OUTPUT/'manifest.json').read_text())
    assert manifest['version']=='wavefix-performance-v1'
    calibration=bench.HERE/'runs/performance-mi250-20261129/calibration/performance-controls'
    schedule={};ratios=[];files={}
    for cid in manifest['cases']:
        folder=calibration/cid/'working'
        result=json.loads((folder/'result.json').read_text())
        assert audit_result(folder,result,manifest['settings']) is not None,cid
        schedule[cid]={}
        for test in result['configurations']:
            schedule[cid][test['test_id']]=max(1,min(64,math.floor(200/test['working_us'])))
            ratios.append(test['latency_ratio'])
        for path in folder.glob('*.json'):
            files[str(path.relative_to(calibration))]=bench.digest(path)
    assert len(schedule)==81
    record=dict(calibration_files=files,control_configurations=len(ratios),
        calibration_ratio_range=[min(ratios),max(ratios)],median_ratio=statistics.median(ratios),
        batch_size_counts=dict(sorted(Counter(n for tests in schedule.values() for n in tests.values()).items())),
        rule='max(1, min(64, floor(200 / working_us)))',target_graph_us=200)
    bench.write_json(OUTPUT/'manifest-calibration.json',manifest)
    manifest['version']='wavefix-performance-v2'
    manifest['settings'].update(batch_operations=schedule,
        timer='HIP events around replay of 1--64 complete operations; batch size frozen from working-only calibration',
        calibration_rule=record['rule'],calibration_manifest_sha256=bench.digest(OUTPUT/'manifest-calibration.json'))
    # Archive the first control run, then install the calibrated implementation.
    state=occupancy();assert not state['own_kfd_pids']
    script='''from pathlib import Path
r=Path(ROOT)
assert not (r/'performance-output').exists()
assert not (r/'performance-calibration-controls').exists()
(r/'performance-controls').rename(r/'performance-calibration-controls')
'''
    ssh(['python3','-'],input='ROOT='+repr(REMOTE)+'\n'+script,timeout=60)
    (OUTPUT/'controls').rename(OUTPUT/'calibration-controls-processes')
    (OUTPUT/'controls-finished.json').rename(OUTPUT/'calibration-controls-finished.json')
    for path in (INPUT/'manifest.json',OUTPUT/'manifest.json'):bench.write_json(path,manifest)
    archive=OUTPUT/'final-timer.tar.gz';hashes={}
    with tarfile.open(archive,'w:gz') as tar:
        for path in sorted((bench.HERE/'performance').glob('*.py')):
            name=str(path.relative_to(bench.HERE));tar.add(path,arcname=name);hashes[name]=bench.digest(path)
        name='performance-input/manifest.json'
        tar.add(INPUT/'manifest.json',arcname=name);hashes[name]=bench.digest(INPUT/'manifest.json')
    import subprocess
    from performance.cluster import HOST
    subprocess.run(['scp','-q',str(archive),HOST+':'+REMOTE+'/final-timer.tar.gz'],check=True)
    ssh(['tar','-xzf',REMOTE+'/final-timer.tar.gz','-C',REMOTE],timeout=90)
    verify='''import hashlib,pathlib
r=pathlib.Path(ROOT)
assert all(hashlib.sha256((r/p).read_bytes()).hexdigest()==v for p,v in HASHES.items())
print(len(HASHES))
'''
    ssh(['python3','-'],input=f'ROOT={REMOTE!r}\nHASHES={hashes!r}\n'+verify,timeout=90)
    bench.write_json(OUTPUT/'calibration.json',record)
    bench.write_json(OUTPUT/'final-timer-hashes.json',hashes)
    print(json.dumps({k:v for k,v in record.items() if k!='calibration_files'},indent=2))


if __name__=='__main__':main()
