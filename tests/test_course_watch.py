import unittest

from multi_model.watch import problems, projection


class MonitorTests(unittest.TestCase):
    def group(self):
        return dict(name='fixture', resolved=False, driver=dict(matches=True),
            supervisor=dict(matches=True), heartbeat_age_seconds=10, paused_models=[],
            errors=0, models=[dict(model='slow', active=2, last_completion_age_seconds=600)],
            episodes=[dict(model='slow', case_id='fixture', artifact_age_seconds=300,
                           inflight=[dict(age_seconds=300)])])

    def test_projection_excludes_adopted_completions(self):
        result = projection([100]*90+[1050,1100,1200,1300,1400,1500],
                            now=1600, started=1000, completed=96, scheduled=324)
        self.assertEqual(result['window_completions'], 6)
        self.assertEqual(result['episodes_per_hour'], 36)
        self.assertEqual(result['remaining_hours'], 6.33)

    def test_slow_but_advancing_request_is_healthy(self):
        self.assertEqual(problems([self.group()], [], 100*2**30), [])

    def test_stalled_request_and_dead_controller_are_detected(self):
        group = self.group()
        group['driver']['matches'] = False
        group['episodes'][0]['inflight'][0]['age_seconds'] = 1200
        codes = {item['code'] for item in problems([group], [], 100*2**30)}
        self.assertIn('controller_not_live', codes)
        self.assertIn('long_api_request', codes)

    def test_completed_run_does_not_need_live_controller(self):
        group = self.group()
        group.update(resolved=True, driver=dict(matches=False), supervisor=dict(matches=False))
        self.assertEqual(problems([group], [], 100*2**30), [])

    def test_unreachable_worker_is_not_reported_healthy(self):
        worker = dict(checked=False, host='fixture', container_id='owned')
        codes = {item['code'] for item in problems([self.group()], [worker], 100*2**30)}
        self.assertIn('gpu_worker_unhealthy', codes)


if __name__ == '__main__':
    unittest.main()
