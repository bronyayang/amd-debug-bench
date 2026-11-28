# Qwen withdrawn at the user's request

At **08:37 UTC on November 28**, the user requested removing
`Qwen3.8-Flash-Next` or replacing it with a normal Qwen model. Its verified
supervisor and driver were stopped. **122 completed episodes and 1,539 artifacts**
are preserved, including two interrupted requests whose responses and billing
remain unknown. No JSON artifact was partially written at the stop check.
Original journals, successes, failures, and empty responses remain unchanged.

A fresh authenticated account-catalog check found the same 93 entries. Its only
Qwen-related entries were the withdrawn deployment, `Qwen3-Embedding-4B`, and
`DeepSeek-R1-Distill-Qwen-14B`. The embedding model cannot do these repair tasks,
and the DeepSeek distillation is not treated as an ordinary Qwen replacement.
No extra model inference calls were made. The course comparison therefore
continues with **seven models and 2,268 episodes**.

The withdrawal happened after observing the model's outputs and latency. It is
an explicit change to the reported model selection, not a blind selection or
an erasure of its negative results. The frozen eight-model manifests remain
intact. [The selection record](../panel.json) defines the current reporting scope;
the other seven models keep their original tasks, prompts, settings, and results.

The exact Qwen evaluator container on **c11-23 GPUs 0–3** was removed only after
`docker top` showed its sole remaining process was `sleep`. Its mounted workspace
is retained. The five-model controller and both of its evaluator containers were
left running. The overnight observer was briefly stopped to update selection
and resumed with its original deadline.

- [Stop receipt](stop.json), [artifact hashes](preserved-artifacts.json), and [cleanup receipt](cleanup.json)
- [Fresh catalog check](catalog-check.json)
- `progress-at-stop.json` and `supervisor-before.json`: historical controller snapshots
- `monitor-before-*`: historical monitor snapshots before the scope change
- `monitor-restart.json`: updated observer source and service verification

Use `python3 -m multi_model.panel` for current progress. Do not resume Qwen's old
controller or count its remaining cells toward the seven-model finish estimate.
