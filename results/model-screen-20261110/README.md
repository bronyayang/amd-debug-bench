# Gateway repair pilot on MI250

Models tried: **67**. Tasks: `amd001`, `amd002`, `amd006`.

**60 models** completed all 3 tasks; **57** repaired all 3.
Across completed model-task runs, **176/185** final patches passed the supplied and additional tests.

Each task allows three candidate patches and 4,096 requested output tokens per response. All runs use MI250, without the reference note. Model settings otherwise use provider defaults.

API retries appear in the history. Runs affected by the documented C++ fence-parser defect are invalidated and rerun in full for that model. Other scored model failures are never replaced by a retry. When a retry follows a partially completed run, earlier completed task scores are retained. API errors and unattempted tasks do not count as failed kernel repairs. Token columns describe the selected task runs; missing usage is unknown. Transport probes and earlier rejected API requests are outside these columns. Elapsed time includes concurrent model calls and GPU checking; it is not kernel performance.

This pilot checks compatibility and exercises the repair loop. It does not measure success on all 48 bugs, the effect of the AMD note, or reliability on production kernels.

| Model | Fixed / completed | API errors | Attempts | Input tokens | Output tokens |
|---|---:|---:|---:|---:|---:|
| Claude-Haiku-4-5 | 3 / 3 | 0 | 6 | 59165 | 2946 |
| Claude-Haiku-5-5 | 3 / 3 | 0 | 3 | 30360 | 3184 |
| Claude-Opus-4-5 | 3 / 3 | 0 | 3 | 28346 | 1602 |
| Claude-Opus-4-6 | 3 / 3 | 0 | 4 | 39504 | 1827 |
| Claude-Opus-4-8 | 3 / 3 | 0 | 3 | 30354 | 1121 |
| Claude-Opus-5 | 3 / 3 | 0 | 3 | 30354 | 3166 |
| Claude-Opus-5-5 | 3 / 3 | 0 | 3 | 30360 | 1339 |
| Claude-Sonnet-4-5 | 3 / 3 | 0 | 3 | 28346 | 1464 |
| Claude-Sonnet-4-6 | 3 / 3 | 0 | 4 | 39609 | 1995 |
| Claude-Sonnet-5 | 3 / 3 | 0 | 3 | 30354 | 2136 |
| Claude-Sonnet-5-5 | 3 / 3 | 0 | 3 | 30360 | 1430 |
| DeepSeek-Coder-6.7B | 0 / 1 | 1 | 4 | unknown | unknown |
| DeepSeek-R1-Distill-Llama-8B | 2 / 3 | 0 | 7 | 69494 | 9654 |
| DeepSeek-R1-Distill-Qwen-14B | 0 / 0 | 1 | 1 | unknown | unknown |
| DeepSeek-V4-Flash | 3 / 3 | 0 | 5 | 41235 | 3739 |
| DeepSeek-V4-Pro | 3 / 3 | 0 | 4 | 31428 | 1429 |
| DeepSeek-V4.1-Flash | 3 / 3 | 0 | 4 | 31161 | 1588 |
| GLM-5.3-Flash | 0 / 0 | 1 | 1 | unknown | unknown |
| GPT-6.1-Terra | 3 / 3 | 0 | 3 | 26199 | 363 |
| GPT-oss-120B | 3 / 3 | 0 | 3 | 26376 | 5516 |
| GPT-oss-20B | 3 / 3 | 0 | 4 | 34422 | 8216 |
| Gemma-4-31B | 3 / 3 | 0 | 3 | 32876 | 1202 |
| Grok-4.3 | 3 / 3 | 0 | 4 | 37974 | 693 |
| Grok-4.6 | 3 / 3 | 0 | 3 | 26892 | 762 |
| Grok-4.7 | 3 / 3 | 0 | 3 | 26892 | 653 |
| Kimi-K2.6 | 1 / 3 | 0 | 9 | 79059 | 35789 |
| Kimi-K2.7-Code | 3 / 3 | 0 | 3 | 26190 | 10503 |
| Kimi-K3.1-Pro | 3 / 3 | 0 | 3 | 26442 | 3333 |
| Llama-4-Maverick-17B | 0 / 1 | 1 | 5 | unknown | unknown |
| Phi-4 | 2 / 3 | 0 | 5 | 44061 | 2082 |
| Phi-4-reasoning | 0 / 2 | 1 | 8 | unknown | unknown |
| Qwen3.8-Flash-Next | 0 / 1 | 1 | 5 | unknown | unknown |
| gemini-3.5-flash | 3 / 3 | 0 | 3 | 32822 | 9041 |
| gemini-3.5-flash-lite | 3 / 3 | 0 | 4 | 43051 | 989 |
| gemini-3.6-flash | 3 / 3 | 0 | 7 | 77925 | 24575 |
| gemini-3.7-flash | 3 / 3 | 0 | 3 | 32822 | 7448 |
| gemini-3.8-flash | 3 / 3 | 0 | 6 | 69723 | 18405 |
| gemini-4-argon | 3 / 3 | 0 | 3 | 32872 | 1609 |
| gpt-4.1 | 3 / 3 | 0 | 4 | 35230 | 2254 |
| gpt-4o | 3 / 3 | 0 | 4 | 35717 | 2138 |
| gpt-5 | 3 / 3 | 0 | 3 | 26199 | 2960 |
| gpt-5-chat | 3 / 3 | 0 | 3 | 26199 | 812 |
| gpt-5-codex | 3 / 3 | 0 | 3 | 26199 | 4242 |
| gpt-5-mini | 3 / 3 | 0 | 3 | 26199 | 1627 |
| gpt-5-nano | 3 / 3 | 0 | 3 | 26199 | 2517 |
| gpt-5.1 | 3 / 3 | 0 | 3 | 26199 | 1689 |
| gpt-5.1-codex | 3 / 3 | 0 | 4 | 34192 | 8047 |
| gpt-5.1-codex-max | 3 / 3 | 0 | 6 | 52539 | 17955 |
| gpt-5.2 | 3 / 3 | 0 | 3 | 26199 | 1622 |
| gpt-5.2-codex | 3 / 3 | 0 | 3 | 26199 | 2148 |
| gpt-5.3-chat | 3 / 3 | 0 | 3 | 26199 | 808 |
| gpt-5.3-codex | 3 / 3 | 0 | 3 | 26199 | 626 |
| gpt-5.4 | 3 / 3 | 0 | 3 | 26199 | 714 |
| gpt-5.4-mini | 3 / 3 | 0 | 4 | 35086 | 947 |
| gpt-5.4-nano | 3 / 3 | 0 | 4 | 35160 | 1268 |
| gpt-5.5 | 3 / 3 | 0 | 3 | 26199 | 3198 |
| gpt-5.6-luna | 3 / 3 | 0 | 3 | 26199 | 2085 |
| gpt-5.6-sol | 3 / 3 | 0 | 3 | 26199 | 1196 |
| gpt-5.6-terra | 3 / 3 | 0 | 3 | 26199 | 1200 |
| gpt-6-astra | 3 / 3 | 0 | 3 | 26199 | 754 |
| gpt-6-luna | 3 / 3 | 0 | 3 | 26199 | 2492 |
| gpt-6-sol | 3 / 3 | 0 | 3 | 26199 | 654 |
| gpt-6.1-sol | 3 / 3 | 0 | 3 | 26199 | 744 |
| o1-mini | 3 / 3 | 0 | 3 | 26199 | 5685 |
| o3 | 3 / 3 | 0 | 3 | 26199 | 4904 |
| o3-pro | 0 / 0 | 1 | 1 | unknown | unknown |
| o4-mini | 3 / 3 | 0 | 3 | 26199 | 2297 |
