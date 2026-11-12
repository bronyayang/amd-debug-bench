#!/usr/bin/env python3
"""Recheck the delivered package hashes and their exact GPU evidence."""
import hashlib
import json
from pathlib import Path
import sys
import tarfile

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import bench
import harness


def audit():
    root=bench.HERE
    result=root/'results/operators-mi250-20261112'
    cohort=json.loads((result/'cohort.json').read_text())
    packages=root/'packages/mi250-operators'
    calls=0
    faulty_failures=0
    members={}
    for entry in cohort['cases']:
        cid=entry['case_id']
        assert entry['admitted']
        assert entry['definition_sha256']==bench.definition_digest(cid)
        spec=bench.CASES[cid]
        folder=root/'corpus-operators/validation'/entry['validation_run']/cid
        files,_=harness.load_task(packages,cid)
        assert set(p.name for p in (packages/cid).iterdir())==set(harness.PACKAGE_FILES)
        for name in files:
            path=packages/cid/name
            assert bench.digest(path)==cohort['package_hashes'][cid][name]
            members[f'{cid}/{name}']=path.read_bytes()
        assert bench.digest(packages/cid/'contract.json')==entry['contract_sha256']
        assert bench.digest(packages/cid/'kernel.hip')==entry['variants']['faulty']['source_sha256']
        for variant in ('healthy','faulty','restored'):
            report=json.loads((folder/f'{variant}.json').read_text())
            assert report['source_sha256']==bench.digest(folder/f'{variant}.kernel.hip')
            assert report['source_sha256']==entry['variants'][variant]['source_sha256']
            tests=report['tests']
            expected_ids=[f'{s}-{i+1:02d}' for s in ('visible','heldout') for i in range(len(spec[s]))]
            assert [t['test_id'] for t in tests]==expected_ids
            for t,cfg in zip(tests,spec['visible']+spec['heldout']):
                assert len(t['trials'])==5
                for trial in t['trials']:
                    assert all(trial['checks'][k] for k in ('output_guards','inputs_unchanged','workspace_guards'))
                    calls+=1
                    if variant=='faulty': faulty_failures+=not trial['passed']
                if variant!='faulty' or not cfg['faulty_should_fail']:
                    assert t['passed'] and t['stable']
                else:
                    assert any(not v['checks']['exact_output'] for v in t['trials'])
                    if not spec.get('intermittent'):
                        assert t['stable'] and all(not v['passed'] for v in t['trials'])
            if variant!='faulty': assert harness.passed(report,cid,'all')
    with tarfile.open(result/'tasks-mi250.tar.gz') as archive:
        packed={m.name:archive.extractfile(m).read() for m in archive.getmembers() if m.isfile()}
        assert packed==members
    legacy=root/'corpus-expanded'
    ids=[c['case_id'] for c in json.loads((legacy/'manifest.json').read_text())['cases']]
    bench.verify_definitions(legacy,ids)
    assert calls==cohort['operator_invocations']==900
    integration=json.loads((result/'integration/summary.json').read_text())
    assert [(r['case_id'],r['variant'],r['passed'],r['trials']) for r in integration['checks']]==[
        ('amd054','healthy',True,20),('amd054','faulty',False,20),('amd001','healthy',True,4)]
    report={'status':'pass','task_packages':len(cohort['cases']),'package_files':len(members),
            'selected_operator_invocations_verified':calls,'faulty_failing_invocations':faulty_failures,
            'original_definitions_unchanged':len(ids),'remote_integration':'pass',
            'archive_sha256':{p.name:bench.digest(p) for p in sorted(result.glob('*.tar.gz'))},
            'llm_evaluation_performed':False}
    bench.write_json(result/'artifact-audit.json',report)
    print(json.dumps(report,indent=2))


if __name__=='__main__': audit()
