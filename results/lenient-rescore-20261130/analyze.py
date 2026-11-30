"""Descriptive analysis of new rescoring evidence; never modifies original results."""
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path
import subprocess
import sys
ROOT=Path('/home/shijyang/amd-kernel-debug-bench');sys.path.insert(0,str(ROOT))
from lenient_rescore.prepare import OUT,MODELS,POLICIES,EXPECTED
from lenient_rescore.score import outcome
from ablation.runner import install
import harness
install()

def read(p):return json.loads(p.read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def csvout(name,rows):
 with (OUT/name).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def table(headers,rows):return '\n'.join(['| '+' | '.join(map(str,headers))+' |','|'+'|'.join('---' for _ in headers)+'|',*['| '+' | '.join(map(str,r))+' |' for r in rows]])
def rate(n,d=567):return f'{n} ({100*n/d:.1f}%)'

frozen=read(OUT/'freeze.json');col=OUT/'collected/rescore-input'
for p,h in frozen['scoring_sha256'].items():assert sha(ROOT/p)==h,p
for p,h in frozen['input_sha256'].items():assert sha(OUT/p)==h,p
for p,h in read(OUT/'input_provenance.json').items():assert sha(ROOT/p)==h,p
assert read(col/'controls_passed.json')['passed']==3
for phase,n in [('selected',189),('nonselected',202)]:
 assert read(col/(phase+'_finished.json'))['sources']==n
assert read(OUT/'released.json')['verified_absent']
assert read(OUT/'post-run-remote-integrity.json')['sha256_checks']=='passed'
entries=read(OUT/'extractions.json');allrows=[];candidates=[];controls=[]
for c in read(OUT/'controls.json'):
 p=col/'scored/controls'/c['task_id'];r=read(p/'report.json');assert harness.passed(r,c['task_id'],'all')
 controls.append([c['task_id'],c['implementation_group'],'pass',sum(len(t['trials']) for t in r['tests'])])
for e in entries:
 common=dict(deployment=e['deployment'],policy=e['policy'],task_id=e['task_id'],implementation_group=e['implementation_group'],
  proposal_index=e['proposal_index'],set=e['set'],set_b_cause=e['set_b_cause'],finish_reason=e['finish_reason'],
  response_characters=e['response_characters'],completion_tokens=e['completion_tokens'],
  brace_balance=e['classification'].get('brace_balance'),ends_mid_function_heuristic=e['classification'].get('ends_mid_function_heuristic'),
  number_of_candidates=e['candidates_count'],number_passing_source_checks=e['valid_count'],chosen_candidate_index=e['chosen_candidate_index'],
  cohort=e['cohort'],uid=e['uid'],evidence=e['evidence'])
 for c in e['candidates']:
  candidates.append(dict(**common,candidate_index=c['candidate_index'],valid=c['valid'],role=c['role'],unclosed=c['unclosed'],label=c['label'],
   source_sha256=c.get('source_sha256',''),failed_checks=';'.join(c.get('failed_checks',[])),reason=c.get('rejection','')))
  if c['role'] not in ['primary','sensitivity']:continue
  p=col/'scored'/e['cohort']/e['uid']/f"candidate-{c['candidate_index']}"
  result=read(p/'result.json');report=read(p/'report.json')
  assert result['source_sha256']==c['source_sha256']==sha(OUT/c['source_path'])
  assert result['report_sha256']==sha(p/'report.json') and result['frozen_commit']==frozen['commit']
  assert result['outcome']==outcome(report,e['task_id'])
  checks=Counter(k for t in report.get('tests',[]) for q in t['trials'] for k,v in q['checks'].items() if not v)
  allrows.append(dict(**common,candidate_index=c['candidate_index'],unclosed=c['unclosed'],role=c['role'],outcome=result['outcome'],
   source_sha256=c['source_sha256'],source_path=c['source_path'],report_path=str((p/'report.json').relative_to(OUT)),
   failed_checks=json.dumps(dict(checks),sort_keys=True),reason=report.get('stderr_tail',''),gpu=result['gpu']))
 if e['valid_count']==0:
  allrows.append(dict(**common,candidate_index=None,unclosed=any(c['unclosed'] for c in e['candidates']),role='primary',outcome='no_valid_block',
   source_sha256='',source_path='',report_path='',failed_checks='',reason=json.dumps([dict(candidate_index=c['candidate_index'],failed_checks=c.get('failed_checks',[]),reason=c.get('rejection','')) for c in e['candidates']]),gpu=None))
selected=[r for r in allrows if r['cohort']=='selected'];optional=[r for r in allrows if r['cohort']=='nonselected']
primary=[r for r in selected if r['role']=='primary'];op=[r for r in optional if r['role']=='primary']
assert len(primary)==167 and len(op)==178
assert len({r['uid'] for r in primary})==167 and len({r['uid'] for r in op})==178
assert sum(r['role']=='sensitivity' for r in selected)==65
assert sum(bool(r['source_sha256']) for r in selected)==189
assert sum(bool(r['source_sha256']) for r in optional)==202
csvout('episodes.csv',selected);csvout('nonselected_episodes.csv',optional);csvout('candidate_checks.csv',candidates)
bclass=[{k:e.get(k) for k in ['deployment','policy','task_id','proposal_index','set_b_cause','finish_reason','response_characters','completion_tokens']}|
 {k:e['classification'].get(k) for k in ['brace_balance','ends_mid_function_heuristic','heuristic_note','description']}
 for e in entries if e['cohort']=='selected' and e['set']=='B']
csvout('set_b_classification.csv',bclass)

OUTCOMES=['pass','visible_pass_hidden_fail','numerical_fail_visible','runtime_error','compile_error','no_valid_block']
def summary_rows(rs):
 return [dict(set=s,deployment=m,policy=p,rejected=len(cell),valid_candidate=sum(r['number_passing_source_checks']>0 for r in cell),
              **{o:sum(r['outcome']==o for r in cell) for o in OUTCOMES})
         for s in ['A','B'] for m in MODELS for p in POLICIES
         if (cell:=[r for r in rs if r['set']==s and r['deployment']==m and r['policy']==p])]
summ=summary_rows(primary);csvout('selected_summary.csv',summ);csvout('nonselected_summary.csv',summary_rows(op))
adjusted=[]
for m,old in [*zip(MODELS,EXPECTED),('Pooled',[427,442,486,536])]:
 for p,n in zip(POLICIES[:3],old[:3]):
  cell=[r for r in primary if r['policy']==p and (m=='Pooled' or r['deployment']==m)]
  a=sum(r['outcome']=='pass' and r['set']=='A' for r in cell);b=sum(r['outcome']=='pass' and r['set']=='B' for r in cell)
  d=567 if m=='Pooled' else 81
  assert 0<=n<=n+a<=n+a+b<=d
  adjusted.append(dict(deployment=m,policy=p,denominator=d,original=n,set_a_only=n+a,sets_a_b=n+a+b,added_a=a,added_b=b))
csvout('adjusted_scores.csv',adjusted)

sens=[]
for e in entries:
 if not e['differing_valid_candidates']:continue
 rs=[r for r in allrows if r['uid']==e['uid'] and r['cohort']==e['cohort']]
 assert len(rs)==e['valid_count']
 pr=next(r for r in rs if r['role']=='primary')
 sens.append(dict(cohort=e['cohort'],deployment=e['deployment'],policy=e['policy'],task_id=e['task_id'],proposal_index=e['proposal_index'],uid=e['uid'],
                  candidates=e['valid_count'],primary_outcome=pr['outcome'],outcomes=json.dumps({r['candidate_index']:r['outcome'] for r in rs},sort_keys=True),
                  outcome_changed=len({r['outcome'] for r in rs})>1,pass_changed=len({r['outcome']=='pass' for r in rs})>1,
                  primary_failed_alternative_pass=pr['outcome']!='pass' and any(r['outcome']=='pass' for r in rs)))
csvout('sensitivity.csv',sens)
first=[r for r in primary+op if r['proposal_index']==1]
first_counts=[dict(policy=p,set=s,rejected=len(cell),valid=sum(r['number_passing_source_checks']>0 for r in cell),**dict(Counter(r['outcome'] for r in cell)))
              for p in POLICIES for s in ['A','B'] if (cell:=[r for r in first if r['policy']==p and r['set']==s])]
# Keep a rectangular CSV.
first_counts=[{k:r.get(k,0) for k in ['policy','set','rejected','valid',*OUTCOMES]} for r in first_counts]
csvout('first_proposals.csv',first_counts)

lines=['# WaveFix: frozen lenient-extraction rescoring','',
 'The original seven-deployment scores and paper are unchanged. No model calls were made, and no extracted implementation was completed or repaired. These are descriptive post-hoc results from saved responses.',
 '', '## Frozen protocol and provenance','',f"Local branch: `lenient-rescore-20261130`. Rules/scoring commit: `{frozen['commit']}`. This commit preceded all GPU source executions. Rules, original scoring sources, task definitions, and prepared extraction inputs passed SHA-256 checks before scoring and during this analysis. Results are uncommitted and nothing was pushed.",
 '', 'The exact committed protocol and extraction implementation are reproduced at the end of this report. `freeze.json` contains their hashes, `input_provenance.json` hashes the original evidence, and `extractions.json` records every candidate before GPU execution. `candidate_checks.csv` records source-check rejections. Whitespace stripping means boundary whitespace only; internal whitespace is retained for candidate identity.',
 '', '## Sanity checks','',
 '- Original table: 2,268 unique episodes; all 28 deployment/policy score cells reproduced. Pooled original successes: 427, 442, 486, 536.',
 '- Set A: 131 episodes / 65 tasks; policies 45, 54, 24, 8; deployments Haiku 71, DeepSeek 45, Gemini 11, GPT-oss 4.',
 '- Set B: 36 episodes / 28 tasks; policies 24, 8, 4, 0; deployments Gemini 34, GPT-oss 1, Kimi 1; finish reasons length 22, content_filter 13, stop 1.',
 '- All 167 selected proposals replay the original exact extraction error, selected `attempt.json` records `invalid_patch`, and `final.json` records `no_valid_patch`. Single-response policies select proposal 1, self-review proposal 3, and feedback the last proposal.',
 '- All task definition and scoring-source hashes match both frozen evaluation manifests. All 1,701 self-review proposal histories match the saved prompts, with no compilation/test or extraction-error feedback.',
 '',table(['Control task','Implementation group','Original → rescored','Test invocations'],[[r[0],r[1],'pass → '+r[2],r[3]] for r in controls]),
 '', 'Hardware and environment: MI250 (`gfx90a`) on c14-08; original ROCm/PyTorch/compiler and all recorded HIP header hashes verified. See `environment.json`, `launch-host.json`, and image-restoration evidence. The unchanged `ablation.runner.run_isolated` runs all visible and heldout configurations with three trials, original tolerances/guards, 90-second compile and 150-second worker limits. Pass is exactly `harness.passed(report, case_id, "all")`. Visible checker failures (including integrity/stability failures) use the requested `numerical_fail_visible` label, with detailed failed checks retained. No selected or non-selected candidate failure was retried. The earlier infrastructure-failed control was preserved and rerun only after the user authorized temporary-storage cleanup, before any candidate scoring.',
 '', '## Set B classification before extraction','']
ct=Counter((r['set_b_cause'],r['finish_reason']) for r in primary if r['set']=='B')
lines+=[table(['Primary cause','length','content_filter','stop','Total'],[[c,*[ct[c,f] for f in ['length','content_filter','stop']],sum(ct[c,f] for f in ['length','content_filter','stop'])] for c in ['unclosed_fence','unrecognized_label','no_fence','other']]),
 '', '`set_b_classification.csv` records response characters, reported completion tokens, and a brace-balance heuristic for every response. Positive brace balance after the last opener suggests an unfinished scope, not necessarily an unfinished function. A lone bare fence is treated as an opener; missing preceding code is never reconstructed. Cause describes the saved response structure; finish reason is recorded independently.',
 '', '## Selected-proposal outcomes','', 'Tables count each episode once, using the predeclared primary candidate. Alternative candidate outcomes appear only in sensitivity analysis. Cells absent from a table have zero rejected episodes; all other deployments/policies remain in the original-score denominator.','']
for s in ['A','B']:
 lines += [f'### Set {s}','',table(['Deployment','Policy','Rejected','Valid','Pass','Visible pass / hidden fail','Visible fail','Runtime','Compile','No valid block'],
 [[r['deployment'],r['policy'],r['rejected'],r['valid_candidate'],*[r[o] for o in OUTCOMES]] for r in summ if r['set']==s]),'']
lines+=['## Policy interpretation and adjusted selected success','',
 'No report and one response each generate one proposal; their lenient results are valid selected-score counterfactuals. Self-review selects the third proposal and receives only the following fixed review request:','',
 '> Review your previous implementation against the operation contract. No compilation or test results are available. Return your best complete kernel.hip in exactly one fenced C++ block, even if unchanged.','',
 'The saved self-review prompts and runner confirm that no extraction error or GPU result enters subsequent prompts. Under a lenient parser the saved response sequence would therefore be identical, so the selected third-proposal result is a valid counterfactual. Feedback does receive extraction errors; accepting an earlier proposal could change execution, feedback, stopping, and later responses. The eight feedback last-proposal rescoring results are **not counterfactuals**, and are excluded from all adjusted scores.','']
for key,title in [('set_a_only','Set A only'),('sets_a_b','Sets A and B')]:
 lines += [f'### {title}','',table(['Deployment','No report: old → new','One response: old → new','Self-review: old → new'],
 [[m,*[f"{rate(r['original'],r['denominator'])} → {rate(r[key],r['denominator'])}" for p in POLICIES[:3] for r in adjusted if r['deployment']==m and r['policy']==p]] for m in [*MODELS,'Pooled']]),'']
lines+=['### Feedback remains unchanged','',table(['Deployment','Original and retained success','Rejected selected responses','Last-proposal lenient passes (not counterfactual)'],
 [[m,rate(old[3],81),sum(r['deployment']==m and r['policy']=='feedback' for r in primary),sum(r['deployment']==m and r['policy']=='feedback' and r['outcome']=='pass' for r in primary)] for m,old in zip(MODELS,EXPECTED)]+[['Pooled',rate(536),8,sum(r['policy']=='feedback' and r['outcome']=='pass' for r in primary)]]),'',
 '## Candidate-choice sensitivity','']
for phase in ['selected','nonselected']:
 ss=[r for r in sens if r['cohort']==phase]
 lines += [f"For {phase} proposals, {len(ss)} responses have several differing valid candidates. Candidate choice changes the outcome category in {sum(r['outcome_changed'] for r in ss)} responses and pass/fail in {sum(r['pass_changed'] for r in ss)}. In {sum(r['primary_failed_alternative_pass'] for r in ss)} responses the last valid candidate fails while another passes. The primary rule is retained for every score; no best-candidate selection is used.",'']
lines+=['`sensitivity.csv` lists all such responses and each candidate outcome. Primary candidate selection was fixed before GPU execution; alternatives never enter adjusted rates.','',
 '## Optional non-selected-proposal extension','',
 'After the required selected phase completed cleanly, the same frozen rules scored every non-selected proposal rejected for multiple recognized blocks or no complete recognized block: 178 proposals (147 A, 31 B). The selected and non-selected CSVs are separate; non-selected outcomes do not change selected scores. Empty responses classified as `empty` by the original analyzer are outside these two rejection classes.','',
 table(['Policy','Set','Non-selected rejected','Valid candidate','Pass'],[[p,s,len(cell),sum(r['number_passing_source_checks']>0 for r in cell),sum(r['outcome']=='pass' for r in cell)] for p in POLICIES for s in ['A','B'] if (cell:=[r for r in op if r['policy']==p and r['set']==s])]),'',
 '### First proposals (selected single-response proposals plus non-selected proposals)','',
 'Every first proposal precedes extraction/test feedback. These are valid first-proposal counterfactual outcomes under each policy, including feedback. They do not justify changing later selected feedback outcomes.','',
 table(['Policy','Set','Rejected first proposals','Valid','Pass','Visible pass / hidden fail','Visible fail','Runtime','Compile','No valid block'],[[r['policy'],r['set'],r['rejected'],r['valid'],*[r[o] for o in OUTCOMES]] for r in first_counts]),'']
a_pass=sum(r['outcome']=='pass' and r['set']=='A' for r in primary);b_pass=sum(r['outcome']=='pass' and r['set']=='B' for r in primary)
sr=next(r for r in adjusted if r['deployment']=='Pooled' and r['policy']=='self_review');one=next(r for r in adjusted if r['deployment']=='Pooled' and r['policy']=='one_response')
lines+=['## Plain reading','',
 f"Lenient extraction recovers passing kernels from {a_pass} of 131 multiple-block responses and {b_pass} of 36 responses with no complete recognized block, using the predeclared primary candidate. Pooled one-response success changes from {rate(442)} to {rate(one['sets_a_b'])}, and self-review from {rate(486)} to {rate(sr['sets_a_b'])}, when both sets are included. With feedback held at its original {rate(536)}, its descriptive advantage over self-review changes from {536-486} repairs ({100*(536-486)/567:.1f} percentage points) to {536-sr['sets_a_b']} repairs ({100*(536-sr['sets_a_b'])/567:.1f} points). These results separate recoverable submission-format failures from sources that still fail compilation or the kernel checks; they do not reconstruct feedback trajectories under a different parser.",'',
 '## Files and preservation','',
 '`episodes.csv`: selected primary/sensitivity sources, plus a no-valid-block row for each unrecovered response. `nonselected_episodes.csv`: optional extension. `candidate_checks.csv`: every candidate and source-check reason. `set_b_classification.csv`: response-level classification and truncation heuristic. `selected_summary.csv`, `nonselected_summary.csv`, `adjusted_scores.csv`, `sensitivity.csv`, and `first_proposals.csv`: descriptive analysis tables. `collected/` contains per-source evaluator reports, process logs, compiler diagnostics, and completion markers. `sources/` preserves the exact normalized submitted bytes and SHA-256 identities. `released.json` verifies that the owned scoring container was removed.',
 '', 'The first setup attempt on c06-33 matched userspace versions but failed GPU memory allocation before any benchmark/control source ran; its owned container was released and the diagnostics are retained in `setup-c06-33/`. The first c14-08 control attempt encountered an lld bus error while the root filesystem and compiler temporary storage had zero available space. That failed attempt and stopped report are preserved in `failed-control-attempt/`. After the user authorized cleanup, an inactive 32.4 GiB `/tmp/verify` directory was backed up to shared storage, verified by per-file SHA-256 checks, then removed; see `tmp-cleanup/`. All three controls were rerun in a fresh workspace with the same frozen sources before scoring candidates. Scoring used c14-08 with the exact original image ID. The original result files, frozen benchmark/scoring source files, and paper were not edited. Four pre-existing dirty ablation analysis/progress files remain outside this work. Only extraction/protocol code was committed locally; results and orchestration are uncommitted.','',
 '## Exact committed protocol','', (ROOT/'lenient_rescore/RULES.md').read_text(),
 '', '## Exact committed extraction rules','', '````python', (ROOT/'lenient_rescore/rules.py').read_text(),'````','']
(OUT/'REPORT.md').write_text('\n'.join(lines))
print(json.dumps(dict(selected_A_passes_by_policy={p:sum(r['set']=='A' and r['policy']==p and r['outcome']=='pass' for r in primary) for p in POLICIES},selected_B_passes_by_policy={p:sum(r['set']=='B' and r['policy']==p and r['outcome']=='pass' for r in primary) for p in POLICIES},one_response=one,self_review=sr,report=str(OUT/'REPORT.md')),indent=2))
