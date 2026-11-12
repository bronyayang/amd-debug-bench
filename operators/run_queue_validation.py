#!/usr/bin/env python3
"""Bounded MI250 validation launcher; preserves logs and exit status."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import time

p=argparse.ArgumentParser()
p.add_argument('--run',required=True)
p.add_argument('--cases')
p.add_argument('--repeats',type=int,default=5)
a=p.parse_args()
folder=Path('run-records')/a.run
folder.mkdir(parents=True,exist_ok=False)
import torch
props=torch.cuda.get_device_properties(0)
metadata=dict(started=time.time(),gpu=props.name,arch=props.gcnArchName,
              hip_free_bytes=torch.cuda.mem_get_info()[0],torch=torch.__version__,
              hip=torch.version.hip,pid=os.getpid())
(folder/'preflight.json').write_text(json.dumps(metadata,indent=2)+'\n')
if metadata['hip_free_bytes']<12*1024**3:
    raise RuntimeError('Need at least 12 GiB free for large physical-span checks.')
command=[sys.executable,'bench.py','validate','--root','corpus-queue','--run',a.run,'--repeats',str(a.repeats)]
if a.cases:command+=['--cases',a.cases]
with (folder/'validate.log').open('w') as log:
    proc=subprocess.run(command,stdout=log,stderr=subprocess.STDOUT)
(folder/'exit.json').write_text(json.dumps(dict(returncode=proc.returncode,finished=time.time()),indent=2)+'\n')
sys.exit(proc.returncode)
