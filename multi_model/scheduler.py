"""Bounded, fair model queues; one model's outage cannot stop the others."""
from collections import Counter, deque
from concurrent.futures import ThreadPoolExecutor, wait, FIRST_COMPLETED
from datetime import datetime, timezone

from model_client import ModelError


class RequestRejected(ModelError):
    """A specific request is incompatible; it is not a scored repair failure."""


def execute(jobs, job, publish, workers=48, per_model=2, failure_limit=3):
    order = deque(dict.fromkeys(j['model'] for j in jobs))
    pending = {m: deque(j for j in jobs if j['model'] == m) for m in order}
    active_counts, streak = Counter(), Counter()
    results, rejected, errors, paused = [], [], [], set()
    fatal = False
    with ThreadPoolExecutor(max_workers=workers) as pool:
        active = {}

        def fill():
            if fatal:
                return
            misses = 0
            while order and len(active) < workers and misses < len(order):
                model = order[0]
                order.rotate(-1)
                if model in paused or not pending[model] or active_counts[model] >= per_model:
                    misses += 1
                    continue
                item = pending[model].popleft()
                active[pool.submit(job, item)] = item
                active_counts[model] += 1
                misses = 0

        def update():
            publish(results, rejected, errors, sorted(paused), list(active.values()))

        fill()
        update()
        while active:
            done, _ = wait(active, timeout=30, return_when=FIRST_COMPLETED)
            for future in done:
                item = active.pop(future)
                model = item['model']
                active_counts[model] -= 1
                try:
                    value = future.result()
                except RequestRejected as exc:
                    rejected.append(dict(item, status='request_rejected', error=str(exc)))
                    streak[model] = 0
                except Exception as exc:
                    transport = isinstance(exc, ModelError)
                    errors.append(dict(item, error=str(exc), type=type(exc).__name__,
                        transport=transport, utc=datetime.now(timezone.utc).isoformat()))
                    if transport:
                        streak[model] += 1
                        if streak[model] >= failure_limit:
                            paused.add(model)
                    else:
                        fatal = True
                else:
                    results.append(value)
                    streak[model] = 0
            fill()
            update()
    return results, rejected, errors, sorted(paused)
