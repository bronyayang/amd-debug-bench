"""Current reporting panel, separate from immutable evaluation manifests."""
import json

import bench
from multi_model import course

SELECTION = course.OUTPUT / 'panel.json'


def load(run=course.RUN, path=SELECTION):
    value = json.loads(path.read_text())
    manifest = json.loads((run/'manifest.json').read_text())
    assert bench.digest(run/'manifest.json') == value['frozen_manifest_sha256']
    original = manifest['configuration']['course_panel']
    selected = value['models']
    excluded = [m['model'] for m in value['excluded_models']]
    assert len(selected) == len(set(selected)) and len(excluded) == len(set(excluded))
    assert not set(selected) & set(excluded)
    assert set(selected) | set(excluded) == set(original)
    assert selected == [m for m in original if m not in excluded]
    assert value['scheduled'] == len(selected)*81*4
    for item in value['excluded_models']:
        assert bench.digest(bench.HERE/item['stop_record']) == item['stop_sha256']
    return value


def filter_status(original, selection):
    selected = set(selection['models'])
    rows = [row for row in original['by_model'] if row['model'] in selected]
    assert {row['model'] for row in rows} == selected
    completed = sum(row['completed'] for row in rows)
    return dict(original, completed=completed, scheduled=selection['scheduled'],
        remaining_unresolved=selection['scheduled']-completed-original['unscored'],
        active=sum(row['active'] for row in rows), by_model=rows,
        paused_models=[m for m in original['paused_models'] if m in selected],
        excluded_models=selection['excluded_models'],
        note='Current seven-model reporting panel. Removed Qwen outcomes remain archived; '
             'frozen experiment definitions and all other model results are unchanged. '
             'Saved progress does not establish process liveness.')


def status():
    return filter_status(course.status(course.RUN), load())


if __name__ == '__main__':
    print(json.dumps(status(), indent=2))
