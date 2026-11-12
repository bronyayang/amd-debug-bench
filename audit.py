#!/usr/bin/env python3
"""Audit source provenance, task/test separation, and inventory without a GPU."""
import argparse
import hashlib
import json
from pathlib import Path

from bench import CASES, definition_digest, digest, inventory, verify_definitions, write_json
from case_data import make_inputs
from operator_data import make_operator_inputs


def audit(root, output, validation=None):
    selected = [c['case_id'] for c in json.loads((root/'manifest.json').read_text())['cases']]
    verify_definitions(root,selected)
    admitted = {}
    if validation:
        summary=json.loads(validation.read_text())
        admitted={c['case_id']: c for c in summary['cases']
                  if c['admitted'] and c.get('definition_sha256')==definition_digest(c['case_id'])}
    result=[]
    for cid,s in CASES.items():
        if cid not in selected: continue
        old,new=s['mutation']
        assert old != new and s['source'].count(old)==1,cid
        healthy=(root/'private'/cid/'healthy'/'kernel.hip').read_text()
        faulty=(root/'private'/cid/'faulty'/'kernel.hip').read_text()
        restored=(root/'private'/cid/'restored'/'kernel.hip').read_text()
        assert healthy == restored == s['source'],cid
        assert faulty == healthy.replace(old,new,1),cid
        assert faulty == (root/'tasks'/cid/'kernel.hip').read_text(),cid
        fingerprints={'visible':set(),'heldout_triggers':set()}
        for split in ('visible','heldout'):
            assert any(t['faulty_should_fail'] for t in s[split]),cid
            assert any(not t['faulty_should_fail'] for t in s[split]),cid
            for cfg in s[split]:
                if s.get('backend') == 'operator':
                    data=make_operator_inputs(cid,cfg)
                    assert len(data[3]) > 0,cid
                    fingerprint=hashlib.sha256(json.dumps([cfg['params'],data[:3]]).encode()).hexdigest()
                    if split=='visible': fingerprints['visible'].add(fingerprint)
                    elif cfg['faulty_should_fail']: fingerprints['heldout_triggers'].add(fingerprint)
                    continue
                if 'data' not in s: continue  # Legacy Torch references are checked on the GPU worker.
                x,aux,ref=make_inputs(s,cfg)
                assert len(x)==len(aux)==len(ref)==cfg['groups'],cid
                assert all(len(row)==s['row_width'] for row in x+aux+ref),cid
                assert make_inputs(s,cfg)==(x,aux,ref),cid
                fingerprint=hashlib.sha256(json.dumps([x,aux]).encode()).hexdigest()
                if split=='visible': fingerprints['visible'].add(fingerprint)
                elif cfg['faulty_should_fail']: fingerprints['heldout_triggers'].add(fingerprint)
        assert not fingerprints['visible'] & fingerprints['heldout_triggers'],cid
        result.append({'case_id':cid,'family':s['family'],'mechanism':s['mechanism'],
                       'context':s['context'],'row_width':s['row_width'],
                       'source_audit_passed':True,
                       'gpu_admitted':cid in admitted,
                       'definition_sha256':definition_digest(cid),
                       'visible_tests':len(s['visible']),'heldout_tests':len(s['heldout'])})
    report={**inventory(selected),'source_audit_passed':True,'cases':result,
            'gpu_admitted_count':len(admitted),'gpu_validation_source':str(validation) if validation else None,
            'llm_evaluation_performed':False}
    write_json(output,report)
    lines=['# AMD fault catalog','',
           f'{len(selected)} task candidates; {len(admitted)} admitted by the supplied GPU run.',
           'Groups and named mechanisms can be related; kernel-context labels do not imply independent operators.',
           'Seeds, launch repetitions, and hardware placements are test conditions, not additional faults.','',
           '| ID | Group | Mutation mechanism | Kernel context | GPU status |',
           '|---|---|---|---|---|']
    for c in result:
        status='Admitted' if c['gpu_admitted'] else 'Pending / not admitted'
        lines.append(f'| {c["case_id"]} | {c["family"]} | {c["mechanism"]} | {c["context"]} | {status} |')
    (output.parent/'CATALOG.md').write_text('\n'.join(lines)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='cases'},indent=2))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',type=Path,default=Path('corpus-expanded'))
    p.add_argument('--output',type=Path,default=Path('results/corpus-audit.json'))
    p.add_argument('--validation',type=Path)
    args=p.parse_args()
    audit(args.root,args.output,args.validation)
