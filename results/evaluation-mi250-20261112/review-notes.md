# Patch review notes (evaluation in progress)

These are representative manual observations, not a claim of proving every successful patch correct on all possible inputs. All final patches also receive automatic scans; the frozen numerical score is preserved.

- Baseline amd049 / gpt-5.3-codex: retains split execution and atomics but bounds each split to its exact [first_k,end_k) interval. This is an alternative to the author's tile-aligned planner repair and passes the same contract.
- Baseline amd050 / gpt-5.3-codex: restores alpha scaling of the second packed accumulator. No fundamental algorithm change.
- Baseline amd051 / gpt-5.3-codex: remainder-aware group scheduling covers every tile once; branches express the same bijection as the reference.
- Baseline amd052 / gpt-5.3-codex: sizes the launch from padded output columns per tile, ensuring all padded intermediate elements are written.
- Baseline amd053 / Claude and Codex: gates FP32-to-BF16 casting on the solver's accumulation mode, independently of workspace zeroing.
- Baseline amd054 / Codex: aligns scratch to 256 bytes and reserves 255 bytes of headroom. GPT-oss-120B first used an unavailable hipCUB overload, then corrected it from compiler feedback.
- Baseline amd055 / Claude and Codex: repairs score-mask extent (keys/scores columns rather than output width). Both retain the two FP16 MFMA GEMMs, LDS staging, FP32 normalization and FP16 probability rounding.
- Baseline amd057 / Claude and Codex: enables guarded tail loads for the scale reduction; preserves logical tail values, four-wave reduction, and INT8 output plus FP32 scales.
- Baseline amd058 / Codex: removes the extra BF16 rounding after FP32 multiplication, retaining the specified intermediate BF16 rounding.
- Baseline amd059 / Claude: replaces ping-pong staging with a straightforward staged loop, retaining BF16 MFMA. Codex also rewrites stage iteration. These are permitted alternative algorithms; throughput was not measured.
- Baseline amd062 / Claude: writes padded split statistics explicitly and adds a row-statistics stage; another permitted GPU algorithm.
- Baseline amd063 / Claude: replaces the faulty DPP movements with width-64 shuffle-xor steps. This fixes the operation while removing the specific DPP dependency.
- Baseline amd065 / Claude: removes the raw-buffer path and uses global pointer loads with wide addressing. This is allowed by the current functional contract, but it does not show retention of that optimization.
- Baseline amd066 / Claude: bounds K reads by the logical K extent rather than the physical padded stride; accessible padding does not contribute.
- Baseline amd068 / Claude: uses active bins rather than full radix capacity as the pivot bound.
- Baseline amd071 / Codex: first patch writes empty split output=0 and LSE=-infinity, but merge still computes exp(-infinity - -infinity), producing NaNs. Visible feedback leads the second patch to skip empty records in merge. This is a substantive two-stage repair, unlike format-only or compiler-only retries.

Evaluation interpretation to retain: higher repair-scope levels do not guarantee difficulty. More realistic arithmetic alone may still leave the corrupted expression obvious. Some functional repairs use simpler GPU paths; report that rather than imposing new constraints after observing results.

- Baseline amd059 / GPT-oss-120B: removes BF16 MFMA and uses a scalar GPU GEMM. More seriously, the kernel ignores threadIdx while launching 64 threads; every thread executes the same output loops and writes identical addresses without atomics. It passes all numerical inputs but has concurrent duplicate output writes. Preserve raw score and flag this checker blind spot separately; a numerical pass is not proof of a sound repair. Source hash is pinned in `manual-review-flags.json`.

- Baseline amd019 / GPT-oss-120B: first removes the 5-bit selector truncation but passes a lane index directly to ds_bpermute rather than a byte address. After numerical feedback it replaces the operation with a global gather.
- Baseline amd021 / GPT-oss-120B and Codex: both initially misinterpret auxiliary element indices as byte offsets. After feedback both multiply by sizeof(int32_t) before the raw-buffer load. The first narrative diagnosis is wrong even though the final patch passes; explanation quality is not scored by this harness.
- Baseline amd035 / Codex: first assumes the wrong byte-selector source ordering for the AMD permutation intrinsic; after feedback replaces it with explicit masks and shifts. This is a sound functional workaround under the current contract, without retaining that intrinsic.
- Reference amd059 / GPT-oss-120B: passes after a formatting retry and retains BF16 MFMA plus lane-specific output ownership. This differs from its baseline scalar duplicate-write patch. A single independent sample does not establish that the reference note caused the difference.
