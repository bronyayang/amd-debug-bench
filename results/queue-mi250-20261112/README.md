# MI250 validation: existing-queue expansion

**18 new GPU-validated tasks: 10 proposed L2 and 8 proposed L3.** The runnable
benchmark now has **72 tasks: 48 L1, 12 proposed L2 and 12 proposed L3**.
Thirteen entries remain in the original research queue (3 L2, 10 L3).

The delivered [24 operator packages](../../packages/mi250-queue) combine these
18 with the six previous operators. [tasks-mi250.tar.gz](tasks-mi250.tar.gz)
contains only their 120 agent-facing files. The original 48 remain in
`packages/mi250/`. Author sources, hidden inputs, mutations and research records
must not be supplied to the repair model.

## Measured results

Each operator has four visible and six hidden configurations. Five repetitions
of healthy, faulty and restored versions give 150 invocations per task.
An operator invocation can launch several kernels; it is not one kernel launch.

| Cohort | Tasks | Healthy/restored passed | Faulty invocations failing | Selected invocations |
|---|---:|---:|---:|---:|
| Newly implemented queue | 18 | 1,800 / 1,800 | 555 / 900 | 2,700 |
| All current operators | 24 | 2,400 / 2,400 | 720 / 1,200 | 3,600 |

Every task matched its declared failing and benign configurations. Benign
configurations intentionally conceal the fault; they are not additional tasks.
All healthy/restored outputs and guards passed. Actual model difficulty is
unmeasured: **no model repair calls or performance experiments were run**.
The restored version reverses the known injection and is a construction check.

Highlights:

- amd063 executes actual AMD DPP instructions in wave/block dot-product reductions:
  all 30 triggering faulty invocations failed, and all 100 healthy/restored
  invocations passed.
- amd065 materializes real strided key allocations up to **2,147,483,832 bytes**,
  above 2 GiB. Actual raw-buffer loads exceed the bounded descriptor range and
  change complete attention outputs. All 30 triggering faulty invocations failed;
  all 100 healthy/restored invocations passed. This is a descriptor-span task,
  not a reproduction of the exact gfx950 compiler path or the production virtual
  address carry bug.
- amd060 performs actual packed-byte writes: all 35 triggering faulty invocations
  failed. Healthy/restored sources preserve output and workspace guards. Its
  arithmetic is signed INT4, an explicit adaptation of FP4 storage bounds.
- amd069 computes dQ, dK and dV, including the preprocessing reduction using
  independently strided O/dO. The CPU gradient oracle also passed a separate
  finite-difference check.

## Attempts and source changes

- `mi250-queue-a1` was interrupted after a shared-runtime regression: the output
  allocator incorrectly matched the absent strided-input name and raised before
  calling `bench_launch`. Its logs and source snapshot are preserved. No operator
  invocation is counted from it.
- `mi250-queue-a2` validated all 24 operators: 3,600 invocations, all expected
  behavior checks passed.
- `mi250-queue-a3` revalidated amd059 after correcting a source comment that
  overstated its prefetch behavior: 150 invocations passed expected behavior.
- `mi250-queue-a4` revalidated amd065 and amd072 after final package review:
  300 invocations passed expected behavior. amd065's mutation now changes the
  span estimator itself, removing an unused correct formula from the faulty
  source. Two redundant mechanism hints were removed from contracts. The faults,
  numerical operations and all test inputs stayed the same.

Selected evidence uses a3 for amd059, a4 for amd065/072, and a2 for the other 21.
`cohort.json` pins those exact definitions, source hashes, contracts and package
files. Total attempted construction validation: **4,050 operator invocations**;
selected evidence: **3,600**. No attempts were silently discarded.

The actual remote-worker protocol additionally passed 56 operator invocations
and four original-kernel executions, including tolerance-based attention,
workspace-overwrite scoring and large physical allocations. These interface
checks preceded the final a4 injection/contract polish; their exact sources and
reports are preserved. They were scored by the local repair harness. The final
local suite has **58 passing tests**.

## Environment and reproducibility

- Node: `smci250-ccs-aus-c20-23.cs-aus.dcgpu`, selected from the saved eligible-node
  list. Current occupancy was checked directly; no Conductor rediscovery.
- One visible gfx90a device; about 25.1 GiB free at initial preflight despite
  63.98 GiB physical capacity. The large-input checks fit within this capacity.
- Image: `sha256:c45bc3e84d4c3f6839fdf84a4f4a66958665ab4290c24a1cc3a8dd99375e6a2d`.
- Torch `2.9.1+rocm7.2.0.git7e1940d4`, HIP `7.2.26015-fc0010cf6a`.
- `environment-details.json` records all **384 installed hipCUB/rocPRIM header
  hashes**, matching the prior operator environment. The original scan task
  remains backend-version dependent.
- Remote workspace retained:
  `/mnt/groupstorage/primus-safe-k8s/shijyang/amd-debug-queue-20261112`.
  Benchmark containers exited and were removed. Cleanup records show no KFD
  processes; unrelated containers were preserved. Recheck usage before reuse.

`evidence.tar.gz` contains a1–a3 reports, executed sources, compiler records,
environment and interface checks. `evidence-a4.tar.gz` contains the final a4
records. `source-a1.tar.gz`, `source-a2.tar.gz` and the a3/a4 update archives
reconstruct each attempted definition. The pre-a4 package and audit snapshots
remain available. Backend shared objects are omitted; rebuild in the pinned
image with a fresh cache.

Restore validation records from both evidence archives, then regenerate the
current package set:

```bash
tar -xzf results/queue-mi250-20261112/evidence.tar.gz corpus-queue/validation
tar -xzf results/queue-mi250-20261112/evidence-a4.tar.gz corpus-queue/validation
python3 operators/package.py --root corpus-queue \
  --runs mi250-queue-a2 mi250-queue-a3 mi250-queue-a4 \
  --destination packages/recreated-queue --output recreated-cohort.json
python3 operators/audit_queue.py
```

See [the task guide](../../operators/QUEUE.md), [source mapping](../../operators/queue-provenance.json)
and [implementation scope](../../research/queue-implementation-20261112/README.md).
These are authored HIP adaptations. Scope qualifications distinguish native
AMD instructions from general operator errors and reduced reproductions.
