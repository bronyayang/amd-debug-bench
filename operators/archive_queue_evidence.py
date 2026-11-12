#!/usr/bin/env python3
"""Archive reports, executed sources, and compiler logs; omit binary caches."""
from pathlib import Path
import tarfile

roots=['corpus-queue/validation','corpus-queue/cache','run-records','integration',
       'environment-details.json','run_queue_validation.py','record_environment.py',
       'run_queue_integration.py','finish_queue_validation.py']
with tarfile.open('evidence.tar.gz','w:gz') as tar:
    for name in roots:
        path=Path(name)
        assert path.exists(),name
        paths=sorted(path.rglob('*')) if path.is_dir() else [path]
        for p in paths:
            if p.is_file() and p.suffix!='.so':tar.add(p,arcname=str(p),recursive=False)
print(Path('evidence.tar.gz').stat().st_size)
