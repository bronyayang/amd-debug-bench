# WaveFix model roster and progress

Snapshot: **2026-11-28T07:23:51.485722+00:00**. Hardware: **MI250 only**.

New sweep: **1,091/22,032 completed**, 48 active, 13 rejected requests left unscored, and 21 transport-failed episodes left unresolved.
Original panel: **755/972 completed** at 2026-11-28T07:22:59.326496+00:00.
Combined: **1,846/23,004 completed** across 71 Gateway deployment IDs.

Every model has 324 scheduled episodes: 81 tasks x four information policies. A queued model may have no request in flight at this instant. A paused model can still have an earlier request draining. Completed means scored, not necessarily repaired successfully.
Gateway IDs do not establish distinct underlying model weights. Phi-4 uses a separate 4,096-output-token budget; the others use 16,384.

## Existing panel

| Gateway model ID | Completed / scheduled | Active | State |
|---|---:|---:|---|
| Claude-Sonnet-5-5 | 324/324 | 0 | complete |
| GPT-oss-20B | 324/324 | 0 | complete |
| Qwen3.8-Flash-Next | 107/324 | 2 | running |

## Additional models

| Family | Gateway model ID | Completed / scheduled | Active | State |
|---|---|---:|---:|---|
| Claude | Claude-Fable-5 | 18/324 | 1 | running |
| Claude | Claude-Fable-5-1 | 18/324 | 1 | running |
| Claude | Claude-Fable-5-2 | 15/324 | 2 | running |
| Claude | Claude-Haiku-4-5 | 18/324 | 1 | running |
| Claude | Claude-Haiku-5-5 | 18/324 | 1 | running |
| Claude | Claude-Opus-4-5 | 19/324 | 0 | queued |
| Claude | Claude-Opus-4-6 | 18/324 | 0 | queued |
| Claude | Claude-Opus-4-8 | 18/324 | 1 | running |
| Claude | Claude-Opus-5 | 15/324 | 0 | queued |
| Claude | Claude-Opus-5-5 | 18/324 | 0 | queued |
| Claude | Claude-Sonnet-4-5 | 18/324 | 1 | running |
| Claude | Claude-Sonnet-4-6 | 18/324 | 1 | running |
| Claude | Claude-Sonnet-5 | 15/324 | 1 | running |
| DeepSeek | DeepSeek-Coder-6.7B | 16/324 | 2 | running |
| DeepSeek | DeepSeek-R1-Distill-Llama-8B | 17/324 | 1 | running |
| DeepSeek | DeepSeek-R1-Distill-Qwen-14B | 0/324 | 0 | paused |
| DeepSeek | DeepSeek-V4-Flash | 19/324 | 0 | queued |
| DeepSeek | DeepSeek-V4-Pro | 18/324 | 0 | queued |
| DeepSeek | DeepSeek-V4.1-Flash | 19/324 | 0 | queued |
| GLM | GLM-5.3-Flash | 0/324 | 0 | paused |
| GPT | gpt-4.1 | 18/324 | 0 | queued |
| GPT | gpt-4o | 19/324 | 0 | queued |
| GPT | gpt-5 | 18/324 | 1 | running |
| GPT | gpt-5-chat | 18/324 | 0 | queued |
| GPT | gpt-5-codex | 18/324 | 1 | running |
| GPT | gpt-5-mini | 19/324 | 0 | queued |
| GPT | gpt-5-nano | 19/324 | 0 | queued |
| GPT | gpt-5.1 | 18/324 | 1 | running |
| GPT | gpt-5.1-codex | 17/324 | 1 | running |
| GPT | gpt-5.1-codex-max | 18/324 | 1 | running |
| GPT | gpt-5.2 | 18/324 | 1 | running |
| GPT | gpt-5.2-codex | 18/324 | 1 | running |
| GPT | gpt-5.3-chat | 18/324 | 0 | queued |
| GPT | gpt-5.3-codex | 18/324 | 0 | queued |
| GPT | gpt-5.4 | 17/324 | 0 | queued |
| GPT | gpt-5.4-mini | 18/324 | 1 | running |
| GPT | gpt-5.4-nano | 18/324 | 1 | running |
| GPT | gpt-5.5 | 19/324 | 0 | queued |
| GPT | gpt-5.6-luna | 18/324 | 0 | queued |
| GPT | gpt-5.6-sol | 18/324 | 1 | running |
| GPT | gpt-5.6-terra | 19/324 | 0 | queued |
| GPT | gpt-6-astra | 19/324 | 0 | queued |
| GPT | gpt-6-luna | 19/324 | 0 | queued |
| GPT | gpt-6-sol | 19/324 | 0 | queued |
| GPT | gpt-6.1-sol | 18/324 | 1 | running |
| GPT | GPT-6.1-Terra | 19/324 | 0 | queued |
| GPT | GPT-6.2-Astra | 19/324 | 0 | queued |
| GPT | GPT-6.2-Sol | 19/324 | 0 | queued |
| GPT | GPT-oss-120B | 17/324 | 1 | running |
| Gemini | gemini-3.5-flash | 17/324 | 2 | running |
| Gemini | gemini-3.5-flash-lite | 18/324 | 1 | running |
| Gemini | gemini-3.6-flash | 18/324 | 1 | running |
| Gemini | gemini-3.7-flash | 17/324 | 1 | running |
| Gemini | gemini-3.8-flash | 18/324 | 1 | running |
| Gemini | gemini-4-argon | 18/324 | 1 | running |
| Gemini | gemini-4-carbon | 9/324 | 2 | running |
| Gemini | gemini-4-hydrogen | 18/324 | 1 | running |
| Gemini | gemini-4-neon | 12/324 | 2 | running |
| Gemma | Gemma-4-31B | 17/324 | 1 | running |
| Grok | Grok-4.3 | 18/324 | 1 | running |
| Grok | Grok-4.6 | 6/324 | 1 | running |
| Grok | Grok-4.7 | 2/324 | 1 | running |
| Kimi | Kimi-K2.6 | 16/324 | 1 | running |
| Kimi | Kimi-K2.7-Code | 17/324 | 1 | running |
| Kimi | Kimi-K3.1-Pro | 18/324 | 1 | running |
| Llama | Llama-4-Maverick-17B | 1/324 | 2 | running |
| Phi | Phi-4 | 5/324 | 1 | running |
| Phi | Phi-4-reasoning | 1/324 | 1 | paused |

Paused after repeated API failures: DeepSeek-R1-Distill-Qwen-14B, GLM-5.3-Flash, Phi-4-reasoning.
Four additional catalog endpoints (o1-mini, o3, o3-pro, o4-mini) returned HTTP 410 during connectivity checks and are outside the scheduled 71-model panel.

This is a saved checkpoint. Read current local progress with `python3 -m multi_model.status --models`.
