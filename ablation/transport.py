"""Reuse one authenticated SSH connection for the replacement evaluator."""
import shlex
import subprocess

OPTIONS = ['-o', 'ControlMaster=auto', '-o', 'ControlPersist=600',
           '-o', 'ControlPath=/home/shijyang/.ssh/wavefix-r2-%C',
           '-o', 'ServerAliveInterval=30', '-o', 'ServerAliveCountMax=3']


def ssh(host, argv, **kwargs):
    return subprocess.run(['ssh', *OPTIONS, '-q', '-o', 'BatchMode=yes',
        '-o', 'ConnectTimeout=20', host, shlex.join(argv)], check=True, **kwargs)


def evaluator_command(original):
    assert original[0] == 'ssh'
    return ['ssh', *OPTIONS, *original[1:]]
