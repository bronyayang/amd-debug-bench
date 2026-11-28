"""Recheck the unchanged R3 evaluator before the Qwen-only continuation."""
from concurrent.futures import ThreadPoolExecutor
import json

import bench
import harness
from ablation import remote, resume, resume_r3
from ablation.prepare_evaluator_r3 import ssh
from ablation.runner import CASES, install
from remote_evaluator import RemoteEvaluator


def main():
    install()
    hardware = resume_r3.verify(resume.RUN)['hardware']
    output = resume.RESULTS / 'recovery-r4-checks/gpu'
    assert not (output / 'summary.json').exists(), 'Revalidation already recorded'
    remote.HOST, remote.CONTAINER, remote.RESULTS = (
        hardware['host'], hardware['container'], output)
    remote.ssh = lambda argv, **kwargs: ssh(hardware['host'], argv, **kwargs)
    remote.preflight()
    devices = [RemoteEvaluator(c).device() for c in hardware['commands']]
    assert devices == json.loads((resume.RUN / 'devices.json').read_text())
    evaluator = resume_r3.AppendOnlyEvaluatorPool(hardware['commands'])

    def check(item):
        cid, variant = item
        spec = CASES[cid]
        old, new = spec['mutation']
        source = spec['source'] if variant == 'healthy' else spec['source'].replace(old, new, 1)
        folder = output / cid / variant
        folder.mkdir(parents=True, exist_ok=True)
        candidate = folder / 'kernel.hip'
        candidate.write_text(source)
        result = evaluator(cid, candidate, folder / 'report.json', 'all')
        assert result['status'] == 'executed', (cid, variant, result)
        passed = harness.passed(result, cid, 'all')
        assert passed == (variant == 'healthy'), (cid, variant)
        if variant == 'faulty':
            expected = [not t['faulty_should_fail']
                        for split in ('visible', 'heldout') for t in spec[split]]
            assert [t['passed'] for t in result['tests']] == expected, cid
        return dict(case_id=cid, variant=variant, passed=passed,
                    invocations=sum(len(t['trials']) for t in result['tests']))

    jobs = [(cid, variant) for cid in ('amd001', 'amd065', 'ch007')
            for variant in ('healthy', 'faulty')]
    with ThreadPoolExecutor(max_workers=4) as pool:
        values = list(pool.map(check, jobs))
    summary = dict(status='passed', utc=resume.now(), devices=devices, checks=values,
                   gpu_invocations=sum(v['invocations'] for v in values))
    bench.write_json(output / 'summary.json', summary)
    print(json.dumps(summary), flush=True)


if __name__ == '__main__':
    main()
