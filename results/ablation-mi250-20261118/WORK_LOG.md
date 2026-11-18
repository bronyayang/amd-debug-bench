# November 18: unified WaveFix evaluation

User requested more model comparisons, input-information ablations, and patch
analysis. Work lives in `/home/shijyang/amd-kernel-debug-bench/ablation`; new
records live here and in `runs/ablation-mi250-20261118`.

- Read saved MI250 access notes; queried cached hosts directly without
  Conductor discovery. c20-23 and c10-08 have resident training processes;
  c19-48 has active captioning jobs. Those workloads were left untouched.
- c11-23 reported eight idle devices with ~13 MB resident VRAM per device, no
  KFD process entries, and the exact pinned benchmark image. Select devices
  0–3; HIP capacity and backend header checks precede evaluation.
- Refreshed Gateway catalog: 90 entries. Saved only deployment identifiers,
  provider/capability labels, and context/output limits in the public catalog.
  Three neutral API preflights succeeded (not benchmark repairs).
- New namespace combines the frozen 72-task and nine-task registries. Original
  code, task packages, validation evidence, and experiments remain unchanged.
- New comparison: three deployments × 81 tasks × four conditions = 972
  episodes. See `../../ablation/PLAN.md`. No scored model calls yet at this
  implementation checkpoint.
- All 90 local tests pass, including package equality against published
  `57ea11c`, 81-task coverage, no-report isolation, hidden-feedback boundary,
  self-review regression retention, and feedback recovery/early stopping.

Numerical results and launch status will be recorded separately. A configured
matrix is not evidence that its episodes have completed.
