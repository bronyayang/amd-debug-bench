# Seven-model course evaluation

**Finished:** all 2,268 selected episodes completed at 11:02 UTC on November 28.
The added-model final audit passed, the GPU containers were released, and the
overnight observer exited normally. See the
[completion record](../results/course-mi250-20261127/completion.json).
The following operating notes describe the completed run; do not relaunch it.

The active scope is **seven models on MI250 only**. On November 28 the user
removed `Qwen3.8-Flash-Next` after observing its unclear deployment identity and
slow, predominantly empty responses. Its controller is stopped and its 122
completed episodes remain archived. The fresh account catalog has no ordinary
Qwen chat/coding checkpoint to substitute. Do not resume the withdrawn model.
Reuse the completed Sonnet/GPT-oss results and continue the selected additions:
GPT-5.5, Gemini 3.8 Flash, DeepSeek V4 Pro, Kimi K3.1 Pro, and Claude Haiku 4.5.
The exact Gateway IDs and operational records are in the
[course run](../results/course-mi250-20261127/README.md).

The panel covers **81 tasks × four conditions × seven models = 2,268 episodes**.
The five additions use ten concurrent episodes and the eight GPU evaluator slots
already prepared on c11-08 and c11-23. Qwen's exact container on c11-23 GPUs 0–3
was released after its work drained. Preserve all completed outcomes, including
unsuccessful repairs. `panel.json` records the post-observation withdrawal;
the original frozen eight-model manifests remain unchanged.

```bash
python3 -m multi_model.panel
python3 -m multi_model.course audit
```

The course controller uses `python3 -m multi_model.course supervise` after its
one-time freeze. Check live processes before any restart. **Do not restart the
68-model sweep** or use its old commands below; those describe archived work.

## Historical broad sweep (stopped)

This extension runs the unchanged 81 WaveFix tasks and four information policies
on additional Gateway deployments. The user requested as many models as possible
and parallel GPU execution. The original Sonnet/GPT/Qwen run remains untouched;
its saved outcomes and still-running Qwen queue are referenced, not resampled.

The November 27 catalog advertises 75 text-generation entries. Four endpoints
(`o1-mini`, `o3`, `o3-pro`, `o4-mini`) returned HTTP 410 in both connectivity
passes. They remain listed as unavailable, without repair scores. GPT-5 responds
intermittently and is included under the bounded retry policy. The expansion
therefore schedules **68 additional models × 81 tasks × four conditions = 22,032
episodes**, alongside the three existing models. Gateway IDs are deployment
labels and do not prove distinct underlying weights.

The primary condition retains the 16,384-output-token limit and provider defaults.
Phi-4 rejects that limit because its entire context is only 16,384 tokens. Its
separate 4,096-output-token condition is explicitly labeled; do not pool it into
claims about models under the primary budget. Requests that exceed an endpoint's
context or are otherwise rejected remain unscored. They do not count as failed
kernel repairs, and they do not prevent smaller compatible tasks from being tried.

All 38 enabled, cached-by-this-discovery MI350-family SSH checks failed; one
diagnostic explicitly confirmed rejection of the saved public key. Conductor
eligibility does not establish live SSH access. SPUR's existing Burst queue is
constrained, and no prior job was stopped or repurposed. The user subsequently
instructed **not to use MI350 for this project**. That resolves the earlier SSH
question; do not pursue MI350 access or migration for WaveFix. Evaluation uses
the existing MI250 environment:

- c11-08 GPUs 0–3: `wavefix-scale-20261127-c11-08-g0`
- c11-23 GPUs 4–7: `wavefix-scale-20261127-c11-23-g4`

The original Qwen evaluator continues on c11-23 GPUs 0–3. Each new container has
48 GiB RAM, 16 CPUs, no network, and a seven-day maximum lifetime. Both match
the original 73 image layers, 468 source hashes, 384 backend headers, Torch/HIP
versions and public GPU identity. Each passed six healthy/faulty checks spanning
compact/operator/pipeline tasks, for **396 validation invocations** in total.
This validates numerical evaluation; timings across concurrent nodes are not
presented as model or kernel performance comparisons.

The local controller allows **48 active episodes globally and two per model**,
with fair rotation across model queues. Eight GPU slots are leased one request
at a time. API credentials remain in the controller's environment. Models receive
the same public task files and policy prompts, without browsing, private sources,
or hidden-test feedback. Completed responses, including empty outputs, and
unsuccessful repairs are replayed on restart.

Every API call is journaled before sending. Each pending request has at most
three transport attempts, without resetting on restart. Uncertain inflight calls
block replay. Three consecutive transport-failed episodes pause that model;
other models continue. A GPU/integrity failure stops new global scheduling and
retains responses. Cleanup touches only the exact recorded containers after
their processes have drained.

Run artifacts are in `runs/scale-20261127/`; published launch, hardware, protocol,
catalog and live summary files are in `results/scale-20261127/`. Preparation and
launch are explicit, separately recorded operations:

```bash
python3 -m multi_model.run freeze
python3 -m multi_model.run supervise
```

Do not rerun `freeze`, change frozen sources, remove API journals, or restart
while a supervisor is active. Use the network-enabled context for API/SSH and
process checks; the restricted sandbox cannot see detached outside processes.

Inspect `supervisor.json` and `progress.json`, then verify live processes. The
summary reports scored completions, unscored rejections, model pauses, active
requests, and counts by model/policy/budget. All generated patches and request,
response, GPU and token records remain in the run directory for later analysis.

Audit completed episodes without making any model or GPU calls:

```bash
python3 -m multi_model.audit
```

The audit verifies frozen inputs, per-model output budgets, saved request and
response histories, feedback boundaries, candidate hashes, scored test sets,
three GPU repeats, evaluator slots, and request-attempt limits. Its artifact
hashes cover completed episodes only; partial results and API rejections remain
separate. The live counts are a progress report, not a model ranking.

The first controller exposed an uncaught `http.client.IncompleteRead` from a
truncated API response. Its outer supervisor was stopped while the driver was
allowed to finish all already-dispatched requests, retaining the same GPU
containers. The recorded `http-response-r1` continuation uses
`multi_model.resume_r1` to classify HTTP response exceptions as transport
failures. It does not change the frozen runtime files, prompts, tests, proposal
limits, or model settings. It preserves all completed artifacts and grants no
additional transport attempts. Proven ended requests have their original
pre-send records archived before their journals are closed as API errors;
unknown inflight requests still block recovery.

After a prepared R1 continuation, use its supervisor for subsequent launches:

```bash
python3 -m multi_model.resume_r1 supervise
```

Never launch this concurrently with another controller. The recovery ledger
and source hashes are checked before and after execution, and the read-only
audit also verifies preservation of every artifact recorded by that ledger.
