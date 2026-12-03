"""Report absolute milliseconds from frozen MI250 measurements; no GPU work."""
import csv
import hashlib
import json
import math
from collections import defaultdict
from pathlib import Path
import statistics

ROOT = Path(__file__).resolve().parents[1]
RUN = ROOT / 'results/performance-mi250-20261129'
OUT = RUN / 'analysis/absolute'
POLICIES = ['no_report', 'one_response', 'self_review', 'feedback']
MODELS = ['Claude-Sonnet-5-5', 'gpt-5.5', 'Kimi-K3.1-Pro', 'GPT-oss-20B',
          'gemini-3.8-flash', 'DeepSeek-V4-Pro', 'Claude-Haiku-4-5']


def load(name):
    with (RUN / 'analysis' / name).open() as stream:
        return list(csv.DictReader(stream))


def geo(values):
    return math.exp(statistics.fmean(math.log(x) for x in values))


def close(a, b):
    assert math.isclose(a, b, rel_tol=1e-12), (a, b)


def summary(rows):
    working = geo([r['working_ms'] for r in rows])
    repair = geo([r['repair_ms'] for r in rows])
    ratio = geo([r['ratio'] for r in rows])
    close(repair / working, ratio)
    return dict(episodes=len(rows), working_ms=working, repair_ms=repair,
                ratio=ratio)


def write_csv(name, rows):
    with (OUT / name).open('w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def main():
    receipt = json.loads((RUN / 'completion.json').read_text())
    assert receipt['status'] == 'complete'
    inputs = ['analysis/episodes.csv', 'analysis/configurations.csv',
              'analysis/unique-sources.csv', 'analysis/metrics.json']
    hashes = {}
    for path in inputs:
        hashes[path] = hashlib.sha256((RUN / path).read_bytes()).hexdigest()
        assert hashes[path] == receipt['artifacts_sha256'][path], path
    metrics = json.loads((RUN / 'analysis/metrics.json').read_text())
    configurations = load('configurations.csv')
    assert len(configurations) == receipt['configurations'] == 16373
    grouped = defaultdict(list)
    config_keys = set()
    for row in configurations:
        assert row['accepted'] == row['correct'] == 'True'
        key = (row['case_id'], row['source_sha256'], row['test_id'])
        assert key not in config_keys
        config_keys.add(key)
        working, repair = float(row['working_us']) / 1000, float(row['repair_us']) / 1000
        assert all(math.isfinite(v) and v > 0 for v in [working, repair])
        close(repair / working, float(row['latency_ratio']))
        grouped[key[:2]].append((working, repair))
    assert len(grouped) == receipt['unique_sources'] == 1690
    sources = {}
    for row in load('unique-sources.csv'):
        key = row['case_id'], row['source_sha256']
        pairs = grouped[key]
        working = geo([pair[0] for pair in pairs])
        repair = geo([pair[1] for pair in pairs])
        close(repair / working, float(row['ratio']))
        sources[key] = dict(case_id=row['case_id'], source_sha256=row['source_sha256'],
                            group=row['group'], configurations=len(pairs),
                            working_ms=working, repair_ms=repair, ratio=float(row['ratio']))
    rows = []
    for row in load('episodes.csv'):
        source = sources[row['case_id'], row['source_sha256']]
        close(source['ratio'], float(row['ratio']))
        rows.append(dict(model=row['model'], policy=row['condition'], **source))
    assert len(rows) == receipt['successful_episodes'] == 1891
    assert len({(r['model'], r['policy'], r['case_id']) for r in rows}) == len(rows)
    pooled = summary(rows)
    close(pooled['ratio'], metrics['episode_summary']['geomean_ratio'])
    cells, common = [], []
    for model in MODELS:
        for policy in POLICIES:
            selected = [r for r in rows if r['model'] == model and r['policy'] == policy]
            cell = dict(model=model, policy=policy, **summary(selected))
            original = next(r for r in metrics['by_model_condition']
                            if r['model'] == model and r['condition'] == policy)
            assert cell['episodes'] == original['measured']
            close(cell['ratio'], original['geomean_ratio'])
            cells.append(cell)
            subset = [r for r in selected if r['case_id'] in metrics['common_tasks'][policy]]
            cell = dict(model=model, policy=policy, **summary(subset))
            assert cell['episodes'] == original['common_task_summary']['measured']
            close(cell['ratio'], original['common_task_summary']['geomean_ratio'])
            common.append(cell)
    groups = []
    for group in ['compact', 'operator', 'pipeline']:
        cell = dict(group=group, **summary([r for r in rows if r['group'] == group]))
        assert cell['episodes'] == metrics['by_group'][group]['measured']
        close(cell['ratio'], metrics['by_group'][group]['geomean_ratio'])
        groups.append(cell)
    groups.append(dict(group='all', **pooled))
    OUT.mkdir(exist_ok=True)
    write_csv('episodes.csv', rows)
    write_csv('unique_sources.csv', list(sources.values()))
    write_csv('by_model_policy.csv', cells)
    write_csv('common_tasks.csv', common)
    write_csv('by_group.csv', groups)
    audit = dict(status='passed', configurations=len(configurations), sources=len(sources),
                 episodes=len(rows), ratio_cells_verified=len(cells),
                 common_ratio_cells_verified=len(common), input_sha256=hashes,
                 pooled=pooled, new_model_calls=0, new_gpu_runs=0)
    (OUT / 'audit.json').write_text(json.dumps(audit, indent=2) + '\n')
    lines = [
        '# Absolute MI250 GPU latency', '',
        'Absolute times are derived from the completed November 29 measurements. '
        'No model or GPU runs were repeated, and the original timing artifacts are unchanged.', '',
        'For each task/source pair, take the geometric mean of the recorded per-configuration '
        'median working and repair times, after dividing microseconds by 1,000. Then take '
        'the geometric mean across the successful episodes in the reported cell. Configurations '
        'have equal weight within a task; episodes have equal weight within a cell. Identical '
        'task/source pairs reuse their original measurement. This exactly matches the ratio '
        'aggregation: repair geometric mean / working geometric mean equals the existing ratio.', '',
        'The timings cover the complete GPU operation on benchmark inputs, including all kernel '
        'stages and operation-internal initialization. They exclude model inference, compilation, '
        'allocation, CPU submission, graph construction, and validation. Different model/policy '
        'cells contain different successful task subsets; `common_tasks.csv` uses the previously '
        'reported per-policy intersections across all seven deployments.', '',
        '| Group | Successful episodes | Working (ms) | Repair (ms) | Repair/working |',
        '| --- | ---: | ---: | ---: | ---: |',
    ]
    for row in groups:
        lines.append(f"| {row['group']} | {row['episodes']} | {row['working_ms']:.5f} | "
                     f"{row['repair_ms']:.5f} | {row['ratio']:.3f} |")
    lines += ['', '| Deployment | Policy | Successful tasks | Working (ms) | Repair (ms) |',
              '| --- | --- | ---: | ---: | ---: |']
    for row in cells:
        lines.append(f"| {row['model']} | {row['policy']} | {row['episodes']} | "
                     f"{row['working_ms']:.5f} | {row['repair_ms']:.5f} |")
    lines += ['', 'All four input hashes match the original completion receipt. All 16,373 '
              'configuration ratios, 1,690 source ratios, 28 deployment/policy aggregate ratios, '
              '28 common-task aggregate ratios, group ratios, and the pooled ratio reproduce '
              'the saved analysis within relative tolerance 1e-12.', '',
              'Reproduce with `python3 -m performance.absolute` from the repository root. '
              'CSV values retain full precision; the tables display five decimal places in '
              'milliseconds (0.01 microsecond). Displayed rounding can slightly alter a ratio '
              'recomputed from the printed values.', '']
    (OUT / 'README.md').write_text('\n'.join(lines))
    print(json.dumps(audit, indent=2))


if __name__ == '__main__':
    main()
