# WaveFix: model, information, and feedback comparison

Operational amendments are recorded at the end of this plan. They preserve
the scored task, prompt, proposal-selection, and numerical-checking definitions.

The benchmark is fixed at 81 tasks: 48 L1, 15 L2, and 18 L3. No task or test is
added, removed, or retuned using the new responses. The task packages match
published commit `57ea11c` byte for byte. The earlier experiments are unchanged.

## Questions and conditions

1. Does an initial visible failure report improve a single repair proposal?
2. How do three Gateway deployments differ on the same tasks and information?
3. Does execution feedback help beyond giving a model more chances to revise?
4. What does a passing repair actually change in the GPU implementation?

| Condition | Source, contract, device | Initial failure report | Revision policy |
|---|---|---|---|
| `no_report` | Yes | No | One proposal |
| `one_response` | Yes | Yes | One proposal |
| `self_review` | Yes | Yes | Exactly three proposals; generic review requests only |
| `feedback` | Yes | Yes | Up to three proposals; visible compiler/test feedback; stop on visible pass |

All conditions get the same normalized task instructions, output format,
header allowlist, and constraints. The operation contract and GPU identity
remain supplied: removing the mathematical specification would change what
problem the model has to solve. No browsing, private mutation, healthy source,
or hidden inputs are given to any model. The AMD reference note is not used.

The self-review control gives a three-proposal budget without execution
feedback. Policies are independent generations with their continuation policy
announced in advance, not branches of an identical first proposal. Feedback
also uses an early-stopping rule; the comparison estimates the whole repair
policy, not only the information content of a feedback message.

## Fixed experiment

- Gateway deployments: `Claude-Sonnet-5-5`, `GPT-oss-20B`,
  `Qwen3.8-Flash-Next`. Sonnet provides continuity with previous runs; the other
  two extend the full-benchmark model comparison. IDs are Gateway labels, not
  independently verified model identities or parameter counts.
- 81 tasks × 3 deployments × 4 conditions = **972 episodes**, one sample per
  cell. At most 1,944 model proposals. Every response allows 16,384 output
  tokens, provider-default sampling/reasoning, and a 300-second API timeout.
- MI250/gfx90a with the same pinned ROCm image/backend headers as construction.
  Each scored input is executed three times in every implementation group.
  Four GPU evaluator slots; six concurrent episode workers.
- Begin with pipeline tasks, then operators, then compact kernels. Conditions
  and models are shuffled within each task using seed 20261118. Interim
  results always identify completed tasks; they are not full-benchmark rates.
- Sources, package hashes, definitions, exact prompts, settings, and schedule
  are frozen before scored model calls. Save every request, response, patch,
  visible report, final hidden report, API usage, and transport error.
- Hidden scoring follows the final model response. It never selects a patch
  or contributes to revision prompts. Self-review always selects proposal
  three, even when it regresses. Invalid final formatting is a failure.
- Infrastructure errors stop new scheduling; completed unsuccessful episodes
  are never regenerated. Interrupted API calls with uncertain completion need
  explicit journal resolution. Credentials remain on the local workstation.

## Metrics and patch analysis

Report all-input numerical pass counts by model, condition, L1/L2/L3,
implementation group, and mechanism. Also report visible-pass/hidden-fail,
format/compiler/runtime/numerical failures, first-to-final recoveries and
regressions, proposal counts, and observed input/output tokens. API errors
are not model repair failures. Missing token usage stays unknown.

For matched task pairs, report both directions of changed outcomes rather than
only aggregate accuracy. One sample per cell is descriptive; related authored
tasks are not independent production bugs. Do not interpret a zero difference
as model equivalence or one condition difference as a stable causal effect.

Save diffs against both faulty and healthy sources. Automated summaries include
added/deleted lines, exact restoration, changed-line overlap with the injection,
and presence/removal of MFMA, lane-exchange, buffer-load, DPP, and packed
arithmetic operations. These lexical flags guide manual inspection; they do
not prove root-cause understanding, races, or algorithmic equivalence. Manually
inspect recoveries, regressions, nonpassing patches, and large successful
rewrites, retaining concrete examples. Numerical passes have no latency
threshold and do not establish a speedup or preservation of performance.

## Recorded transport amendment: Qwen streaming

After launch, Qwen's long nonstreaming requests repeatedly exhausted the
300-second timeout without a saved response. A neutral streaming preflight
passed. Recovery `qwen-streaming-r1` changes Qwen's response delivery to
streaming chat, retaining the same messages, `max_completion_tokens=16384`,
provider defaults, three-proposal policy, and checker. All completed successful
and unsuccessful episodes remain unchanged. The original manifest is retained;
the sidecar ledger records the adapter hash, prior calls, and preserved scores.
Interrupted requests retain unknown completion/billing. Each pending request
gets at most three streaming transport attempts; this extends transport retries,
not the number of repair proposals. This amendment is based on transport
failures, not selection among scored repairs.

## Recorded operational amendment: independent model queues

On November 19, `independent-queues-r2` resumes the 843 unfinished episodes
after the audited 129-episode checkpoint. The old manifest, schedule, scored
source files, and all completed successes and failures remain intact. The new
ledger hashes every existing episode artifact and the recovery adapter. Each
pending request receives at most three additional transport attempts; this
allowance does not reset if the adapter is restarted. Completed responses,
including empty responses at the output budget, are always replayed.

The scheduler preserves the original relative task/condition order within
each model and allocates two episode workers per model, six in total. An
exhausted API request leaves its episode pending and allows other episodes to
continue. Three consecutive transport-failed episodes pause that model; its
remaining cells stay unscored. GPU transport or artifact-integrity failures
still stop new scheduling globally. No interrupted stream is accepted as a
complete response. Qwen retains streaming delivery and the original 16,384
token cap, provider defaults, and timeout. No scored failed repair is retried.

The evaluator moves from c11-23 to cached node c11-08, devices 0–3, retaining
the exact pinned image and shared workspace. The replacement must pass source
hash, backend-header, device, and healthy/faulty GPU checks before any model
episode resumes. Actual replacement commands and preflight evidence are
recorded alongside the original manifest. Successful or stopped execution
releases the exact evaluator container only after verifying it is idle;
persistent evidence remains available for recovery.
Scored evaluator requests reuse an authenticated SSH connection; the exact SSH
arguments are recorded in the replacement hardware commands. This avoids
repeating the login handshake for each GPU test request.

## Recorded operational amendment: replacement evaluator, November 23

`replacement-evaluator-r3` resumes the 461 unfinished cells after the audited
511-episode checkpoint. c11-08 remains without an initialized AMD driver.
Direct checks select c11-23 devices 0–3, where the original pinned image is
already present and GPU processes are absent. The new isolated container is
`wavefix-ablation-20261123-r3`; the shared source/evidence workspace is retained.
All 73 image layers, 468 staged source hashes, 384 backend headers, Torch/HIP
versions, and public GPU identities match. Fourteen healthy/faulty submissions
produce the expected outcomes across 486 GPU invocations before scored work.

The new adapter retains both older recovery sources and ledgers unchanged.
It preserves every existing episode artifact except four canonical reports
whose status is `remote_error` in unfinished episodes. Their original bytes
are archived before reevaluation; their numbered transport records remain
immutable. New GPU transport records append after the highest existing number.
Completed model responses, completed unsuccessful outcomes, and all prior
API errors are preserved. Each pending API request gets at most three new
transport attempts recorded by this amendment, with no reset on restart.

The scored prompts, output-token limits, model parameters, proposal policies,
tests, and hidden-feedback boundary stay frozen. The two-worker-per-model
scheduler and model-specific outage pauses are reused. SSH connection setup
allows 60 seconds for the node's authorization handshake. The container has a
bounded seven-day idle lifetime and is released after the driver finishes or
stops and its processes have drained. This is operational recovery, not a new
model condition or another sample of any completed repair.

## Recorded operational amendment: Qwen continuation, November 27

`qwen-transport-r4` resumes the 228 unfinished Qwen cells after auditing
744 completed episodes. It retains the same revalidated c11-23 evaluator,
all 10,398 existing episode artifacts, and all earlier recovery ledgers.
At most three new transport attempts are allowed per pending Qwen request;
restarting does not reset the allowance. The existing two-worker queue and
three-consecutive-failure pause remain in force. Completed responses and
outcomes, including failures and empty submissions, are reused. All scored
inputs, model settings, proposal limits, and selection rules remain frozen.

This recovery follows an explicit user request after R3 paused on connection
errors. Six healthy/faulty checks (198 GPU invocations), environment/hash
checks, a separate unscored Qwen connectivity request, and 28 targeted unit
tests passed before continuation. Network calls and the detached supervisor
run outside the restricted sandbox. The original container lifetime and
verified-idle cleanup behavior are unchanged. See recovery-r4.json and its
validation evidence for the bounded allowance and preservation hashes.
