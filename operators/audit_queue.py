#!/usr/bin/env python3
"""Audit the current operator delivery against exact sources and GPU records."""
import argparse
import json
from pathlib import Path
import sys
import tarfile

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import bench
import harness


def audit(root,result,packages):
    cohort=json.loads((result/'cohort.json').read_text())
    counts={'healthy':0,'faulty':0,'restored':0};failed=0;members={};per_case=[]
    bench.verify_definitions(root,[e['case_id'] for e in cohort['cases']])
    for entry in cohort['cases']:
        cid=entry['case_id'];spec=bench.CASES[cid]
        assert entry['admitted'] and entry['definition_sha256']==bench.definition_digest(cid)
        folder=root/'validation'/entry['validation_run']/cid
        files,_=harness.load_task(packages,cid)
        assert set(p.name for p in (packages/cid).iterdir())==set(harness.PACKAGE_FILES)
        assert harness.extract_kernel('```cpp\n'+files['kernel.hip']+'\n```')==files['kernel.hip']
        for name in files:
            path=packages/cid/name
            assert bench.digest(path)==cohort['package_hashes'][cid][name]
            members[f'{cid}/{name}']=path.read_bytes()
        assert bench.digest(packages/cid/'contract.json')==entry['contract_sha256']
        assert bench.digest(packages/cid/'kernel.hip')==entry['variants']['faulty']['source_sha256']
        case_counts={};max_physical=0;faulty_bad=0
        for variant in counts:
            report=json.loads((folder/f'{variant}.json').read_text())
            assert report['status']=='executed'
            assert report['source_sha256']==bench.digest(folder/f'{variant}.kernel.hip')==entry['variants'][variant]['source_sha256']
            assert [t['test_id'] for t in report['tests']]==[f'{s}-{i+1:02d}' for s in ('visible','heldout') for i in range(len(spec[s]))]
            invocations=0
            for t,cfg in zip(report['tests'],spec['visible']+spec['heldout']):
                assert t['params']==cfg['params'] and len(t['trials'])==5
                max_physical=max(max_physical,max(t.get('physical_input_bytes',{}).values(),default=0))
                expected_failure=variant=='faulty' and cfg['faulty_should_fail']
                allowed=set(spec.get('expected_fault_checks',[])) if expected_failure else set()
                for trial in t['trials']:
                    for name in ('output_guards','inputs_unchanged','workspace_guards'):
                        if name not in allowed:assert trial['checks'][name],(cid,variant,name)
                    invocations+=1
                    if variant=='faulty':faulty_bad+=not trial['passed']
                if not expected_failure:assert t['passed'] and t['stable'],(cid,variant,t['test_id'])
                else:
                    assert any(not v['passed'] for v in t['trials'])
                    if not spec.get('intermittent'):assert t['stable'] and all(not v['passed'] for v in t['trials'])
            if variant!='faulty':assert harness.passed(report,cid,'all')
            else:assert not harness.passed(report,cid,'all')
            case_counts[variant]=invocations;counts[variant]+=invocations
            assert invocations==entry['variants'][variant]['operator_invocations']
        failed+=faulty_bad
        per_case.append(dict(case_id=cid,tier=spec['proposed_tier'],invocations=case_counts,faulty_failures=faulty_bad,max_physical_input_bytes=max_physical))
    with tarfile.open(result/'tasks-mi250.tar.gz') as archive:
        packed={m.name:archive.extractfile(m).read() for m in archive.getmembers() if m.isfile()}
        assert packed==members
    legacy=bench.HERE/'corpus-expanded'
    ids=[c['case_id'] for c in json.loads((legacy/'manifest.json').read_text())['cases']]
    bench.verify_definitions(legacy,ids)
    assert sum(counts.values())==cohort['operator_invocations']
    report=dict(status='pass',task_packages=len(cohort['cases']),package_files=len(members),invocations=counts,
                total_invocations=sum(counts.values()),faulty_failing_invocations=failed,
                original_definitions_unchanged=len(ids),cases=per_case,
                archives={p.name:bench.digest(p) for p in sorted(result.glob('*.tar.gz'))},llm_evaluation_performed=False)
    bench.write_json(result/'artifact-audit.json',report)
    print(json.dumps({k:v for k,v in report.items() if k not in ('cases','archives')},indent=2))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',type=Path,default=bench.HERE/'corpus-queue')
    p.add_argument('--result',type=Path,default=bench.HERE/'results/queue-mi250-20261112')
    p.add_argument('--packages',type=Path,default=bench.HERE/'packages/mi250-queue')
    a=p.parse_args();audit(a.root,a.result,a.packages)
