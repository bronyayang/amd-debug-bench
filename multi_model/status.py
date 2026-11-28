"""Compact progress from saved records; no API, SSH, GPU, or process probes."""
import argparse
from collections import Counter
import json
from pathlib import Path

from multi_model.run import RUN


def summary(run):
    config = json.loads((run / 'manifest.json').read_text())['configuration']
    progress = json.loads((run / 'progress.json').read_text())
    active = Counter(item['model'] for item in progress['active'])
    models = {m['id']: dict(model=m['id'], output_budget=config['max_output_tokens_by_model'][m['id']],
              scored=0, passed=0, active=active[m['id']]) for m in config['models']}
    for group in progress['by_model_condition']:
        models[group['model']]['scored'] += group.get('completed', 0)
        models[group['model']]['passed'] += group.get('passed', 0)
    errors = Counter(error['type'] for error in progress['errors'])
    return dict(updated_utc=progress['utc'], scheduled=progress['scheduled'],
        completed=progress['completed'], unscored_rejections=progress['unscored'],
        remaining_unresolved=progress['scheduled']-progress['completed']-progress['unscored'],
        active_episodes=len(progress['active']), active_models=len(active),
        configured_models=len(models), models_with_scored_episodes=sum(m['scored'] > 0 for m in models.values()),
        errors_by_type=dict(errors), paused_models=progress['paused_models'],
        by_model=list(models.values()),
        note='Saved progress is not a process-liveness check. Partial models cover different tasks; '
             'Phi-4 uses a separate token budget. API rejections are not scored repair failures.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', type=Path, default=RUN)
    parser.add_argument('--models', action='store_true', help='Include per-model counts, without ranking.')
    args = parser.parse_args()
    result = summary(args.run)
    if not args.models:
        result.pop('by_model')
    print(json.dumps(result, indent=2))
