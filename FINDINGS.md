# Findings and proposal validation

## Six operator tasks delivered — 2026-11-12

- `operators/README.md` and `packages/mi250-operators/` describe the first six
  source-grounded operator tasks, amd049–amd054. Five are HIP adaptations;
  amd054 exercises the installed hipCUB/rocPRIM scan. Proposed L2/L3 difficulty
  is unmeasured. No new LLM or performance result is claimed.
- All six final tasks passed MI250/gfx90a validation on c20-23. Each has four
  visible and six held-out configurations, five repeats, and three variants:
  900 operator invocations in the selected evidence. Healthy/restored passed
  600/600; faulty behavior matched all expected triggering/benign conditions.
- The actual scan backend failed 30/30 final misaligned invocations, with
  47,360–588,800 incorrect elements and changing error locations/counts. All
  healthy/restored configurations passed, including the same caller offsets.
  The image and 384 hipCUB/rocPRIM header hashes are recorded for reproduction.
- amd052 initially had two purported failing shapes that rounded up to full
  producer coverage. That definition was rejected. Corrected padded widths
  expose the omitted tail; both original and corrected evidence are retained.
  Finite stale scratch with zero padding weights is a deliberate passing case;
  NaN scratch exposes the same unwritten tail numerically.
- Final task packaging removed unused-variable artifacts from two mutations
  and revalidated those exact files. Total construction validation was 1,350
  operator invocations. Remote-interface checks separately verified a healthy
  and faulty scan (20 invocations each) and an original kernel (four launches).
- The model scorer checks workspace guards for operator submissions, and
  both local/remote repair evaluators repeat the scan tests five times. The
  original 48 task definitions still match their existing corpus manifest.
- Evidence and per-task run mapping are in `results/operators-mi250-20261112/`.
  The local suite passes 49 tests. No GPU driver, package, or allocator setting
  was changed; the benchmark container used one visible GCD and bounded memory.

## Approved project: MI250 and repair harness — 2026-11-10

- The saved node-access inventory was used without repeating Conductor discovery.
  The first candidate was occupied; a second node had idle GPUs. The benchmark
  used one MI250 GPU in a separate directory and container.
- The only benchmark runtime change needed for MI250 was accepting `gfx90a`.
  All 48 existing source mutations reproduced without changing the kernels or
  test inputs: 3,888 executions, all original/restored checks passing.
- Added an LLM repair loop with up to three proposed patches, visible compiler
  and execution feedback, and one final check on supplied plus additional inputs.
  Correct source and hidden tests are never included in model requests.
- Added Chat Completions and Responses clients and a remote GPU adapter. The
  model API credential stays local; only candidate source and a test request
  are sent to the GPU machine. API and remote-transport failures are separate
  from incorrect model patches. The final local regression suite has 30 passing tests.
- Gateway discovery returned 84 models, including 67 with text-generation
  capability. The remaining models advertise embeddings, reranking, routing,
  or realtime-only interfaces. A catalog entry alone does not establish current
  endpoint compatibility. The three-task Gateway repair pilot is recorded
  separately from the full benchmark evaluation.
- Live calls exposed two provider differences: Claude requires a top-level system
  field, and Gemini requires streaming through the Gateway. The client supports
  both and includes Gemini thinking tokens in output usage. Early API-format
  failures are preserved separately from corrected runs.
- The first fence parser incorrectly rejected uppercase `C++`. A regression
  test now covers this, and the affected Claude-Sonnet-5 model pilot was
  invalidated and rerun. Genuine model repair failures are retained; API retries
  cannot replace scores already obtained on completed tasks.
- Final pilot: all 67 text-generation model entries were tried. 60 completed
  all three tasks, and 57 repaired all three. Across completed model-task runs,
  176 of 185 final patches passed all checks. Seven model runs remained incomplete
  because of API failures; there were no remote-evaluator errors.
- Most completed models solve these three simple tasks readily. Some repair an
  AMD intrinsic; others replace it with ordinary GPU indexing. Observed failures
  include keeping a truncated ballot mask, dropping a row offset, producing no
  source before the output-token limit, and malformed responses. These pilot
  results do not establish performance on the full 48-case benchmark.

## Harder-tier investigation — November 11, 2026

- Searched merged AMD kernel PRs across AITER, CK, rocPRIM, rocWMMA, Triton,
  and rocm-libraries. Fourteen searches returned 96 distinct PR URLs; 20 PRs
  were inspected, including 17 with text patches and three binary-only updates.
- The useful difficulty comes from operator context and interacting assumptions,
  not necessarily multiple injected bugs. The proposed tiers are local repair,
  operator repair, and interaction repair.
- Selected six initial source-derived extraction candidates: CK #3564/#3326,
  rocPRIM #348, AITER #6661, rocWMMA #501, and CK #323. No new GPU-admitted tasks
  or hard-tier model results are claimed. Some exact upstream paths require
  newer architectures or harness capabilities beyond contiguous int32 kernels.
- Three CPU trigger experiments demonstrate strided-span route disagreement,
  duplicate padding-row ownership, and an additive/XOR address mismatch. They
  establish input conditions, not GPU fault reproduction. See
  [the research record](research/amd-prs-20261111/README.md).

## Expanded harder-tier candidates — November 11, 2026

- Expanded from six to **31 candidates: 13 proposed L2 and 18 proposed L3**.
  Reviewed 44 additional PR records, for 64 total. The expansion used 20
  additional GitHub searches and follow-up PR reads. See the
  [full catalog](research/amd-prs-expanded-20261111/README.md).
- New operator contexts include quantization, grouped GEMM, RMSNorm, transpose,
  mHC reductions, segmented top-k, MoE sorting/routing, and attention backward.
  Preserve whole operators and producer/consumer stages during extraction;
  longer files alone do not establish greater difficulty.
- The strongest direct AMD components include DPP lane participation, buffer
  bounds and address ranges, cooperative fragments, and LDS/peer-memory ordering.
  Many layout, masking, rounding, and routing errors are general faults found
  in AMD implementations, not AMD-exclusive semantics.
- Checked final diffs against PR descriptions. Excluded AITER #5480's claimed
  group-size regression from the main pool because the final old branch already
  handles that group size. AITER #4014's claimed over-read also needs additional
  evidence. AITER #2890's selected final change is the end_sync mode, not the
  extra scope/fence changes discussed in its body. These qualifications are saved.
- Kept compile-only gfx90a INT8 MFMA type checking and wave32 build fixes outside
  the runtime pool. Native gfx1250/RDNA paths and binary-only fixes are reserves
  or inspirations. The graph-semaphore candidate has a source wrapper but needs
  a source-consumer adaptation; one selected allreduce candidate needs multiple GPUs.
- Reproduction effort varies substantially. CK #3625 reports roughly one failure
  in 8,000–10,000 runs on one machine, making it a high-risk extraction candidate.
  Begin with concrete single-GPU numerical/metadata triggers and extend the
  harness only as each case requires.
- **No new GPU executions or LLM repair runs occurred in this expansion.** The
  runnable benchmark remains 48 tasks. Candidate tiers await model calibration.

## Status at implementation start

The generic Triton pilot is validated, but does not by itself establish an AMD
benchmark. This separate repository implements native HIP cases and the evaluator
needed to test whether the proposed AMD corpus is practical.

Six candidate mutations have been specified:

| ID | Mechanism | Family | Status |
|---|---|---|---|
| amd001 | 64-bit ballot narrowed to 32 bits | Wave collectives | Awaiting GPU validation |
| amd002 | Byte scaling removed from ds_bpermute address | Lane permutation | Awaiting GPU validation |
| amd003 | readfirstlane applied to a varying gather index | Lane uniformity | Awaiting GPU validation |
| amd004 | Upper-half stage omitted from reduction | Wave collectives | Awaiting GPU validation |
| amd005 | Subgroup ballot base shift omitted | Wave collectives | Awaiting GPU validation |
| amd006 | Buffer descriptor range supplied in elements instead of bytes | Buffer descriptors | Awaiting GPU validation |

The three collective mutations are related. Report six mutations in four groups,
not six unrelated bug families. Seeds and launch repetitions are test conditions.
These are controlled synthetic defects inspired by implementation constraints;
the referenced current CK/AITER source is not being declared faulty.

The original production attention defect remains a separate case study. The
buffer-range unit error above is a new, bounded synthetic case; it is not a
reproduction of the production signed-address overflow.

## Questions this validation must resolve

1. Do all healthy kernels compile and agree with independent CPU references?
2. Does every mutation fail for its intended reason, with benign controls passing?
3. Are the outcomes stable and cheap enough for repeated repair trials?
4. Can public evidence be exported without the private mutation or test answers?

Successful validation supports corpus feasibility only. Repair success, the effect
of AMD documentation, and generalization across operators remain unmeasured.

## Implementation findings — 2026-10-07

- All six candidate/control sets generate successfully and contain both exposed
  and withheld triggers plus dormant controls. The healthy and restored sources
  are byte-identical. Python and shell syntax checks pass.
- The initial mutation-reversal implementation replaced every occurrence of the
  shortened token `src`, corrupting unrelated identifiers for amd002. The local
  build assertion caught this before any GPU submission. Reversal now uses the
  recorded edit span, and all six cases pass the source audit.
- Worker processes have a 150-second limit and HIP compilation has a 90-second
  limit. Failed processes and expected wrong outputs are recorded separately.
  Repeated-output stability uses a full output hash, not only mismatch counts.
- Exports require an admitted GPU result and the same candidate-source hash.
  No native AMD case has been admitted or exported yet.
- The shared AMD reference note is drafted. It is development material, not a
  frozen evaluation condition. A scored agent loop is still to be implemented.

## GPU access blocker

The old SPUR shell stopped responding reliably. A fresh authenticated connection
also timed out before a usable shell. The configured MI300 fallback then timed
out during SSH banner exchange. No GPU job was submitted; remote file-transfer
completion is unconfirmed. This prevents compilation/execution verification of
the new HIP sources, so the six status rows above remain pending.

Next: restore cluster access, transfer/verify this repository, run the bounded
one-GPU suite, fix any actual compile or runtime failures, then export only cases
that satisfy the admission checks. The generic Triton pilot's earlier successful
GPU run is separate evidence and does not validate these native HIP kernels.

## Expansion and first native GPU results — 2026-10-08

- The requested expansion now contains 48 source candidates, including ballots,
  prefix scans, shuffle boundaries, hardware lane counters, scalar/vector raw
  buffers, packed integer arithmetic, packed byte layouts, multiple waves, and
  AMD DPP operations. The catalog records shared mechanism/context labels.
- These are compact synthetic kernels. Case count is not a claim of independent
  fault families, production failures, or difficult LLM tasks. LLM difficulty
  remains unmeasured.
- The configured MI250 host is reachable and has ROCm 7.1.2's HIP compiler, but
  its AMD kernel driver is unavailable. Cross-compilation there succeeded for
  79 of the first 80 healthy/faulty variants. This is compilation evidence only.
- SPUR access works through an interactive SSH shell. SFTP transfers also work.
  Direct remote-command SSH is rejected by this gateway. An initial long input
  line exceeded the interactive shell's line limit; no source files were written
  by that failed transfer. SFTP now avoids this limit.
- Job 201782 failed before any kernel execution because the selected node did
  not have the pinned container image. Job 201795 subsequently ran on MI355X
  node `crsuse2-m2m-212` using that image.
- The first 40-case GPU cohort admitted **36 cases**, including all original six,
  over **3,186 kernel executions**. The summary and rejected outcomes are retained
  in `results/gpu-201795-summary.json` and the run's evidence directory.
- Case amd008's healthy source used `__ffsll(uint64_t)`, ambiguous between HIP's
  signed/unsigned long-long overloads. An explicit unsigned-long-long cast fixes
  the healthy template while preserving the injected 32-bit narrowing fault.
- Cases amd025/026 exposed an incorrect construction assumption: the tested
  `raw_buffer_store_b32` API consumes integer payload bits, not a float argument.
  The healthy stores now pass uint32 payloads. Case amd027's first mutation was
  ineffective because the raw load already returned an integer; its explicit
  erroneous float reinterpretation now represents the intended conversion fault.
- Admission correctly rejected all four cases instead of labeling compiler
  errors, invalid healthy controls, or an untriggered mutation as reproduced bugs.
- Eight additional cases introduce DPP controls/masks, wave consensus, a maximum
  reduction, and vector-buffer stride semantics. The corrected full 48-case
  cohort was submitted as job 201806; its completed result is recorded below.
- Export now binds the source, contract, test definitions, and reference code to
  the selected validation run. Six local integrity tests verify rejection of
  stale/tampered evidence and prevent mixing evidence from different runs.

## Completed 48-case validation — 2026-10-08

- Job **201806** admitted **48/48 cases** on MI355X/gfx950, with **3,888 kernel
  executions**. The job completed with scheduler status `COMPLETED`, exit `0:0`,
  and elapsed time `00:04:38`.
- Each case has four visible and five withheld configurations. Three launches
  per configuration and three source variants give 81 executions per case.
  Every healthy and restored test passed, and all mutations matched their
  declared failing/benign patterns with stable full-output hashes.
- The eight new DPP/consensus/reduction/vector-buffer cases all passed admission,
  as did the four corrected construction failures from the first cohort.
- All 48 agent task packages were exported through the source/contract/definition
  hash gates. Packages contain exactly `kernel.hip`, `contract.json`, `TASK.md`,
  `failure.json`, and `device.json`; correct source and withheld tests remain
  outside them.
- Evidence is preserved in `results/gpu-201806-evidence.tar.gz`, including the
  exact source snapshot, environment, scheduler status, and all per-variant
  reports. `results/CATALOG.md` lists the complete admitted corpus.
- Admission validates the injected faults and their known corrections. It is
  not an LLM debugging success rate. No model-generated repair has been scored.

## Broad source research — 2026-11-12

- The unpruned research snapshot retains 14,856 PR/issue search records from
  11 repositories. All 103 search leaves, all record metadata, and all captured
  issue-comment and PR-review-summary connections completed. These records
  include irrelevant and uncertain matches for later pruning; they are not
  14,856 verified AMD bugs.
- `research/amd-bugs-unpruned-20261111/review-ledger.json` records 50 scoped
  technical assessments: 44 new to the previous 64-record review and six
  revisited. Read scope is explicit, including body-only and partial-patch
  investigations. `DEEP_REVIEW.md` records mechanisms, evaluation implications,
  hardware requirements, upstream measurements and unresolved evidence.
- Original commit history resolves AITER #5480's earlier apparent inconsistency.
  The original fix selects valid per-thread quantization chunks for group size
  32 in the 4096 < width <= 6144 dispatch band. A later merge obscured the bug
  in the final PR comparison. The previous catalog remains historical; its
  uncertainty on this source is superseded by the new original-commit evidence.
- Newly traced mechanisms include MI250X scratch-alignment scan corruption,
  incorrect scalar-memory wait counters, packed FP64 epilogue scaling, several
  distinct LDS reuse/completion edges, MoE producer/consumer coverage, sparse
  metadata/type erasure, and scale-product overflow before finite outputs.
  Native support and adaptations are distinguished in `DESIGN_MAP.md`.
- Source and oracle review found tests that encoded a sparse-compression bug,
  output tolerances that missed reported corruption, and memory faults whose
  numerical outputs could remain correct. Six independent CPU reasoning checks
  demonstrate selected arithmetic/contract pitfalls; no GPU access, race or
  full upstream operator is reproduced by those checks.
- The archive contains 2,769 diff responses, 26 file-patch fallbacks and 88
  follow-up responses. Five diff responses need changed-file-count reconciliation;
  five have an unavailable-diff record and 9,877 main-archive PR diff slots
  remain uncollected. REST quota exhaustion paused patch and inline-review
  downloads. No collector is left running; the cache is resumable.
- Collection tooling preserves historical excluded records, paginates beyond
  GitHub's result cap, retries incomplete searches, splits failing metadata
  batches, preserves non-UTF-8 patch bytes, and leaves rate-limited evidence
  pending. The full local suite passes 40 tests, including ten collector tests.
  Archive hashes, query membership, discussion completeness and source identities
  are checked separately in `archive-audit.json`.
- No new GPU task or model result is added by this research pass. The runnable
  corpus remains 48 tasks; the earlier 31-source-candidate shortlist is retained.

## November 12: preserved queue implemented on MI250

Eighteen entries from the original 31-design queue are now runnable tasks:
10 proposed L2 and 8 proposed L3. Together with the earlier six operators, this
reaches 48 L1 / 12 proposed L2 / 12 proposed L3. The original 48 definitions
still match their recorded hashes. Thirteen historical designs remain pending.

The new cohort demonstrates actual gfx90a DPP failures, attention over physical
key spans above 2 GiB, packed-byte workspace overruns, attention gradient stride
errors, and other operator/pipeline faults. Source-derived HIP adaptations are
explicitly distinguished from complete upstream-library reproductions. Known
restoration succeeds; LLM difficulty and repaired performance are still unmeasured.
See `results/queue-mi250-20261112/README.md` and `operators/QUEUE.md` for the exact
scope, recorded attempts, source mapping and final package evidence.
