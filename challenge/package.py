"""Package only challenge definitions matching successful GPU validation."""
import json
from pathlib import Path
import shutil
import tarfile

import bench
from challenge.cases import CASES
from challenge.runner import install


def main():
    install()
    root=bench.HERE/'corpus-challenge'
    result=bench.HERE/'results/challenge-mi250-20261113'
    validation=result/'collected/corpus-challenge/validation'
    destination=bench.HERE/'packages/mi250-challenge'
    if destination.exists():raise FileExistsError(destination)
    bench.verify_definitions(root,list(CASES))
    origins={}
    for path in sorted(validation.glob('*/summary.json')):
        summary=json.loads(path.read_text())
        for entry in summary['cases']:
            cid=entry['case_id']
            if entry['admitted'] and entry['definition_sha256']==bench.definition_digest(cid):
                origins[cid]=(path.parent,entry)
    assert set(origins)==set(CASES),f'Missing validated tasks: {set(CASES)-set(origins)}'
    manifest=[]
    for cid,(folder,entry) in sorted(origins.items()):
        spec=CASES[cid];target=destination/cid;target.mkdir(parents=True)
        source=root/'tasks'/cid
        assert bench.digest(source/'kernel.hip')==entry['variants']['faulty']['source_sha256']
        assert bench.digest(source/'contract.json')==entry['contract_sha256']
        for name in ('kernel.hip','contract.json'):shutil.copy2(source/name,target/name)
        (target/'TASK.md').write_text('Repair the complete kernel.hip pipeline to satisfy contract.json. '
            'The supplied failure report describes the original source. The evaluation policy determines '
            'whether later execution feedback is available. Final scoring includes additional inputs. '
            'Return the complete corrected kernel.hip.\n')
        for name in ('failure.json','device.json'):shutil.copy2(folder/cid/name,target/name)
        failure=json.loads((target/'failure.json').read_text())
        assert all(t['test_id'].startswith('visible-') for t in failure['tests'])
        assert any(not t['passed'] for t in failure['tests'])
        for variant in ('healthy','faulty','restored'):
            report=json.loads((folder/cid/f'{variant}.json').read_text())
            assert report['status']=='executed' and len(report['tests'])==14
            assert report['source_sha256']==entry['variants'][variant]['source_sha256']
        manifest.append(dict(case_id=cid,validation_run=folder.name,
            definition_sha256=bench.definition_digest(cid),repair_scope=spec['proposed_tier'],
            package_sha256={p.name:bench.digest(p) for p in sorted(target.iterdir())},
            validation=entry))
    bench.write_json(result/'cohort.json',dict(tasks=manifest,validated_count=len(manifest),
        visible_configs_per_task=4,hidden_configs_per_task=10,trials_per_config=3,
        scored_model_calls_before_freeze=0))
    with tarfile.open(result/'tasks-mi250.tar.gz','w:gz') as tar:
        for p in sorted(destination.glob('*/*')):tar.add(p,arcname=str(p.relative_to(destination)))
    print(json.dumps(dict(packaged=len(manifest),destination=str(destination))))


if __name__=='__main__':main()
