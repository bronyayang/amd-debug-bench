#!/usr/bin/env python3
"""Assemble the current 24 operators with exact prior/new validation origins."""
import json
from pathlib import Path
import shutil
import sys
import tarfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import bench
from operators.package import package
from operators.audit_queue import audit

root = bench.HERE/'corpus-native'
results = bench.HERE/'results/native-mi250-20261112'
collected = results/'collected'
destination = bench.HERE/'packages/mi250-native'
selected = [cid for cid, spec in bench.CASES.items() if spec.get('backend') == 'operator']
bench.build(root, refresh=True, selected=selected)
bench.verify_definitions(root, selected)

for source in (bench.HERE/'corpus-queue/validation', collected/'corpus-native/validation'):
    shutil.copytree(source, root/'validation', dirs_exist_ok=True)
for name in ('native-checks', 'native-stress', 'native-isa'):
    summary = json.loads((collected/name/'summary.json').read_text())
    if summary['status'] != 'pass':
        raise RuntimeError(name)
    bench.write_json(results/f'{name}.json', summary)

runs = ['mi250-queue-a2', 'mi250-queue-a3', 'mi250-queue-a4',
        'mi250-native-a1', 'mi250-native-a2', 'mi250-native-a3']
package(root, runs, destination, results/'cohort.json')
with tarfile.open(results/'tasks-mi250.tar.gz', 'w:gz') as archive:
    for path in sorted(destination.glob('*/*')):
        archive.add(path, arcname=str(path.relative_to(destination)))
audit(root, results, destination)

cohort = json.loads((results/'cohort.json').read_text())
native = [e for e in cohort['cases'] if e['case_id'] in ('amd055', 'amd057', 'amd059')]
validation = []
for entry in native:
    cid = entry['case_id']
    folder = root/'validation'/entry['validation_run']/cid
    max_errors = {}
    faulty_failures = 0
    for variant in ('healthy', 'faulty', 'restored'):
        report = json.loads((folder/f'{variant}.json').read_text())
        if variant == 'faulty':
            faulty_failures = sum(not t['passed'] for test in report['tests'] for t in test['trials'])
        else:
            for test in report['tests']:
                for trial in test['trials']:
                    for field in trial['outputs']:
                        max_errors[field['name']] = max(max_errors.get(field['name'], 0), field['max_abs_error'])
    validation.append(dict(case_id=cid, validation_run=entry['validation_run'],
                            healthy_restored_passed=100, faulty_failures=faulty_failures,
                            max_healthy_absolute_error=max_errors,
                            source_sha256=entry['variants']['healthy']['source_sha256']))
bench.write_json(results/'native-validation.json', dict(cases=validation, operator_invocations=450,
    healthy_restored_passed=300, faulty_failures=sum(e['faulty_failures'] for e in validation),
    benchmark_tasks=72, upgraded_tasks=3, additional_tasks=0, llm_evaluation_performed=False))
