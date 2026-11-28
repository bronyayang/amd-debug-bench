"""Read-only audit of catalog expansion; never send API requests or execute kernels.

Episode checks follow ablation.audit, with explicit per-model token budgets and
bounded transport journals. Active episodes are excluded from scored counts.
"""
import argparse
from collections import Counter
import json
from pathlib import Path

import bench
import harness
from ablation import experiment
from ablation.runner import CASES, REPEATS, install
from gateway_sweep import model_slug
from multi_model.run import RUN, OUTPUT, verify, now


def audit_episode(path, tasks, max_tokens, transport_attempts=3, gpu_slots=8):
    proposals=calls=invocations=0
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
        assert req==dict(messages=history,max_tokens=max_tokens)
        response=json.loads((d/'response.json').read_text());key=harness.fingerprint(req)
        paths=set((folder/'api-calls'/key).glob('call-*.json'));journal_paths|=paths
        records=[json.loads(p.read_text()) for p in paths]
        assert 1 <= len(records) <= transport_attempts
        assert sum(c['status']=='completed' for c in records)==1
        assert all(c['request_sha256']==key and c['status'] in ('completed','api_error') for c in records)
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
        assert 0 <= result['evaluator_slot'] < gpu_slots
        assert result['status'] != 'remote_error'
        if result['status']=='executed':
            assert result['source_sha256']==bench.digest(source)
            subsets=['visible'] if p.name=='visible.json' else ['visible','heldout']
            assert [t['test_id'] for t in result['tests']]==[f'{s}-{i+1:02d}' for s in subsets for i in range(len(CASES[cid][s]))]
            for t in result['tests']:
                assert len(t['trials'])==REPEATS
                assert t['stable']==(len({(q['passed'], q['output_sha256'], json.dumps(q['checks'],sort_keys=True)) for q in t['trials']})==1)
                assert t['passed']==all(q['passed'] for q in t['trials'])
                for q in t['trials']:
                    assert q['passed']==all(q['checks'].values())
                    assert q['checks']['exact_output']==(q['mismatch_count']==0)
                invocations+=len(t['trials'])
    return dict(proposals_audited=proposals, api_records_audited=calls,
                gpu_invocations=invocations, success=r['success'])


def audit(run):
    config, tasks = verify(run)
    if (run / 'recoveries/http-response-r1/ledger.json').exists():
        from multi_model.resume_r1 import verify as verify_recovery
        verify_recovery(run)
    jobs = json.loads((run / 'schedule.json').read_text())
    expected = {(j['condition'], model_slug(j['model']), j['case_id']): j for j in jobs}
    assert len(expected) == len(jobs)
    paths = sorted((run / 'episodes').glob('*/*/*/result.json'))
    counts, models, budgets, statuses, slots = Counter(), Counter(), Counter(), Counter(), Counter()
    evidence = {}
    skipped = []
    for path in paths:
        # result.json is written last but not atomically; an active writer can
        # briefly expose partial JSON. Skip it in this snapshot, never score it.
        try:
            json.loads(path.read_text())
        except json.JSONDecodeError:
            skipped.append(str(path.relative_to(run)))
            continue
        key = tuple(path.parent.relative_to(run / 'episodes').parts)
        assert key in expected, key
        item = expected[key]
        record = json.loads(path.read_text())
        assert record['case_id'] == item['case_id'] and record['condition'] == item['condition']
        limit = config['max_output_tokens_by_model'][item['model']]
        result = audit_episode(path, tasks, limit, config['transport_attempts'], len(config['devices']))
        counts.update({k:v for k,v in result.items() if k != 'success'})
        counts['passed'] += int(result['success'])
        models[item['model']] += 1
        budgets[str(limit)] += 1
        statuses[record['final_status']] += 1
        final = json.loads((path.parent / 'final.json').read_text())
        assert final['status'] == record['final_status']
        if 'evaluator_slot' in final:
            slots[str(final['evaluator_slot'])] += 1
        for artifact in path.parent.rglob('*'):
            if artifact.is_file():
                evidence[str(artifact.relative_to(run))] = bench.digest(artifact)
    rejected = []
    for path in sorted((run / 'episodes').glob('*/*/*/unscored.json')):
        try:
            record = json.loads(path.read_text())
        except json.JSONDecodeError:
            skipped.append(str(path.relative_to(run)))
            continue
        key = tuple(path.parent.relative_to(run / 'episodes').parts)
        assert key in expected and not (path.parent / 'result.json').exists()
        assert all(record[k] == v for k,v in expected[key].items())
        assert record['status'] == 'request_rejected'
        calls = [json.loads(p.read_text()) for p in path.parent.glob('api-calls/*/call-*.json')]
        assert any(c.get('request_rejected') and c.get('error') == record['error'] for c in calls)
        rejected.append(record)
    return dict(utc=now(), manifest_sha256=bench.digest(run / 'manifest.json'),
        episodes_audited=sum(models.values()), scheduled=len(jobs),
        unscored_request_rejections=len(rejected), partially_written_files_skipped=skipped,
        **counts, by_model=dict(models), by_output_budget=dict(budgets),
        final_statuses=dict(statuses), final_reports_by_evaluator_slot=dict(slots),
        frozen_inputs='passed', saved_requests='passed', score_recomputation='passed',
        feedback_boundary='passed', transport_budget='passed',
        audited_artifact_sha256=evidence)


if __name__ == '__main__':
    install()
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--run', type=Path, default=RUN)
    p.add_argument('--output', type=Path, default=OUTPUT / 'audit.json')
    args = p.parse_args()
    result = audit(args.run)
    bench.write_json(args.output, result)
    print(json.dumps({k:v for k,v in result.items() if k != 'audited_artifact_sha256'}))
