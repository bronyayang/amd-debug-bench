"""Read progress of this experiment without starting or retrying GPU work."""
import json
from performance.cluster import REMOTE, ssh, occupancy, OUTPUT


def main():
    if (OUTPUT/'completion.json').exists():
        print((OUTPUT/'completion.json').read_text())
        return
    script='''import pathlib,json,collections,time
r=pathlib.Path(ROOT);m=json.loads((r/'performance-input/manifest.json').read_text())
rows=[]
for p in (r/'performance-output').glob('*/*/result.json'):
 v=json.loads(p.read_text());v['mtime']=p.stat().st_mtime;rows.append(v)
summary=dict(checked_unix=time.time(),unique_sources=len(rows),expected=m['unique_sources'],
 successful_episodes=sum(len(m['cases'][v['case_id']]['sources'][v['source_sha256']]['episodes']) for v in rows),
 complete_sources=sum(v.get('complete',False) for v in rows),
 errors=[dict(case_id=v['case_id'],source=v['source_sha256'],error=v.get('error')) for v in rows if v['status']!='measured'],
 incomplete=[dict(case_id=v['case_id'],source=v['source_sha256'],configs=[t['test_id'] for t in v.get('configurations',[]) if not t['accepted']]) for v in rows if v['status']=='measured' and not v['complete']],
 task_counts=dict(sorted(collections.Counter(v['case_id'] for v in rows).items())),
 newest_result_unix=max((v['mtime'] for v in rows),default=None))
print(json.dumps(summary))
'''
    value=json.loads(ssh(['python3','-'],input='ROOT='+repr(REMOTE)+'\n'+script,timeout=90).stdout)
    value['occupancy']=occupancy()
    print(json.dumps(value,indent=2))


if __name__=='__main__':main()
