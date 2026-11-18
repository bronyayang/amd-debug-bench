"""Information ablations with the same task contracts and hidden-test boundary.

Adapted from the archived challenge experiment; that implementation is unchanged.
"""
import copy
from datetime import datetime, timezone
import json
from pathlib import Path
import time

import bench
import harness
from model_client import ModelError

CONDITIONS=('no_report','one_response','self_review','feedback')
SELF_REVIEW='Review your previous implementation against the operation contract. No compilation or test results are available. Return your best complete kernel.hip in exactly one fenced C++ block, even if unchanged.'
BASE='''You are repairing one AMD HIP task. Follow the supplied operation contract.
Return the complete corrected kernel.hip in exactly one fenced C++ code block.
You may briefly explain the bug before the block. Preserve the exported signatures
and GPU implementation. Do not hard-code answers, change tests, read external
files, or use a host-side reference implementation. The final submission is
checked on visible and additional hidden inputs. No browsing or other tools are
available.
Allowed includes are hip/hip_runtime.h, hip/hip_runtime_api.h, hipcub/hipcub.hpp,
stdint.h, cstdint, limits.h, climits, stddef.h, cstddef, math.h, cmath, and limits.
'''
POLICIES={
    'no_report':'Submit one proposed patch. You will receive no further feedback or opportunity to revise.',
    'one_response':'Submit one proposed patch. You will receive no further feedback or opportunity to revise.',
    'self_review':'Submit three proposed patches in sequence. After the first and second responses you will be asked to review your code without any execution or formatting feedback. Only your third submission is selected for final scoring.',
    'feedback':'You have at most three proposed patches. After each proposal you receive compiler/test or formatting feedback. The first patch passing visible tests ends repair; otherwise your third submission is selected for final scoring.',
}
TASK='Repair kernel.hip to satisfy contract.json. Final scoring includes additional inputs. Return the complete corrected kernel.hip. The evaluation policy in the system message specifies the available information and revision opportunities.\n'


def messages(files,condition):
    if condition not in CONDITIONS: raise ValueError(condition)
    supplied=dict(files, **{'TASK.md':TASK})
    names=[n for n in harness.PACKAGE_FILES if condition!='no_report' or n!='failure.json']
    diagnostic=('No initial execution report is supplied.\n' if condition=='no_report' else
                'The supplied initial failure report describes the original kernel.\n')
    return [{'role':'system','content':BASE+diagnostic+POLICIES[condition]},
            {'role':'user','content':'\n\n'.join(f'--- {name} ---\n{supplied[name]}' for name in names)}]


def saved_json(path,value):
    if path.exists():
        if json.loads(path.read_text())!=value: raise RuntimeError(f'Changed replay input: {path}')
    else: bench.write_json(path,value)


class JournalClient:
    """Replay saved responses; retain every transport error and pre-send journal."""
    def __init__(self,client,folder,retries=2,delay=5):
        self.client,self.folder,self.retries,self.delay=client,folder,retries,delay

    def complete(self,messages,max_tokens):
        key=harness.fingerprint(dict(messages=messages,max_tokens=max_tokens))
        folder=self.folder/key;folder.mkdir(parents=True,exist_ok=True)
        records=sorted(folder.glob('call-*.json'))
        errors=0
        for p in records:
            record=json.loads(p.read_text())
            if record['status']=='completed':return record['response']
            if record['status']=='inflight':
                raise ModelError('An interrupted request has unknown billing; preserve and resolve its journal before resuming.')
            errors+=1
        for index in range(errors,self.retries+1):
            path=folder/f'call-{index+1:02d}.json'
            record=dict(request_sha256=key,status='inflight',utc=datetime.now(timezone.utc).isoformat(),
                        usage=None,possibly_billed=True)
            bench.write_json(path,record);started=time.monotonic()
            try:response=self.client.complete(messages,max_tokens)
            except ModelError as e:
                record.update(status='api_error',error=str(e),seconds=time.monotonic()-started)
                bench.write_json(path,record)
                if index==self.retries:raise
                time.sleep(self.delay)
            else:
                record.update(status='completed',response=response,seconds=time.monotonic()-started)
                bench.write_json(path,record)
                return response
        raise ModelError('Recorded transport retry budget is exhausted.')


def run_episode(cid,files,condition,client,evaluate,folder,max_tokens=16384):
    if condition not in CONDITIONS:raise ValueError(condition)
    folder.mkdir(parents=True,exist_ok=True)
    if (folder/'result.json').exists():
        result=json.loads((folder/'result.json').read_text())
        if result['status']=='completed':return result
        raise RuntimeError('Recorded infrastructure error requires explicit recovery; no automatic resampling.')
    history=messages(files,condition)
    saved_json(folder/'initial_messages.json',history)
    attempts=[];last=None;first=None;started=time.monotonic()

    def score(candidate,path,split):
        if path.exists():
            report=json.loads(path.read_text())
            if report.get('status')!='remote_error':
                if report.get('source_sha256') and report['source_sha256']!=bench.digest(candidate):
                    raise RuntimeError('Saved evaluator source mismatch')
                return report
        report=evaluate(cid,candidate,path,split)
        bench.write_json(path,report)
        if report['status']=='remote_error':raise RuntimeError('GPU transport failed; saved model response retained.')
        return report

    single=condition in ('no_report','one_response')
    for i in range(1,(1 if single else 3)+1):
        attempt_dir=folder/f'attempt-{i}';attempt_dir.mkdir(exist_ok=True)
        saved_json(attempt_dir/'request.json',dict(messages=history,max_tokens=max_tokens))
        response_path=attempt_dir/'response.json'
        response=json.loads(response_path.read_text()) if response_path.exists() else client.complete(copy.deepcopy(history),max_tokens)
        saved_json(response_path,response)
        history.append(dict(role='assistant',content=response['content']))
        attempt=dict(number=i,usage=response.get('usage',{}));last=None
        try:
            source=harness.extract_kernel(response['content'])
            last=attempt_dir/'kernel.hip';last.write_text(source)
            attempt.update(status='unexecuted_proposal',source_sha256=bench.digest(last))
        except ValueError as e:
            attempt.update(status='invalid_patch',error=str(e))
        if i==1:first=last
        if condition=='feedback':
            if last is None:feedback=dict(status='invalid_patch',error=attempt['error'])
            else:
                report=score(last,attempt_dir/'visible.json','visible')
                attempt.update(status=report['status'],visible_passed=harness.passed(report,cid,'visible'))
                feedback=harness.visible_feedback(report)
            saved_json(attempt_dir/'feedback.json',feedback)
        attempts.append(attempt);bench.write_json(attempt_dir/'attempt.json',attempt)
        if condition=='feedback' and attempt.get('visible_passed'):break
        if i<3 and not single:
            text=SELF_REVIEW if condition=='self_review' else json.dumps(feedback)+'\nRevise the kernel. Return the full file.'
            history.append(dict(role='user',content=text))
    # No model calls occur below this line. Self-review never executes a candidate
    # until all three proposals have been received, including malformed proposals.
    final=dict(status='no_valid_patch')
    if last is not None:
        (folder/'final.hip').write_text(last.read_text())
        final=score(folder/'final.hip',folder/'final.json','all')
    else:bench.write_json(folder/'final.json',final)
    success=harness.passed(final,cid,'all')
    if len(attempts)==1:first_pass=success
    elif first is None:first_pass=False
    elif condition=='feedback':first_pass=False  # Otherwise visible success would have stopped the loop.
    else:
        initial=score(first,folder/'first-posthoc.json','all')
        first_pass=harness.passed(initial,cid,'all')
    result=dict(case_id=cid,condition=condition,status='completed',success=success,
        first_response_success=first_pass,regressed=first_pass and not success,
        attempts=attempts,attempt_count=len(attempts),final_status=final['status'],
        elapsed_seconds=time.monotonic()-started,
        final_source_sha256=bench.digest(last) if last else None)
    bench.write_json(folder/'result.json',result)
    return result
