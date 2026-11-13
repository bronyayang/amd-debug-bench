# Running the benchmark and repair harness

The project has three parts: broken AMD kernels/operators, a program that lets
a model try to fix them, and reports measuring the results. The original cohort
has 48 compact kernels. The current 24 operator tasks have a separate
[running and validation guide](../operators/NATIVE.md). The commands below
continue to use the original cohort unless operator IDs and paths are supplied.

## Requirements

- Python 3.10 or newer. The model client and local tests use the standard library.
- For GPU tests: ROCm PyTorch, `hipcc`, and an MI250 (`gfx90a`) or MI355X (`gfx950`).
- For model calls: a text-generation API and an environment variable holding its key.

The measured MI250 environment used PyTorch `2.9.1+rocm7.2.0.git7e1940d4`
and HIP `7.2.26015-fc0010cf6a`. Its locally built image ID is recorded in
`results/mi250-20261110/image.txt`; that image is not a publicly downloadable tag.
The older MI355X environment and results are also retained.

## 1. Validate and package the tasks

In a ROCm environment on the GPU machine:

```bash
python3 bench.py build --root corpus-expanded --refresh
HIP_VISIBLE_DEVICES=0 python3 bench.py validate \
  --root corpus-expanded --run my-gpu-run --repeats 3
python3 bench.py pack --root corpus-expanded --run my-gpu-run \
  --destination packages/my-gpu-run
```

Use a GPU available to your workload. The validation checks the working, broken,
and known-fixed versions. It does not ask an LLM to repair anything. A run creates
its own directory and cannot overwrite an earlier run. The five files in each
exported task contain the broken source, intended operation, visible failure
examples, instructions, and device information.

The committed `packages/mi250/` already contains the 48 tasks validated on MI250.
`packages/mi250-native/` contains all 24 current operator packages (12 L2,
12 L3). Use `--root corpus-native --packages packages/mi250-native` for
those tasks and select their IDs explicitly. The large-stride task needs at least
12 GiB of free GPU memory for the guarded validation path. The operator image and
installed backend header hashes are in `results/native-mi250-20261112/`.
The upgraded FP16/BF16 tasks have only been validated on MI250. Give larger
operator files a sufficient response budget, for example `--max-tokens 16384`,
and record that setting when comparing models.
The full validation record can be restored with:

```bash
tar -xzf results/mi250-20261110-evidence.tar.gz
```

## 2. Run one model

On a GPU machine with API access, set `BENCH_API_KEY` through your existing
credential mechanism, then run:

```bash
python3 harness.py --root corpus-expanded --packages packages/my-gpu-run \
  --output runs/model-experiment --base-url https://YOUR-ENDPOINT/v1 \
  --model YOUR-MODEL
```

This runs all 48 tasks twice without the AMD note and twice with it: 192 runs.
Each run permits at most three responses containing proposed patches, with a
4,096-output-token limit per response and a 120-second API timeout. These limits
are configurable and recorded. Reasoning tokens count toward an API's output
limit. Repeated prompt/history tokens count each time the API bills them.
Temperature and reasoning effort are left at provider defaults unless explicitly
set. Do not compare settings as though they were identical across providers.

The harness tests each patch on the supplied examples and returns that feedback.
It stops when those tests pass or the attempt limit is reached, then checks the
last validly submitted patch on all test inputs. A malformed final response
counts as no valid final patch. Hidden test results never go back to the model.
The model receives no filesystem or browsing tools.

For a small first run, add `--cases amd001,amd002 --conditions baseline
--repetitions 1`. Use `--protocol responses` for a Responses-only endpoint.
Native Claude uses `--protocol anthropic`; streaming chat endpoints use
`--protocol chat_stream`. The Gateway sweep selects these formats automatically.
Custom authentication headers and an API version can be supplied separately:
`--auth-header`, `--auth-prefix`, and `--api-version`. Credential values belong
only in the named environment variable, never in these arguments or a URL.

Each run saves the prompts, responses, patches, visible feedback, final test
report, token counts, and elapsed time. Missing API usage stays unknown.
An API or remote-evaluator failure is recorded separately from an unsuccessful
kernel repair. API errors stop the single-model experiment to avoid repeatedly
sending a broken request. A low repair success rate is a valid measured outcome.

## 3. Use a remote GPU while keeping API credentials local

`remote_worker.py` accepts one JSON request on stdin and returns one JSON report
on stdout. Run it inside an existing ROCm container with this repository mounted
at `/bench`; the container can have networking disabled. The local harness only
sends candidate source and the requested test split. Neither API credentials nor
the model conversation is sent to the GPU machine.

Create a local command file outside version control, for example:

```json
[
  "ssh", "-o", "BatchMode=yes", "YOUR-GPU-HOST",
  "docker exec -i YOUR-CONTAINER timeout --kill-after=5s 170s python3 /bench/remote_worker.py"
]
```

SSH connection sharing can reduce per-test overhead. Each remote request uses
its own directory under `remote-runs/` to avoid compilation races. Keep remote
evidence with the experiment. This is process isolation for trusted course
experiments, not a sandbox for running hostile source code.

## 4. Screen the models listed by the AMD Gateway

`results/gateway-models-20261110.json` is a saved capability catalog. It omits
credentials and internal subscription/pricing/usage data. It lists 84 models,
of which 67 advertise text-generation support. Embedding, reranking, routing,
and realtime-only models are recorded as outside this repair task.

With the existing `AMD_LLM_GATEWAY_KEY` environment variable:

```bash
python3 gateway_sweep.py --root corpus-expanded --packages packages/mi250 \
  --catalog results/gateway-models-20261110.json \
  --output runs/gateway-screen --gateway https://llm-api.amd.com \
  --evaluator-command /path/to/mi250-evaluator.local.json
```

By default, every eligible model receives the same three tasks (`amd001`,
`amd002`, `amd006`), once each, without the reference note. Each model gets up to
three attempts per task. Four models can run concurrently; remote compilation
and test processes use separate files. API failures stop that model's remaining
pilot tasks while the other models continue. A listing is not proof that a
model's endpoint is currently usable.

This is a compatibility and repair pilot. It is separate from the full 48-task,
two-condition experiment. Passing these three tasks does not imply passing the
whole benchmark. `--cases` can select a larger fixed cohort.

The Gateway's Claude route needs a top-level system field, while its Gemini
route requires streaming. The client handles both. Gemini's normalized output
token field omits thinking tokens, so the client uses its native text-plus-thinking
counters when available. Native Claude input counts include cached input tokens.

Use `--resume` only with an unchanged configuration and source. It skips completed
work. An interrupted episode with no final record is preserved and flagged
instead of silently repeating possibly billable model calls. API-failed episodes
are retained; a deliberate retry belongs in a separate recorded run.

## Local checks

```bash
python3 -m unittest discover -s tests -v
python3 audit.py --root corpus-expanded --output results/local-audit.json
```

Tests cover task export, retry limits, compiler feedback, final scoring,
separation of hidden tests, API accounting, and provider request formats.
Their synthetic response fixtures are not LLM repair results.

Use `report_pilot.py --runs RUN1 RUN2 --output results/model-screen` to combine
recorded pilot runs. The report preserves retry history and retains previously
completed task scores, including unsuccessful repairs. An entire model run
invalidated by the documented uppercase C++ fence-parser defect can be replaced
by its corrected run.

API format references:
[Chat Completions](https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create)
and [Responses text generation](https://developers.openai.com/api/docs/guides/text).

## Recorded 72-task evaluation

`evaluate_suite.py` runs the frozen `a5fdf00` task versions on three selected
Gateway deployments, with one episode per task and condition, three proposed
patches, and 16,384 output tokens per response. It verifies the task packages,
definitions, evaluator and reference note against the frozen commit. It runs
operators before L1, then repeats both cohorts with the existing AMD note.

Supply a JSON list of remote-worker command arrays, one per available GPU. The
runner leases a worker exclusively for each test request. API credentials stay
in `AMD_LLM_GATEWAY_KEY` on the local machine.

```bash
python3 evaluate_suite.py --output runs/full-evaluation \
  --commands evaluation-commands.local.json --prepare-only
python3 evaluate_suite.py --output runs/full-evaluation \
  --commands evaluation-commands.local.json --resume
python3 report_evaluation.py --run runs/full-evaluation --output results/full-evaluation
python3 audit_evaluation.py --run runs/full-evaluation \
  --output results/full-evaluation/artifact-audit.json
```

The November 12–13 run encountered a connection outage after 96 completed
episodes. `resume_evaluation.py` archives infrastructure-error or incomplete
episodes, reuses saved model responses and completed GPU reports, and resumes
only pending work. Completed successes and failures are never resampled. Each
recovery has a ledger, source hash, retained error calls, and conservative unknown
billing records where a request was interrupted. The adapter journals new calls
before sending them and stops new episodes when infrastructure failures recur.

```bash
python3 resume_evaluation.py --run runs/full-evaluation \
  --commands evaluation-commands.local.json --label recovery-1 --prepare-only
python3 resume_evaluation.py --run runs/full-evaluation \
  --commands evaluation-commands.local.json --label recovery-1
```

Inspect the generated patch diffs and static review findings alongside numerical
scores. A numerical pass is not a proof of a race-free or performant repair.
The recorded protocol and findings are in
[`results/evaluation-mi250-20261112/`](../results/evaluation-mi250-20261112/).
