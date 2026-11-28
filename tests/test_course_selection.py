import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import bench
from multi_model.panel import filter_status
from multi_model.watch import group_snapshot, problems


class SelectionTests(unittest.TestCase):
    def test_withdrawal_removes_counts_and_active_work_without_mutating_history(self):
        original = dict(completed=12, scheduled=648, active=2, unscored=0,
            paused_models=['removed'], by_model=[dict(model='keep', completed=10, scheduled=324, active=0),
            dict(model='removed', completed=2, scheduled=324, active=2)])
        before = json.dumps(original, sort_keys=True)
        result = filter_status(original, dict(models=['keep'], scheduled=324, excluded_models=['removed']))
        self.assertEqual((result['completed'], result['scheduled'], result['active']), (10,324,0))
        self.assertEqual(result['paused_models'], [])
        self.assertEqual(json.dumps(original,sort_keys=True), before)

    def test_completed_selected_baseline_is_healthy_after_qwen_stop(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            bench.write_json(root/'progress.json',dict(utc='2026-11-28T08:00:00+00:00',
                scheduled=3, active=[dict(model='removed',condition='feedback',case_id='case')],
                paused_models=['removed'], errors=[dict(model='removed')]))
            bench.write_json(root/'supervisor.json',dict(status='cancelled_by_user_model_removal',
                started_utc='2026-11-28T07:00:00+00:00'))
            bench.write_json(root/'schedule.json',[dict(model=m) for m in ['keep','removed','removed']])
            from gateway_sweep import model_slug
            bench.write_json(root/'episodes/no_report'/model_slug('keep')/'case/result.json',dict(status='completed'))
            with patch('multi_model.watch.process', return_value=dict(matches=False)):
                group = group_snapshot('baseline',root,root,'fixture',['keep'],[],1806394800)
            self.assertEqual(group['scheduled'],1)
            self.assertTrue(group['resolved'])
            self.assertEqual(group['episodes'],[])
            self.assertEqual(problems([group],[],100*2**30),[])


if __name__ == '__main__':
    unittest.main()
