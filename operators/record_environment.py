#!/usr/bin/env python3
"""Record compiler, device, and installed backend headers for a benchmark run."""
import hashlib
import json
from pathlib import Path
import platform
import subprocess
import torch

paths=[]
for library in ('hipcub','rocprim'):
    paths.extend(p for p in (Path('/opt/rocm/include')/library).rglob('*') if p.is_file())
value=dict(host=platform.node(),gpu=str(torch.cuda.get_device_properties(0)),
           torch=torch.__version__,hip_runtime=torch.version.hip,python=platform.python_version(),
           hipcc=subprocess.check_output(['/opt/rocm/bin/hipcc','--version'],text=True),
           free_total_bytes=list(torch.cuda.mem_get_info()),
           headers_sha256={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(paths)},
           note='Current observation; memory is sampled during this run and is not an allocation reservation.')
Path('environment-details.json').write_text(json.dumps(value,indent=2)+'\n')
print(json.dumps(dict(headers=len(paths),arch=torch.cuda.get_device_properties(0).gcnArchName)))
