#!/usr/bin/env python3
"""Recompute challenge scores and verify the complete saved feedback boundary."""
import argparse
import json
from pathlib import Path
import random

import bench
import harness
from challenge import experiment
from challenge.runner import install
from challenge.suite import definition, FREEZE, PACKAGES
from challenge.cases import CASES
from gateway_sweep import model_slug


def audit(run, remote_root=None):
    frozen=json.loads((run/'manifest.json').read_text())
    assert frozen==json.loads(FREEZE.read_text())
    assert frozen['configuration']==definition()
    configuration=frozen['configuration']
    schedule=[dict(model=m['id'],case_id=c,condition=t)
              for m in configuration['models'] for c in CASES
              for t in configuration['conditions']]
    random.Random(configuration['shuffle_seed']).shuffle(schedule)
    assert json.loads((run/'schedule.json').read_text())==schedule
    expected={(j['condition'],model_slug(j['model']),j['case_id']) for j in schedule}
    actual={tuple(p.parent.relative_to(run/'episodes').parts)
            for p in (run/'episodes').glob('*/*/*/result.json')}
    assert actual==expected, 'The complete scheduled cohort is required'
    sealed=json.loads((run/'sealed.json').read_text())
    assert sealed['completed']==sealed['scheduled']==len(expected)
    assert sealed['freeze_sha256']==bench.digest(FREEZE)
    progress=json.loads((run/'progress.json').read_text())
    assert progress['completed']==progress['scheduled']==len(expected) and not progress['errors']
    assert {(r['condition'],model_slug(r['model']),r['case_id']) for r in progress['results']}==expected
    episodes=attempts=calls=invocations=remote_reports=transport_errors=0
    guard_failures=unstable_tests=numerically_passing_unstable_tests=0
    for path in sorted((run/'episodes').glob('*/*/*/result.json')):
        folder=path.parent;r=json.loads(path.read_text());cid=r['case_id'];condition=r['condition']
        assert r['status']=='completed'
        assert folder.name==cid and folder.parent.parent.name==condition
        progress_row=next(p for p in progress['results'] if p['case_id']==cid
                          and p['condition']==condition and model_slug(p['model'])==folder.parent.name)
        assert progress_row['success']==r['success'] and progress_row['attempts']==r['attempt_count']
        files,_=harness.load_task(PACKAGES,cid)
        history=experiment.messages(files,condition)
        assert json.loads((folder/'initial_messages.json').read_text())==history
        assert r['attempt_count']==len(r['attempts'])
        if condition=='feedback':assert 1<=r['attempt_count']<=3
        else:assert r['attempt_count']==(1 if condition=='one_response' else 3)
        journal_paths=set()
        assert [a['number'] for a in r['attempts']]==list(range(1,r['attempt_count']+1))
        for a in r['attempts']:
            d=folder/f"attempt-{a['number']}"
            assert json.loads((d/'attempt.json').read_text())==a
            request=json.loads((d/'request.json').read_text())
            assert request==dict(messages=history,max_tokens=16384)
            response=json.loads((d/'response.json').read_text())
            key=harness.fingerprint(request)
            paths=set((folder/'api-calls'/key).glob('call-*.json'))
            journal_paths.update(paths)
            records=[json.loads(p.read_text()) for p in paths]
            assert sum(c['status']=='completed' for c in records)==1
            assert all(c['status'] in ('completed','api_error') for c in records)
            assert next(c['response'] for c in records if c['status']=='completed')==response
            assert all(c['request_sha256']==key for c in records)
            assert a['usage']==response.get('usage',{})
            calls+=len(records)
            history.append(dict(role='assistant',content=response['content']))
            if condition=='feedback':
                feedback=json.loads((d/'feedback.json').read_text())
                if (d/'visible.json').exists():
                    visible=json.loads((d/'visible.json').read_text())
                    assert harness.visible_feedback(visible)==feedback
                    assert harness.passed(visible,cid,'visible')==a['visible_passed']
                else:assert feedback==dict(status='invalid_patch',error=a['error'])
                if a.get('visible_passed'):assert a['number']==r['attempt_count']
            elif condition=='self_review':
                assert not (d/'feedback.json').exists() and not (d/'visible.json').exists()
            if a['number']<r['attempt_count']:
                text=experiment.SELF_REVIEW if condition=='self_review' else json.dumps(feedback)+'\nRevise the kernel. Return the full file.'
                history.append(dict(role='user',content=text))
            if (d/'kernel.hip').exists():
                assert (d/'kernel.hip').read_text()==harness.extract_kernel(response['content'])
                assert bench.digest(d/'kernel.hip')==a['source_sha256']
            else:
                try: harness.extract_kernel(response['content'])
                except ValueError as error: assert str(error)==a['error']
                else: raise AssertionError('Missing accepted source')
            attempts+=1
        assert journal_paths==set((folder/'api-calls').glob('*/call-*.json'))
        final=json.loads((folder/'final.json').read_text())
        assert harness.passed(final,cid,'all')==r['success']
        if (folder/'final.hip').exists():
            assert bench.digest(folder/'final.hip')==r['final_source_sha256']
            assert (folder/'final.hip').read_bytes()==(folder/f"attempt-{r['attempt_count']}"/'kernel.hip').read_bytes()
        else:assert not r['success'] and final['status']=='no_valid_patch'
        first_report=folder/'first-posthoc.json'
        first=(harness.passed(json.loads(first_report.read_text()),cid,'all') if first_report.exists()
               else r['success'] if r['attempt_count']==1 else False)
        assert first==r['first_response_success'] and (first and not r['success'])==r['regressed']
        for p in [folder/'final.json',folder/'first-posthoc.json',*folder.glob('attempt-*/visible.json')]:
            if not p.exists():continue
            report=json.loads(p.read_text())
            if report['status']=='no_valid_patch':continue
            candidate=(folder/'final.hip' if p.name=='final.json' else
                       folder/'attempt-1/kernel.hip' if p.name=='first-posthoc.json' else p.parent/'kernel.hip')
            transports=[json.loads(q.read_text()) for q in sorted(p.parent.glob(p.stem+'.transport-*.json'))]
            assert transports and transports[-1]==report
            transport_errors+=sum(t['status']=='remote_error' for t in transports)
            if remote_root is not None:
                relative=Path(report['remote_evidence'])
                assert not relative.is_absolute() and '..' not in relative.parts
                remote=remote_root/relative
                assert (remote/'kernel.hip').read_bytes()==candidate.read_bytes()
                assert json.loads((remote/'report.json').read_text())=={
                    k:v for k,v in report.items() if k not in ('remote_evidence','evaluator_slot')}
                remote_reports+=1
            if report['status']=='executed':
                assert report['source_sha256']==bench.digest(candidate)
                subsets=('visible',) if p.name=='visible.json' else ('visible','heldout')
                tests=[(f'{s}-{i+1:02d}',test) for s in subsets for i,test in enumerate(CASES[cid][s])]
                assert [t['test_id'] for t in report['tests']]==[name for name,_ in tests]
                for t,(_,definition_test) in zip(report['tests'],tests):
                    assert t['params']==definition_test['params']
                    assert len(t['trials'])==3
                    assert t['passed']==all(q['passed'] for q in t['trials'])
                    assert t['stable']==(len({q['output_sha256'] for q in t['trials']})==1)
                    unstable_tests+=not t['stable']
                    numerically_passing_unstable_tests+=t['passed'] and not t['stable']
                    for q in t['trials']:
                        assert q['passed']==all(q['checks'].values())
                        assert q['checks']['exact_output']==(q['mismatch_count']==0)
                        assert q['checks']['exact_output']==all(o['passed'] for o in q['outputs'])
                        guard_failures+=not all(q['checks'][k] for k in
                            ('output_guards','inputs_unchanged','workspace_guards'))
                    invocations+=len(t['trials'])
        episodes+=1
    return dict(episodes_audited=episodes,scheduled=len(expected),attempts_audited=attempts,
                api_records_audited=calls,recorded_operator_invocations=invocations,
                gpu_transport_errors=transport_errors,remote_reports_verified=remote_reports,
                guard_failure_trials=guard_failures,unstable_tests=unstable_tests,
                numerically_passing_unstable_tests=numerically_passing_unstable_tests,
                score_recomputation='passed',feedback_boundary='passed',source_package_provenance='passed',
                complete_schedule_and_seal='passed')


if __name__=='__main__':
    install()
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--run',type=Path,default=Path('runs/challenge-mi250-20261113'))
    p.add_argument('--output',type=Path,default=Path('results/challenge-mi250-20261113/evaluation/audit.json'))
    p.add_argument('--remote-root',type=Path,help='Extracted final GPU evidence, for source/report agreement')
    a=p.parse_args();result=audit(a.run,a.remote_root);bench.write_json(a.output,result);print(json.dumps(result))
