#!/usr/bin/env python3
"""Read a collected public report without unpacking the complete archive."""

import argparse
import gzip
import json
from pathlib import Path


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('repo', help='e.g. ROCm/aiter')
    p.add_argument('number', type=int)
    p.add_argument('--snapshot', type=Path, default=Path(__file__).parent / 'amd-bugs-unpruned-20261111')
    p.add_argument('--field', choices=['body', 'diff', 'discussion', 'json'], default='body')
    a = p.parse_args()
    path = a.snapshot / (a.repo.replace('/', '--') + '.jsonl.gz')
    with gzip.open(path, 'rt') as f:
        for line in f:
            r = json.loads(line)
            if r['index']['number'] != a.number:
                continue
            if a.field == 'json':
                print(json.dumps(r, indent=2))
            elif a.field == 'body':
                print(r['index']['url'])
                print(r.get('detail', {}).get('body') or r['index'].get('body') or '(body unavailable)')
            elif a.field == 'diff':
                if 'diff' in r:
                    print(r['diff'])
                else:
                    print('Diff status:', r.get('diff_status', 'not collected'))
                    for item in r.get('file_patches', []):
                        print(item['filename'], item.get('patch', '(no text patch)'), sep='\n')
            else:
                print('Evidence checked:', r.get('evidence_checked_at', 'not completed'))
                for key in ['comments', 'reviews']:
                    c = r.get('detail', {}).get(key, {})
                    print(key, len(c.get('nodes', [])), '/', c.get('totalCount', 'unknown'))
                    for item in c.get('nodes', []):
                        print(item.get('url', ''), item['body'], sep='\n')
                for item in r.get('inline_review_comments', []):
                    print(item.get('html_url', ''), item['body'], sep='\n')
            return
    p.error('record not found in snapshot')


if __name__ == '__main__':
    main()
