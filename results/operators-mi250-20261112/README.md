# MI250 operator task delivery — November 12, 2026

All six final tasks passed GPU validation on one MI250/gfx90a device at
`smci250-ccs-aus-c20-23.cs-aus.dcgpu`. The delivered cohort adds six tasks to the
existing 48. Five are HIP adaptations of upstream mechanisms; amd054 invokes
the real installed hipCUB/rocPRIM scan and reproduces the reported corruption.
See [the author guide](../../operators/README.md) for adaptation limits and
[the provenance records](../../operators/provenance.json) for source links.

| Task | Selected run | Healthy | Restored | Faulty failures | Expected behavior |
|---|---|---:|---:|---:|---|
| amd049 | a1 | 50/50 pass | 50/50 pass | 30/50 | Matched |
| amd050 | a1 | 50/50 pass | 50/50 pass | 25/50 | Matched |
| amd051 | a3 | 50/50 pass | 50/50 pass | 30/50 | Matched |
| amd052 | a2 | 50/50 pass | 50/50 pass | 25/50 | Matched |
| amd053 | a1 | 50/50 pass | 50/50 pass | 25/50 | Matched |
| amd054 | a3 | 50/50 pass | 50/50 pass | 30/50 | Matched |

Each variant ran four visible and six held-out configurations five times.
These are **900 operator invocations** in the selected evidence, not 900
independent bugs or necessarily 900 kernel launches. Each operator may launch
multiple kernels. All output/input/workspace guards passed in the selected runs.

The faulty scan failed all 30 invocations at the six triggering offsets. Its
error locations/counts varied between repeats, with 47,360–588,800 wrong elements
per failing invocation in a3. All 20 invocations of the aligned configurations
passed. The healthy and restored versions passed all 100 invocations across
aligned and misaligned caller addresses. This is strong evidence for this
workload/environment, not a claim that every possible race has been excluded.

## Preserved attempts

- **a1:** 900 invocations across six cases. Five cases met all expectations.
  amd052's working versions passed, but two proposed failing shapes actually
  rounded up to enough producer tiles. The candidate was rejected as defined.
- **a2:** 150 invocations for amd052. Two hidden padded widths were changed
  from 128 to 160 and from 256 to 320 so the missing producer tail is exercised.
  All expected behaviors matched. The original a1 evidence is retained.
- **a3:** 300 invocations for amd051/054. Unused local variables left behind
  by the mutations were removed from the broken files, avoiding accidental
  clues that were absent from the modeled old implementations. Both final
  source versions passed validation again.

Total construction/validation work: **1,350 operator invocations**. Selected
evidence: 900. Remote-interface integration checks are recorded separately in
`integration/`; they use known sources and are not LLM repair attempts.

## Reproduction artifacts

- `cohort.json` maps every final package to its specific validation run and
  stores source/definition/contract and package-file hashes.
- `evidence.tar.gz` contains complete a1/a2/a3 reports, exact executed HIP
  sources, compiler/process logs, environment summaries and dependency hashes.
- `source-a1.tar.gz` is the executable source/definition snapshot for a1.
  Apply `source-a2-update.tar.gz` to reproduce a2, then `source-a3-update.tar.gz`
  for a3, in a separate directory. These archives contain private answers.
- `tasks-mi250.tar.gz` contains only the six agent packages, each with exactly
  five files. It excludes healthy sources, hidden inputs, and author notes.
- `environment-details.json` records the HIP compiler and all **384** installed
  hipCUB/rocPRIM header hashes. `image.txt` records image ID
  `sha256:c45bc3e84d4c3f6839fdf84a4f4a66958665ab4290c24a1cc3a8dd99375e6a2d`.
  The image was already present on this node; its tag is not a public download.
- `source-audit.json` and `artifact-audit.json` record the local consistency
  checks. The local test suite passed **49 tests**.

The image has PyTorch `2.9.1+rocm7.2.0.git7e1940d4`, HIP
`7.2.26015-fc0010cf6a`, and AMD clang 22. GPU preflight had approximately 25 GiB
free, well above these bounded tests' needs. No driver/package or allocator
settings were changed. The scratch defect may disappear with newer library
headers; revalidate before exporting this task on another environment.

Restore the validation reports from the repository root:

```bash
tar -xzf results/operators-mi250-20261112/evidence.tar.gz
```

Then use `operators/package.py` as described in the author guide to regenerate
the packages with validation checks. Current original 48-task definitions also
remain valid against their existing manifests.

No model repair results or performance comparisons are claimed for this cohort.
The new tasks support the existing local/remote model harness. Both model
evaluators repeat the nondeterministic scan checks five times per configuration;
other tasks use one repeat during model repair, with five used for validation.
