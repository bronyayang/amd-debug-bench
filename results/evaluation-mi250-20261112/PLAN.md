# Evaluation protocol

The task definitions, task packages, AMD reference note, repair harness and GPU evaluator are frozen at `a5fdf008bb976378502877021a95bbb0479b1d74`. `manifest.json` records hashes verified against that commit before any scored API calls. Evaluation orchestration and analysis are new files; they do not modify the task definitions or scoring.

Selected Gateway deployment IDs: `gpt-5.3-codex`, `Claude-Sonnet-5-5`, `GPT-oss-120B`. All three completed the prior three-task compatibility pilot. They provide three existing provider routes, with no claim that their Gateway aliases establish official model identity or public pricing. The provider-returned model ID and usage are saved for every response.

Each model receives all 72 tasks once without and once with the existing AMD note: 432 episodes. The stage order is baseline operators (24 tasks), baseline L1 (48), reference operators, reference L1. Episodes have independent conversations. Up to six episodes execute concurrently; each GPU evaluator request leases one device exclusively within this experiment.

Each episode allows at most three proposed patches, 16,384 output tokens per response, and a 300-second API timeout. Temperature and reasoning effort use provider defaults. A correct first visible attempt ends repair; otherwise the model receives only visible compiler/test feedback. Final scoring checks visible plus hidden inputs, with no further model calls. First-attempt success requires the first patch to pass final scoring. The repeated execution policy of the frozen evaluator remains unchanged.

The same request may be retried twice after an API transport error, with every call and unknown possibly billed usage retained. Remote transport errors may be retried twice using the exact candidate and requested split. Incorrect patches and GPU execution failures are scored outcomes, never reasons to retry a model episode. Completed failures are retained on resume. An incomplete episode directory blocks silent replay.

Report final and first-attempt success by model, condition and repair-scope level; visible-pass/hidden-fail cases; attempt counts; token usage; API failures; model latency; and paired changes under the reference condition. Inspect patch diffs for fixes, alternative GPU algorithms and contract violations. No latency threshold is part of correctness scoring.

Dollar cost will remain unknown unless actual Gateway deployment prices are verified; public list prices are not substituted for alias-specific billing. One sample per condition gives descriptive results, not a stable pass probability or causal estimate of note effectiveness. Related task variants are not independent production bugs. Levels remain repair-scope categories regardless of scores.

Environment: cached MI250 node c20-23, pinned image `sha256:c45bc3e84d4c3f6839fdf84a4f4a66958665ab4290c24a1cc3a8dd99375e6a2d`, six devices with about 25.15 GiB free each at preflight. ROCm/Torch versions and 384 backend header hashes match construction validation. A new non-root, network-disabled GPU container uses an isolated directory. API credentials remain local.

OpenAI token accounting reference: https://developers.openai.com/api/docs/guides/token-counting#understand-output-token-counts (fetched November 12, 2026). Output caps include non-visible generated tokens; reported usage, rather than visible source length, is used in analysis.
