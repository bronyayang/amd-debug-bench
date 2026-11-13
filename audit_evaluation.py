#!/usr/bin/env python3
"""Recompute saved scores and verify prompt/source provenance without rerunning GPUs."""
import argparse
import json
from pathlib import Path

import bench
import harness
from evaluate_suite import load_frozen_tasks


def audit(run):
    manifest=json.loads((run/'manifest.json').read_text())
    tasks=load_frozen_tasks()
    note=(run/'amd_reference.md').read_text()
    assert bench.digest(run/'amd_reference.md')==manifest['reference_sha256']
    for cid, files in tasks.items():
        assert harness.fingerprint(files)==manifest['package_sha256'][cid]
        assert bench.definition_digest(cid)==manifest['definition_sha256'][cid]
    episodes=attempts=executions=calls=0
    for path in sorted((run/'episodes').glob('*/*/*/result.json')):
        episodes+=1
        result=json.loads(path.read_text())
        cid=result['case_id']
        condition=result['condition']
        initial=json.loads((path.parent/'initial_messages.json').read_text())
        assert initial==harness.task_messages(tasks[cid],note if condition=='reference' else None,3)
        assert result['attempt_count']==len(result['attempts'])<=3
        previous=[]
        fingerprints=set()
        for attempt in result['attempts']:
            attempts+=1
            folder=path.parent/f'attempt-{attempt["number"]}'
            request=json.loads((folder/'request.json').read_text())
            assert request['max_tokens']==16384
            assert request['messages'][:len(initial)]==initial
            if previous:
                assert request['messages'][:len(previous)]==previous
            previous=request['messages']
            fingerprints.add(harness.fingerprint(request))
            if attempt.get('source_sha256'):
                assert bench.digest(folder/'kernel.hip')==attempt['source_sha256']
            if (folder/'visible.json').exists():
                visible=json.loads((folder/'visible.json').read_text())
                if attempt.get('visible_passed') is not None:
                    assert attempt['visible_passed']==harness.passed(visible,cid,'visible')
                assert all(t['test_id'].startswith('visible-') for t in visible.get('tests',[]))
                if visible.get('status')=='executed':
                    assert visible['source_sha256']==attempt['source_sha256']
                    executions+=sum(len(t['trials']) for t in visible['tests'])
            if attempt.get('visible_passed'):
                assert attempt['number']==len(result['attempts'])
        for call in (path.parent/'api-calls').glob('call-*.json'):
            calls+=1
            assert json.loads(call.read_text())['request_sha256'] in fingerprints
        final_path=path.parent/'final.json'
        final=json.loads(final_path.read_text()) if final_path.exists() else {}
        if result['status']=='completed':
            assert result['success']==harness.passed(final,cid,'all')
        if result.get('final_source_sha256'):
            assert bench.digest(path.parent/'final.hip')==result['final_source_sha256']
        if final.get('status')=='executed':
            assert final['source_sha256']==result['final_source_sha256']
            executions+=sum(len(t['trials']) for t in final['tests'])
    value={'episodes_audited':episodes,'attempts_audited':attempts,'api_calls_audited':calls,
           'recorded_gpu_test_invocations':executions,'scheduled_episodes':432,
           'score_recomputation':'passed','prompt_and_source_provenance':'passed',
           'scope':'Read-only artifact checks; finite GPU tests do not prove general correctness.'}
    return value


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--run',type=Path,required=True)
    p.add_argument('--output',type=Path,required=True)
    a=p.parse_args()
    result=audit(a.run)
    bench.write_json(a.output,result)
    print(json.dumps(result))
