# Additional timing example review

Kimi K3.1 Pro, no-report, `ch006`, selected source
`ac8622498e8abf10fa64d59489932edc06fbc46af4ba1693d1099dfd93aaa5a4`:
manual source comparison confirms that the repair replaces BF16 MFMA tiles
with per-output scalar dot products and retains the partial/epilogue launches,
group offsets, and split workspace. The repaired loops restrict each output
to the logical matrix bounds and clip the split endpoint to its group depth.
Original test success and measured GPU latency are separate observations;
this inspection does not prove correctness for all inputs.

The Gemini attention and Haiku split-K examples reuse the manually reviewed
patches archived under `results/course-mi250-20261127/analysis/reviewed-examples/`.
`analysis/examples.json` joins these sources to all measured configurations.
Example selection is descriptive and follows inspection of the results.

Gemini 3.8 Flash, one-response, `amd068`, selected source
`a456e6fd5d483005cd398b11e3aaa2ed21f89d570c6dd4135e0986a9f173287a`:
the working top-k implementation repeatedly scans keys to choose each next
index. The repair builds a parallel 256-bin histogram, scans bins to find
the threshold and output offsets, then emits indices in their original order
to preserve ties. This uses the specified 8-bit nonnegative key domain.
Its lower latency compares against the authored serial implementation,
not an optimized vendor top-k library. This was selected after inspecting
the largest measured task-level speedup.
