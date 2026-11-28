# HTTP-response recovery

**Resumed and verified:** supervisor 74435 and driver 74436 launched at
06:55 UTC on November 28. At 06:56 UTC, the sweep had 165 completed episodes,
three unscored request rejections, and 48 active episodes. Eight previously
exhausted requests were replayed as exhausted, without new API calls. No model
was paused at this checkpoint. The post-recovery audit passed for 155 completed
episodes and 6,534 GPU test invocations, including all preservation checks.
The original Qwen queue was independently active at 750/972 total completions.

The first controller stopped scheduling after `http.client.IncompleteRead`
escaped the API adapter on a Claude-Fable-5-2 self-review request. This was a
truncated response, not a GPU failure. The outer supervisor was stopped while
the driver was left to finish its already-dispatched requests. The eight GPU
workers and the independent Qwen run were retained.

`multi_model/resume_r1.py` wraps HTTP response exceptions as `ModelError`, so
they use the existing transport journal and model-specific outage policy.
It preserves completed results and saved responses, including empty responses,
and **adds zero transport attempts**. The original three-attempt allowance
continues across restart. Four new tests cover this behavior, alongside the
existing journal/scheduler tests; all 18 targeted recovery/audit/runtime tests
passed.

The launcher waits for the old driver to exit and the active queue to become
empty. It then records hashes of every existing episode artifact. Only journal
records linked to a proven ended HTTP-response exception may be closed as API
errors; their original pre-send bytes are archived first. Unexplained inflight
requests block recovery. The frozen manifest, prompts, model parameters, GPU
workers and tests remain the same.

`drain.json` and `waiter.json` record the controlled transition.
`launch_when_drained.py` is the saved launcher source. `ledger.json` records
1,797 preserved artifacts and the one closed interrupted request. `launch.json`
records the new supervisor, and `checkpoint.json` confirms both process
liveness and new completions. `preserved-artifacts.tar.gz` contains the stopped
controller's evidence and frozen inputs, with hashes verified by `archive.json`.

Use `python3 -m multi_model.status` for concise saved progress, and add
`--models` for per-model counts. Use `python3 -m multi_model.audit` to verify
completed episodes and the recovery's artifact-preservation ledger. Neither
command calls a model or GPU. Process checks require the network-enabled
execution context because the restricted sandbox cannot see detached jobs.
