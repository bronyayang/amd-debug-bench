"""Read saved responses, audit selection and freeze deterministic extraction inputs."""
import csv
import json
import hashlib
import subprocess
from collections import Counter
from pathlib import Path

import bench
import harness
from ablation.runner import CASES, install
from ablation.experiment import SELF_REVIEW
from multi_model.analyze_course import interface_detail
from lenient_rescore.rules import rule_a, rule_b, classify_b

ROOT=bench.HERE
OUT=ROOT/'results/lenient-rescore-20261130'
TABLE=ROOT/'results/course-mi250-20261127/analysis/episodes.csv'
ERROR='Return exactly one fenced C++ block containing the full kernel.'
LABELS={'multiple_cpp_blocks':'A','no_complete_cpp_block':'B'}
POLICIES=['no_report','one_response','self_review','feedback']
MODELS=['Claude-Sonnet-5-5','gpt-5.5','Kimi-K3.1-Pro','GPT-oss-20B','gemini-3.8-flash','DeepSeek-V4-Pro','Claude-Haiku-4-5']
EXPECTED=[[81,80,81,81],[80,81,80,81],[80,81,81,81],[59,65,66,74],[36,58,67,75],[47,47,61,78],[44,30,50,66]]


def read(p):return json.loads(p.read_text())
def write(p,v):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,indent=2)+'\n')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    install()
    assert not OUT.exists(), 'Output already exists; do not overwrite prepared inputs'
    rows=list(csv.DictReader(TABLE.open()))
    assert len(rows)==2268 and len({(r['model'],r['condition'],r['case_id']) for r in rows})==2268
    for model,expected in zip(MODELS,EXPECTED):
        for policy,n in zip(POLICIES,expected):
            cell=[r for r in rows if r['model']==model and r['condition']==policy]
            assert len(cell)==81 and sum(r['success']=='True' for r in cell)==n,(model,policy)
    audit={'original_table_sha256':sha(TABLE),'original_scores':dict(zip(MODELS,EXPECTED))}
    provenance={str(TABLE.relative_to(ROOT)):sha(TABLE)}
    def track(p):provenance[str(p.relative_to(ROOT))]=sha(p)
    for run in ['runs/ablation-mi250-20261118','runs/course-mi250-20261127']:
        path=ROOT/run/'manifest.json';track(path);config=read(path)['configuration']
        assert config['execution_repeats']==3
        for p,h in config['source_sha256'].items():assert sha(ROOT/p)==h,p
        for cid,h in config['definition_sha256'].items():assert bench.definition_digest(cid)==h,cid
        audit[run]={'source_hashes_verified':len(config['source_sha256']),'definitions_verified':len(config['definition_sha256'])}
    sets={s:[r for r in rows if LABELS.get(r['interface_detail'])==s] for s in ['A','B']}
    expected=[(131,65,[45,54,24,8],{'Claude-Haiku-4-5':71,'DeepSeek-V4-Pro':45,'gemini-3.8-flash':11,'GPT-oss-20B':4}),
              (36,28,[24,8,4,0],{'gemini-3.8-flash':34,'GPT-oss-20B':1,'Kimi-K3.1-Pro':1})]
    for s,(n,t,pol,dep) in zip(['A','B'],expected):
        rs=sets[s];assert len(rs)==n and len({r['case_id'] for r in rs})==t
        assert [sum(r['condition']==p for r in rs) for p in POLICIES]==pol
        assert Counter(r['model'] for r in rs)==dep
        audit[s]=dict(episodes=n,tasks=t,by_policy=dict(zip(POLICIES,pol)),by_deployment=dep)
    assert Counter(r['final_finish_reason'] for r in sets['B'])=={'length':22,'content_filter':13,'stop':1}
    records=[];self_review_verified=0
    for row in rows:
        folder=ROOT/row['evidence'];r=read(folder/'result.json');track(folder/'result.json')
        count=int(row['proposals']);assert r['attempt_count']==count
        assert count==({'no_report':1,'one_response':1,'self_review':3}.get(row['condition'],count))
        final=read(folder/'final.json');track(folder/'final.json')
        assert harness.passed(final,row['case_id'],'all')==(row['success']=='True')
        history=read(folder/'initial_messages.json')
        for i in range(1,count+1):
            a=folder/f'attempt-{i}';response=read(a/'response.json');attempt=read(a/'attempt.json')
            if row['condition']=='self_review':
                assert read(a/'request.json')['messages']==history
                assert not (a/'feedback.json').exists() and not (a/'visible.json').exists()
                track(a/'request.json')
                history.append(dict(role='assistant',content=response['content']))
                if i<3:history.append(dict(role='user',content=SELF_REVIEW))
                self_review_verified+=1
            detail=interface_detail(response)
            if detail not in LABELS:continue
            selected=i==count
            if selected:assert row['interface_detail']==detail and final['status']=='no_valid_patch'
            assert attempt['status']=='invalid_patch' and attempt['error']==ERROR
            try:harness.extract_kernel(response['content'])
            except ValueError as exc:assert str(exc)==ERROR
            else:raise AssertionError('Original extractor unexpectedly accepted response')
            for p in [a/'response.json',a/'attempt.json',a/'request.json']:track(p)
            s=LABELS[detail]
            # Classification is deliberately performed before extraction.
            classification=classify_b(response['content']) if s=='B' else {}
            parsed=(rule_a if s=='A' else rule_b)(response['content'])
            uid=f"{row['condition']}/{folder.parent.name}/{row['case_id']}/proposal-{i}"
            entry=dict(uid=uid,cohort='selected' if selected else 'nonselected',deployment=row['model'],policy=row['condition'],
                       task_id=row['case_id'],implementation_group=row['group'],proposal_index=i,set=s,
                       set_b_cause=classification.get('cause',''),classification=classification,
                       finish_reason=response.get('finish_reason'),response_characters=len(response['content']),
                       completion_tokens=response.get('usage',{}).get('completion_tokens'),evidence=row['evidence'],
                       response_sha256=sha(a/'response.json'),**parsed)
            records.append(entry)
    assert Counter(e['set'] for e in records if e['cohort']=='selected')=={'A':131,'B':36}
    assert self_review_verified==567*3
    audit['self_review_prompts']=dict(proposals_verified=self_review_verified,follow_up=SELF_REVIEW,execution_or_format_feedback=False)
    audit['selected_original_rejections_replayed']=167
    audit['set_b_finish_reasons']={'length':22,'content_filter':13,'stop':1}
    controls=[]
    for cid in ['amd001','amd059','ch001']:
        row=next(r for r in rows if r['model']=='Claude-Sonnet-5-5' and r['condition']=='no_report' and r['case_id']==cid)
        p=ROOT/row['evidence'];source=p/'final.hip'
        assert harness.passed(read(p/'final.json'),cid,'all') and sha(source)==row['source_sha256']
        assert source.read_text()==harness.extract_kernel(read(p/'attempt-1/response.json')['content'])
        track(source)
        controls.append(dict(task_id=cid,implementation_group=row['group'],source_sha256=sha(source),source=source.read_text(),evidence=row['evidence']))
    OUT.mkdir(parents=True)
    for entry in records:
        for c in entry['candidates']:
            if c['role'] in ['primary','sensitivity']:
                path=Path('sources')/entry['cohort']/entry['uid']/f"candidate-{c['candidate_index']}.hip"
                (OUT/path).parent.mkdir(parents=True,exist_ok=True)
                (OUT/path).write_text(c['source']);c['source_path']=str(path)
    for c in controls:
        path=Path('sources/controls')/(c['task_id']+'.hip');(OUT/path).parent.mkdir(parents=True,exist_ok=True)
        (OUT/path).write_text(c.pop('source'));c['source_path']=str(path)
    write(OUT/'extractions.json',records);write(OUT/'controls.json',controls)
    write(OUT/'pre_gpu_audit.json',audit);write(OUT/'input_provenance.json',provenance)
    (OUT/'original_episodes.csv').write_bytes(TABLE.read_bytes())
    print(json.dumps(dict(audit='passed',selected=167,nonselected=sum(e['cohort']=='nonselected' for e in records),
        selected_valid=sum(e['valid_count']>0 for e in records if e['cohort']=='selected'),
        B_causes=dict(Counter(e['set_b_cause'] for e in records if e['set']=='B' and e['cohort']=='selected')))))

if __name__=='__main__':main()
