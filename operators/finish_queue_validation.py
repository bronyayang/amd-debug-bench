#!/usr/bin/env python3
import subprocess
import sys
for command in (
    [sys.executable,'run_queue_validation.py','--run','mi250-queue-a3','--cases','amd059'],
    [sys.executable,'record_environment.py'],
    [sys.executable,'run_queue_integration.py'],
):
    subprocess.run(command,check=True)
