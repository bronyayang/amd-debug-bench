"""Supervise one frozen run, publish local progress, and collect final evidence."""
from datetime import datetime, timezone
import json
from pathlib import Path
import subprocess
import sys
import tarfile
import time

import bench
from ablation.runner import install
from ablation.report import report
from ablation.remote import RESULTS, collect, ssh, CONTAINER


def main(recovery=False):
    run=bench.HERE/'runs/ablation-mi250-20261118'
    status=RESULTS/'supervisor.json'
    # Refuse simultaneous supervisors, while allowing an explicitly resumed run.
    import fcntl
    lock=(run/'supervisor.lock').open('a')
    fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    started=datetime.now(timezone.utc).isoformat()
    with (run/'console.log').open('a') as log:
        command=([sys.executable,'-m','ablation.recover'] if recovery else
                 [sys.executable,'-m','ablation.suite','run'])+['--output',str(run)]
        process=subprocess.Popen(command,
                                 cwd=bench.HERE,stdout=log,stderr=subprocess.STDOUT)
        bench.write_json(status,dict(status='running',pid=process.pid,started_utc=started))
        while process.poll() is None:
            try:report(run,RESULTS/'evaluation')
            except Exception as e:
                bench.write_json(RESULTS/'report-error.json',dict(type=type(e).__name__,error=str(e)))
            # Short sleeps avoid interfering with interactive foreground work.
            for _ in range(6):
                if process.poll() is not None:break
                time.sleep(10)
    code=process.returncode
    report(run,RESULTS/'evaluation')
    bench.write_json(status,dict(status='completed' if code==0 else 'stopped',exit_code=code,
                                started_utc=started,ended_utc=datetime.now(timezone.utc).isoformat()))
    collect()
    # Archive every response and report, including failed and incomplete episodes.
    for folder in (run/'episodes').iterdir():
        if not folder.is_dir():continue
        archive=RESULTS/f'episodes-{folder.name}.tar.gz'
        with tarfile.open(archive,'w:gz') as tar:tar.add(folder,arcname=str(folder.relative_to(run)))
    for name in ['manifest.json','schedule.json','devices.json','progress.json','sealed.json','console.log']:
        if (run/name).exists():(RESULTS/name).write_bytes((run/name).read_bytes())
    if code==0:
        result=ssh(['docker','rm','-f',CONTAINER],capture_output=True,text=True)
        (RESULTS/'cleanup.txt').write_text(result.stdout+result.stderr)
    return code


if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--transport-recovery',action='store_true');a=p.parse_args()
    install();raise SystemExit(main(a.transport_recovery))
