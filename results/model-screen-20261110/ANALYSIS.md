# What the pilot establishes

The benchmark and repair loop run on MI250. All 48 injected faults reproduce on
this GPU with the same kernel sources and test inputs previously used on MI355X.
The model pilot then exercised the full path from a model request to a compiled
patch and an independent final check.

The Gateway catalog contained 84 entries. We tried all 67 that advertised text
generation. Of those, 60 completed the three-task pilot, and 57 repaired all
three tasks. There were 176 successful repairs across 185 completed model-task
runs. Seven model runs remained incomplete because of API failures; their
unattempted tasks do not count as failed repairs. The other 17 catalog entries
advertised embeddings, reranking, routing, or realtime-only interfaces.

## Examples from the actual patches

- **A missed AMD rule:** Phi-4's final `amd001` patch still stored a 64-lane ballot
  in `uint32_t`. It continued to lose predicates in the upper half of the wave.
- **A repair that introduces another indexing error:** DeepSeek-R1-Distill-Llama-8B
  replaced the broken lane permutation in `amd002` with `out[tid] = x[src]`.
  It omitted the row base, so rows after the first read the wrong data.
- **A functional rewrite:** GPT-4o repaired `amd002` using ordinary indexed GPU
  loads. This satisfies the operation contract, but it is a different kind of
  repair from correcting the intrinsic's byte address. The pilot measures
  functional correctness; it does not measure kernel performance or prove that
  a model correctly diagnosed the original instruction.
- **No patch within the response budget:** Kimi-K2.6 returned no code before the
  4,096-output-token limit on `amd001` and `amd002`. This is a failure under the
  tested budget, not evidence that the model could never solve those tasks.

Many successful repairs needed only one attempt. These three tasks appear easy
for most of the models that completed the pilot. They cover a ballot-width bug,
a lane-address bug, and a buffer-range bug; the latter two implement the same
gather operation. Their results should not be extrapolated to the other 45 tasks.

## Harness issues found and fixed

The generic Gateway chat route rejected Claude system messages; Claude's native
route requires the system prompt in a separate field. Gemini's Gateway route
requires streaming. The adapter now handles both formats and includes Gemini's
thinking tokens in output usage, which the Gateway's normalized field omitted.

The first code-block parser also rejected uppercase `C++` fence labels. That
was a harness defect. A regression test now covers it, and the affected
Claude-Sonnet-5 model pilot was invalidated and rerun in full. Original responses
and failed runs remain in the archive.

API-only retries are recorded separately. If an API failed after earlier tasks
were scored, the report retains those earlier scores, including unsuccessful
repairs. It never selects a better retry result for an already scored task.
Elapsed times include concurrent requests and GPU checking; this pilot is not
a controlled latency comparison.

## Remaining evaluation

Run the full 48 tasks with the finalized harness, then compare the same model
and settings with and without the AMD reference note. Report success by bug
group, response and token costs, and examples of failed repairs. This pilot
provides working infrastructure and exploratory evidence; it is separate from
that final experiment.

## Evidence

- `models.csv` and `summary.json`: per-model results and the complete selection history.
- `../gateway-pilot-evidence-20261110.tar.gz`: prompts, responses, patches, visible
  feedback, final test reports, configurations, and exact source snapshots for
  the initial, provider-corrected, parser-corrected, and API-retry runs.
- `../gateway-gpu-evidence-20261110.tar.gz`: remote compiler/worker reports and
  source files. Compiled caches are omitted; the source and compiler information
  support recompilation.
- `../mi250-20261110-evidence.tar.gz`: the separate 48-task GPU validation.
