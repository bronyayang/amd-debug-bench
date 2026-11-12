# Existing queue implementation

Work started November 12, 2026 in `/home/shijyang/amd-kernel-debug-bench`.
Target: implement ten L2 and eight L3 candidates from the preserved 31-design
queue, reaching 12 tasks per harder tier if all selected extractions validate.
Candidate selection and pinned upstream evidence live in
`research/queue-implementation-20261112/`.

- Read the cached MI250 inventory; no Conductor discovery performed.
- c20-23 was reachable, with no KFD processes and all eight devices at 0%
  utilization at preflight. Existing unrelated containers are preserved.
- Reuse the prior benchmark image
  `sha256:c45bc3e84d4c3f6839fdf84a4f4a66958665ab4290c24a1cc3a8dd99375e6a2d`.
- Read the archived patches for the selected candidates. These will be authored
  HIP adaptations unless explicitly demonstrated otherwise; upstream source
  availability alone does not establish full-library reproduction.
- Need tolerance-aware numerical comparisons and explicit validation of expected
  workspace overwrites. Existing historical artifacts will remain unchanged.

GPU execution and results are pending. No additional task is counted yet.

## Implementation and first checks

- Added amd055–amd072: ten L2 and eight L3 adaptations with four visible and
  six hidden configurations apiece. Swapped the tentative L3-06 selection for
  L3-01 after reading the padded-query race patch; all 19 reviewed records remain.
- Added independent mathematical references, including full attention gradients.
  A finite-difference gradient check and storage-layout invariance checks pass.
- a1: the output allocator matched an absent strided-input name (`None`) and
  raised before invoking the operator. The run was stopped; logs and exact source
  snapshot are retained. No task passes are inferred from this attempt.
- Fixed the matching condition and the repair parser's obsolete requirement for
  a function literally named `candidate_kernel`. The operator ABI is accepted.
- Local suite now has 58 passing tests. a2 reruns all 24 operators against the
  corrected shared runtime, not just the new 18.
- a2 has passed the expected behavior through amd061 at the latest observation,
  including the packed-byte workspace overwrite (amd060).
- Clarified an amd059 source comment: its authored adaptation is a main-loop/tail
  pipeline, not actual prefetch double buffering. The source hash changed, so
  this exact final source will receive a separate a3 validation before packaging.

## Completed GPU checks

- a2: all 24 tasks passed expected behavior, 3,600 operator invocations.
- a3: the exact final amd059 source passed all 150 additional invocations.
- Remote worker integration passed for amd001, amd055, amd060 and amd065,
  including both healthy and faulty new sources. No model API calls were made.
- Recorded 384 installed hipCUB/rocPRIM header hashes and the pinned image.
- The finishing container exited 0 and was removed; the isolated remote workspace
  and all attempted validation records are retained. Shared-filesystem archiving
  took about two minutes; an early incomplete fetch was discarded and retried
  only after the archive completed.

## Final package review

- Removed the unused correct physical-span expression from amd065's faulty
  source: the mutation now changes the span estimator itself. The injected
  element-count decision and all test inputs are unchanged.
- Removed redundant mechanism hints from the amd065 and amd072 contracts.
  Required mathematical/storage semantics remain specified.
- The first successful package/audit snapshots are preserved as `*-before-a4*`.
  Revalidate amd065 and amd072 in a4 and regenerate the final packages.
- a4 passed all expected behavior checks: 300 invocations for the two revised
  packages. Final selected evidence remains 3,600 invocations, with 4,050 total
  construction invocations including successful superseded source checks.
