#!/usr/bin/env python3
"""Run the native-precision cohort with preflight, logs, and bounded workers."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import time

parser = argparse.ArgumentParser()
parser.add_argument('--run', required=True)
parser.add_argument('--cases', default='amd055,amd057,amd059')
parser.add_argument('--repeats', type=int, default=5)
args = parser.parse_args()
folder = Path('run-records')/args.run
folder.mkdir(parents=True, exist_ok=False)
import torch
device = torch.cuda.get_device_properties(0)
metadata = dict(started=time.time(), gpu=device.name, arch=device.gcnArchName,
                hip_free_bytes=torch.cuda.mem_get_info()[0], torch=torch.__version__, hip=torch.version.hip)
(folder/'preflight.json').write_text(json.dumps(metadata, indent=2)+'\n')
if metadata['hip_free_bytes'] < 2*1024**3:
    raise RuntimeError('Need at least 2 GiB free for this native cohort.')
command = [sys.executable, 'bench.py', 'validate', '--root', 'corpus-native', '--run', args.run,
           '--repeats', str(args.repeats), '--cases', args.cases]
with (folder/'validate.log').open('w') as log:
    result = subprocess.run(command, stdout=log, stderr=subprocess.STDOUT)
(folder/'exit.json').write_text(json.dumps(dict(returncode=result.returncode, finished=time.time()), indent=2)+'\n')
sys.exit(result.returncode)
