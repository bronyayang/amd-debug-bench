# Additional WaveFix model candidates

The live AMD Gateway catalog fetched November 27 at 22:05 PST lists **93 entries,
75 advertising text generation**. The sanitized snapshot is
`gateway-models-20261127.json`. A catalog entry establishes discoverability;
successful full-budget repair requests still need to be checked.

The current frozen 81-task, four-policy comparison contains Sonnet-5-5,
GPT-oss-20B, and Qwen3.8-Flash-Next. The November 10 screening tried all 67
text-generation entries then available on three compact tasks. Sixty models
completed the pilot, and 57 repaired all three. That screening is separate
from the current benchmark and does not predict performance on its operators
or pipelines.

| Candidate, exact Gateway ID | Experimental value | Earlier three-task pilot |
| --- | --- | --- |
| `GPT-oss-120B` | Compare the 20B and 120B variants under the same repair policies. | 3/3 repaired |
| `Gemma-4-31B` | Add another model family and a model near the 20B baseline's scale. | 3/3 repaired |
| `Kimi-K2.7-Code` | Add a coding-focused model family. | 3/3 repaired |
| `DeepSeek-V4-Flash` | Add a further provider/model family. | 3/3 repaired |
| `Claude-Haiku-5-5` | Compare Haiku and Sonnet within the Claude family. | 3/3 repaired |
| `gemini-3.5-flash` | Add a Gemini baseline using the supported streaming adapter. | 3/3 repaired |

Prioritize GPT-oss-120B and Gemma-4-31B for a compact extension, with
Kimi-K2.7-Code as the next addition. Each full four-policy model adds
**324 episodes** (81 tasks × four policies), so two additional models add 648.
Use the existing task definitions, prompts, budgets, hidden-test boundary, and
metrics, with a separately frozen extension manifest. Select models before
observing their full-benchmark scores, and retain unsuccessful outcomes.

The newer catalog also adds GPT-6.2-Astra/Sol, Claude-Fable variants, and
Gemini-4-neon/carbon/hydrogen IDs relative to the earlier snapshot. Those entries
have no evidence in our November 10 pilot. No capability or quality ranking is
inferred from their names alone.

Source for historical outcomes: `model-screen-20261110/models.csv` and
`model-screen-20261110/ANALYSIS.md`. No additional scored evaluation was launched
as part of this catalog check.
