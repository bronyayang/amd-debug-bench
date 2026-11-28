"""Audit frozen inputs, saved requests, feedback boundaries, and numerical scores."""
import argparse
import json
from pathlib import Path

import bench
import harness
from ablation import experiment
from ablation.runner import CASES, install, REPEATS
from ablation.suite import configuration, load_tasks, schedule
from gateway_sweep import model_slug


def audit(run,require_complete=False):
    frozen=json.loads((run/'manifest.json').read_text());config=frozen['configuration']
    tasks=load_tasks()
    assert config==configuration(tasks,config['evaluator_commands'])
    jobs=json.loads((run/'schedule.json').read_text());assert jobs==schedule(config['models'])
    expected={(j['condition'],model_slug(j['model']),j['case_id']) for j in jobs}
    actual={tuple(p.parent.relative_to(run/'episodes').parts) for p in (run/'episodes').glob('*/*/*/result.json')}
    assert actual<=expected
    amendment=run/'recoveries/qwen-streaming-r1/ledger.json'
    if amendment.exists():
        ledger=json.loads(amendment.read_text())
        assert ledger['original_manifest_sha256']==bench.digest(run/'manifest.json')
        assert ledger['adapter_sha256']==bench.digest(bench.HERE/'ablation/recover.py')
        for item in ledger['preserved_completed_episodes']:
            assert bench.digest(run/item['path'])==item['sha256']
        for item in ledger['prior_call_records']:
            assert bench.digest(amendment.parent/item['path'])==item['sha256']
    independent_queues=run/'recoveries/independent-queues-r2/ledger.json'
    if independent_queues.exists():
        from ablation.resume import verify
        verify(run)
    replacement=run/'recoveries/replacement-evaluator-r3/ledger.json'
    if replacement.exists():
        from ablation.resume_r3 import verify
        verify(run)
    continuation=run/'recoveries/qwen-transport-r4/ledger.json'
    if continuation.exists():
        from ablation.resume_r4 import verify
        verify(run)
    if require_complete:
        assert actual==expected
        sealed=json.loads((run/'sealed.json').read_text())
        assert sealed['completed']==sealed['scheduled']==len(expected)
        assert sealed['manifest_sha256']==bench.digest(run/'manifest.json')
    proposals=calls=invocations=0
    for path in sorted((run/'episodes').glob('*/*/*/result.json')):
        r=json.loads(path.read_text());folder=path.parent;cid=r['case_id'];condition=r['condition']
        assert r['status']=='completed'
        history=experiment.messages(tasks[cid],condition)
        assert json.loads((folder/'initial_messages.json').read_text())==history
        count=r['attempt_count'];assert count==len(r['attempts'])
        assert count in ([1,2,3] if condition=='feedback' else [3] if condition=='self_review' else [1])
        journal_paths=set()
        for i,a in enumerate(r['attempts'],1):
            d=folder/f'attempt-{i}';assert a['number']==i
            assert json.loads((d/'attempt.json').read_text())==a
            req=json.loads((d/'request.json').read_text())
            assert req==dict(messages=history,max_tokens=config['max_output_tokens'])
            response=json.loads((d/'response.json').read_text());key=harness.fingerprint(req)
            paths=set((folder/'api-calls'/key).glob('call-*.json'));journal_paths|=paths
            records=[json.loads(p.read_text()) for p in paths]
            assert sum(c['status']=='completed' for c in records)==1
            assert all(c['request_sha256']==key and c['status'] in ('completed','api_error','interrupted_unknown') for c in records)
            assert next(c['response'] for c in records if c['status']=='completed')==response
            assert a['usage']==response.get('usage',{})
            if (d/'kernel.hip').exists():
                assert (d/'kernel.hip').read_text()==harness.extract_kernel(response['content'])
                assert bench.digest(d/'kernel.hip')==a['source_sha256']
            else:
                try:harness.extract_kernel(response['content'])
                except ValueError as exc:assert str(exc)==a['error']
                else:raise AssertionError('Missing accepted patch')
            history.append(dict(role='assistant',content=response['content']))
            if condition=='feedback':
                feedback=json.loads((d/'feedback.json').read_text())
                if (d/'visible.json').exists():
                    visible=json.loads((d/'visible.json').read_text())
                    assert feedback==harness.visible_feedback(visible)
                    assert a['visible_passed']==harness.passed(visible,cid,'visible')
                else:assert feedback==dict(status='invalid_patch',error=a['error'])
                if a.get('visible_passed'):assert i==count
            else:assert not (d/'feedback.json').exists() and not (d/'visible.json').exists()
            if i<count:
                msg=experiment.SELF_REVIEW if condition=='self_review' else json.dumps(feedback)+'\nRevise the kernel. Return the full file.'
                history.append(dict(role='user',content=msg))
            proposals+=1;calls+=len(records)
        assert journal_paths==set((folder/'api-calls').glob('*/call-*.json'))
        final=json.loads((folder/'final.json').read_text())
        assert r['success']==harness.passed(final,cid,'all')
        if (folder/'final.hip').exists():
            assert bench.digest(folder/'final.hip')==r['final_source_sha256']
            assert (folder/'final.hip').read_bytes()==(folder/f'attempt-{count}'/'kernel.hip').read_bytes()
        else:assert final['status']=='no_valid_patch' and not r['success']
        firstpath=folder/'first-posthoc.json'
        first=harness.passed(json.loads(firstpath.read_text()),cid,'all') if firstpath.exists() else r['success'] if count==1 else False
        assert r['first_response_success']==first and r['regressed']==(first and not r['success'])
        reports=[folder/'final.json',folder/'first-posthoc.json',*folder.glob('attempt-*/visible.json')]
        for p in reports:
            if not p.exists():continue
            result=json.loads(p.read_text())
            if result['status']=='no_valid_patch':continue
            source=folder/'final.hip' if p.name=='final.json' else folder/'attempt-1/kernel.hip' if p.name=='first-posthoc.json' else p.parent/'kernel.hip'
            transports=[json.loads(t.read_text()) for t in sorted(p.parent.glob(p.stem+'.transport-*.json'),
                key=lambda t:int(t.stem.rsplit('-',1)[1]))]
            assert transports and transports[-1]==result
            if result['status']=='executed':
                assert result['source_sha256']==bench.digest(source)
                subsets=['visible'] if p.name=='visible.json' else ['visible','heldout']
                assert [t['test_id'] for t in result['tests']]==[f'{s}-{i+1:02d}' for s in subsets for i in range(len(CASES[cid][s]))]
                for t in result['tests']:
                    assert len(t['trials'])==REPEATS
                    assert t['passed']==all(q['passed'] for q in t['trials'])
                    for q in t['trials']:
                        assert q['passed']==all(q['checks'].values())
                        assert q['checks']['exact_output']==(q['mismatch_count']==0)
                    invocations+=len(t['trials'])
    return dict(episodes_audited=len(actual),scheduled=len(expected),complete=len(actual)==len(expected),
        proposals_audited=proposals,api_records_audited=calls,gpu_invocations=invocations,
        frozen_inputs='passed',score_recomputation='passed',feedback_boundary='passed',
        transport_amendment_preservation='passed' if amendment.exists() else 'not applicable',
        independent_queue_recovery_preservation='passed' if independent_queues.exists() else 'not applicable',
        replacement_evaluator_preservation='passed' if replacement.exists() else 'not applicable',
        qwen_continuation_preservation='passed' if continuation.exists() else 'not applicable')


if __name__=='__main__':
    install();p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--run',type=Path,default=Path('runs/ablation-mi250-20261118'))
    p.add_argument('--output',type=Path,default=Path('results/ablation-mi250-20261118/audit.json'))
    p.add_argument('--require-complete',action='store_true');a=p.parse_args()
    result=audit(a.run,a.require_complete);bench.write_json(a.output,result);print(json.dumps(result))
