# Experiment ledger

All timestamps are UTC. Append outcomes and preserve failed attempts.

| Time | Experiment | Evidence | Outcome |
|---|---|---|---|
| 2026-10-07, implementation start | Source audit and native HIP harness construction | `cases.py`, `bridge.hip.cpp`, `bench.py`; provenance records | Six controlled mutations specified; GPU validation pending. |
| 2026-10-07, local construction | Build all candidate/control source sets | Initial `build` assertion, followed by corrected successful build | Caught an overbroad inverse string replacement in amd002; fixed reversal to use the edit span. No GPU execution involved. |
| 2026-10-07, local checks | Python compilation, shell syntax, all six mutation/control audits | `results/local-checks.json` | Source controls and visible/withheld/dormant test definitions pass. These are local checks, not HIP compilation or GPU validation. |
| 2026-10-07 06:58--07:07 | SPUR access attempts | Existing interactive session stalled; fresh session exited; bounded verbose retry authenticated to `crsuse2-slog-003.crusoe.amd.com` then reported `Timeout, server ... not responding` | Infrastructure access failure. No GPU job submitted. Archive transfer was attempted but completion could not be confirmed. |
| 2026-10-07, before 07:07:31 | Read-only MI300 fallback check | `Connection timed out during banner exchange`; port 2222 | No remote command or GPU workload ran. |

Each GPU run records an immutable image digest, exact source hashes, compiler
commands/version, hardware identity, worker exit codes, and per-configuration
results. A scheduler or compiler failure is not counted as a successfully
reproduced kernel correctness fault.

## 2026-10-08 expansion

| Experiment | Evidence | Outcome |
|---|---|---|
| Expand native source corpus | `expanded_cases.py`, `case_data.py`, `corpus-expanded/manifest.json` | 48 candidates with explicit shared mechanism/context identifiers; no added generic sanity tasks. |
| HIP cross-compilation of first 40 cases for gfx950 on the MI250 host | `results/compile-gfx950-initial40.json` | 79/80 variants compiled; amd008 healthy source has an ambiguous `__ffsll` overload. No GPU on this host was used. |
| SPUR job 201782, initial six-case attempt | Scheduler stderr: pinned Docker image absent on selected node | Failed before kernel execution. |
| SPUR job 201795, first 40-case GPU cohort | `results/gpu-201795-summary.json`; `corpus-expanded/validation/gpu-201795/` | MI355X/gfx950, 3,186 kernel executions, 36 admitted. amd008/025/026/027 rejected and investigated. |
| Fix construction errors and extend to 48 | Source revisions and retained first-run diagnostics | Explicit HIP overload cast; corrected b32 payload types; effective float-conversion mutation; eight new candidates. |
| Local admission/export integrity checks | `tests/test_evaluator.py`; `results/corpus-audit.json` | Six tests pass; all 48 source triples audited; withheld trigger inputs differ from visible inputs for expanded scalar reference generators. |
| SPUR job 201806, corrected 48-case cohort | `results/gpu-201806-evidence.tar.gz`; `corpus-expanded/validation/gpu-201806/summary.json` | **48/48 admitted**, **3,888 kernel executions**, MI355X/gfx950. `COMPLETED`, exit `0:0`, elapsed `00:04:38`. |
| Export all admitted cases | `packages/amd-baseline/`; `results/corpus-audit.json` | 48 packages pass source/contract/definition gates. No private fixes or held-out tests exported. No LLM evaluation performed. |

## 2026-11-10 approved-project continuation

| Experiment | Evidence | Outcome |
|---|---|---|
| MI250 native validation | `results/mi250-20261110-summary.json`, `results/mi250-20261110-evidence.tar.gz` | 48/48 tasks validated on gfx90a, 3,888 kernel executions; same source mutations and input definitions as MI355X. |
| MI250 task export and audit | `packages/mi250/`, `results/mi250-20261110/audit.json` | All 48 tasks exported with MI250 device metadata and visible execution evidence. |
| LLM-loop and API-client regression checks | `tests/test_harness.py`, `tests/test_model_client.py`, existing export tests | 23 local tests passed; uses synthetic API responses, not model repairs. |
| Remote evaluator integration | `results/mi250-harness-check/` | Broken amd001 rejected and known-fixed amd001 accepted on all inputs. No LLM involved. |
| Gateway model discovery | `results/gateway-models-20261110.json` | 84 listed models; 67 advertise text generation. Internal subscription and pricing fields omitted from saved catalog. |
| Gateway transport development | Client changes and retained pilot runs | Claude requires a native top-level system field; Gemini requires streaming. Its native output counters include thinking tokens omitted by the normalized field. |
| Model-output parser regression | `tests/test_harness.py` | Fixed rejection of uppercase `C++` fence labels. The affected Claude-Sonnet-5 model pilot was invalidated and rerun; earlier responses are preserved. |
| Final harness regression suite | Local unittest output | 30 tests pass, including native Claude, Gemini streaming, token accounting, case-insensitive C++ fences, and retaining scored failures across API retries. |
| MI250 launch SSH transport | Original launch connection returned a transport timeout after the GPU run finished | Independent SSH reads retrieved complete validation results and all worker records; all 48 GPU cases had finished successfully. |
| Three-task model screen and bounded API retries | `results/model-screen-20261110/`, `results/gateway-pilot-evidence-20261110.tar.gz` | All 67 text-generation entries tried; 60 models completed all three tasks, 57 repaired all three. 176/185 completed model-task runs passed final tests. Seven model runs remained incomplete due to API failures. Prior completed scores, including failures, were retained. |
| Harder-tier PR investigation, November 11 | `research/amd-prs-20261111/sources.json` | 14 GitHub searches, 96 distinct results, 20 inspected PRs; 17 source-available and three binary-only. Six initial extraction candidates, no newly admitted GPU tasks. |
| PR-derived trigger conditions | `research/amd-prs-20261111/trigger-results.json` | Three CPU arithmetic/ownership experiments pass. No GPU loads, GPU races, or compiler repairs were executed by these experiments. |
| November 11 MI250 access check | SSH to cached c10-08 destination | Banner-exchange timeout; no GPU workload started. Continued the public-PR investigation locally. |
| Expanded harder-tier source review, November 11 | `research/amd-prs-expanded-20261111/catalog.json` and `README.md` | 20 additional searches, 44 additional PR records reviewed; 64 records total. Selected 31 candidates (13 L2, 18 L3), including the original six. Actual file lists checked against PR changed-file counts; head/merge/blob SHAs and text-patch hashes recorded. No GPU or model runs. |
| Final-patch consistency review | Per-source dispositions and per-candidate qualifications in the expanded catalog | Kept compile-only, binary-only, architecture-dependent and unclear sources separate. Did not count AITER #5480/#4014 based solely on their descriptions; #4673 remains a related alternative to #6661. |

## 2026-11-12 unpruned source research

| Work | Evidence | Outcome |
|---|---|---|
| Broad public source collection | `research/amd-bugs-unpruned-20261111/manifest.json` and per-repository archives | 14,856 records, 11 repositories, 103 complete search leaves; full captured metadata/discussion connections. No pruning or new GPU tasks. |
| Technical source reading | `review-ledger.json`, `DEEP_REVIEW.md`, `DESIGN_MAP.md` in the snapshot | 50 scoped assessments; 44 additional source records and six revisits beyond the historical 64. Full and partial reading distinguished. |
| Original-commit follow-up | AITER #5480 commit history and `5480-original.json` in `followups.jsonl.gz` | Recovered the original quantization dispatch bug obscured by the final branch comparison; supersedes earlier uncertainty without rewriting historical records. |
| Independent author reasoning | `research/author_checks.py`, snapshot `author-checks.json` | Six CPU checks pass for sparse defaults/packing, scale range, scratch alignment, packed bounds and MoE launch units. No GPU or full-operator proof. |
| Collection failures and recovery | Snapshot `collection-history.json`; local resumable cache | Fixed Boolean-query limits, transient search failures, GraphQL payload failures and non-UTF-8 patch handling. Completed metadata and long discussion pagination. |
| REST quota exhaustion | Snapshot collection status | Patch downloader paused at 0/5,000 requests; 9,877 main-archive PR diff slots and further inline-review requests remain pending. No background collector remains. |
| Local regression and artifact checks | Ten collector tests plus existing suite; `archive-audit.json` | 40 local tests pass; archive hashes, exact diff hashes, unique source identities, query coverage and captured discussion counts verified. |


## Operator tasks — 2026-11-12

| Start UTC | Experiment | Evidence | Outcome |
|---|---|---|---|
| 18:57:53 | MI250 operator cohort a1, six candidates, five repeats | `results/operators-mi250-20261112/evidence.tar.gz`, `source-a1.tar.gz` | 900 invocations. Five cases matched expectations. amd052 rejected because two proposed triggering shapes still covered the full padded intermediate. |
| 19:03:11 | Correct amd052 padded test widths; retain original attempt | a2 in the same evidence archive; `source-a2-update.tar.gz` | 150 invocations, all expected behaviors matched. Healthy and restored passed 50/50 each. |
| 19:06:02 | Validate final amd051/054 sources after removing unused mutation artifacts | a3 in the same archive; `source-a3-update.tar.gz` | 300 invocations, both admitted. Actual hipCUB/rocPRIM scan failed all 30 misaligned calls with changing error counts; all working/restored calls passed. |
| After a3 | Remote repair-interface integration | `results/operators-mi250-20261112/integration/` | Healthy/faulty scan scored correctly over 20 invocations each. Original amd001 healthy passed four launches. No model calls. |
| Delivery | Package six final tasks using their exact passing runs; audit and local tests | `packages/mi250-operators/`, cohort and audit JSONs, `local-tests.txt` | 900 selected validation invocations; 1,350 including preserved construction attempts. 49 local tests pass. Proposed L2/L3 difficulty remains unmeasured. |

## MI250 queue expansion — November 12

`results/queue-mi250-20261112/` preserves source snapshots and a1–a4 records.
a1 exposed an evaluator regression before operator invocation. a2 validated all
24 operators (3,600 invocations); a3 rechecked the final amd059 source (150);
a4 rechecked final amd065/072 packages after removing accidental repair clues
(300). Selected final evidence has 3,600 invocations; all attempted construction
runs total 4,050. Remote protocol checks add 56 operator invocations and four
legacy kernel executions. No LLM API or performance runs were performed.
