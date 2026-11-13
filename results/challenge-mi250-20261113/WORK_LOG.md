# Challenge development log

- November 13: user authorized the challenge extension and one-response /
  self-review / execution-feedback comparison. Work is isolated under
  `challenge/`; the original 72 tasks and their results remain unchanged.
- Read the cached MI250 access notes and checked c20-23 directly. No Conductor
  discovery is needed. Development protocol is recorded in `challenge/PLAN.md`
  before task construction or new model requests.
- The pinned container passed Torch/HIP version checks, 384 backend-header hashes,
  and three-device capacity checks (25.15 GiB free per selected device).
- First validation: 1,134 operator invocations across healthy/faulty/restored
  sources. All healthy and restored trials passed; eight tasks met every declared
  fault expectation. ch002's all-masked hidden configuration failed even though
  its author expectation said it would pass: packed producer rows leave padded
  consumer positions unwritten. Preserve this initial result in evidence-a1.
- Revised ch002 to make the faulty producer write only packed logical columns,
  avoiding incidental overlap from padding writes, and corrected the empty-row
  expectation. This changes only task construction before any model evaluation.
- Seven initial local tests passed, covering reference invariance to physical
  layouts and the one-response/self-review/feedback policies. Self-review has no
  execution or formatting feedback and does not select the best of three.
- Corrected ch002 passed all 126 validation invocations. All nine tasks are now
  validated: 1,134 invocations for the final definitions, with the extra initial
  ch002 run preserved. No healthy source needed correction during validation.
- Added explicit allowed-header guidance to all comparison prompts before
  freezing, matching the unchanged parser, to avoid relying on undocumented
  interface restrictions. Added transport-journal replay/budget tests; all ten
  challenge tests pass. The earlier combined suite passed 79 tests before those
  three additional journal tests.
- All 82 local tests passed. Final package assembly verifies each source and
  operation contract against its successful GPU validation record and excludes
  hidden configurations, healthy source and mutation metadata from model inputs.
- Committed implementation/packages as `bba9c11f3c3a9c255407ab5a1fbb2dfc1aa790f1`,
  then recorded the source/package/prompt freeze in `c19ba91` and pushed both
  before model calls. The frozen worker's 67 staged source files matched locally
  recorded hashes on MI250.
- Started the deterministic interleaved 81-episode comparison at approximately
  22:14 UTC on November 13. Three Gateway deployments each receive nine tasks in
  one-response, self-review, and execution-feedback conditions. All evidence is
  under `runs/challenge-mi250-20261113`. Report/audit scripts read saved artifacts;
  they do not modify the frozen experiment or make model calls.

- The comparison sealed at 23:05:57 UTC on November 13, about 51 minutes 55
  seconds after its first request. All 81 episodes and 146 proposals completed
  with zero API or GPU transport errors; no completed episode was resampled.
- Final scores: Sonnet 9/9 in every condition; Codex 8/9 in every condition;
  GPT-oss 7/9 one-response, 5/9 self-review, and 6/9 feedback. Aggregate scores
  are 24/27, 22/27, and 23/27 respectively. The 12 final failures comprise
  11 numerical failures and one HIP compilation failure (32-bit synchronized
  shuffle mask). Self-review has two recoveries and one regression; feedback
  has two numerical recoveries and one interface recovery.
- Collected final GPU evidence and audited all 81 episodes, 146 API records,
  and 145 local/remote report pairs. The model-evaluation evidence contains
  4,854 operator invocations. Recorded score aggregation, exact prompts, final
  patch selection, feedback boundary, schedule, seal and frozen definitions
  passed audit. All guard checks passed; seven numerically failing configurations
  were also unstable, with no failure caused solely by bitwise instability.
- Reviewed final patch markers and representative traces. Nineteen passing
  submissions remove MFMA, and seven remove ds_bpermute. These remain valid
  correctness repairs under the frozen contract; no performance claim is made.
  The strongest deployment still saturates, and the run does not demonstrate
  an aggregate advantage for execution feedback over one response.
- Added read-only reporting/audit scripts plus a publication archiver. They are
  outside the experiment freeze and do not make model or GPU calls. Updated the
  root overview and wrote ANALYSIS.md with per-model/condition and task results,
  actual usage, concrete failure traces, alternate algorithms and limitations.
  All raw model records are retained alongside the GPU and construction
  archives; the original 72-task cohort and its reports remain unchanged.
- Verified the owned container ID, removed only `amd-debug-challenge-20261113`,
  and checked cleanup at 23:09 UTC. `node-exporter.service` and `tremez-grpo`
  remain running; the final GPU snapshot reports zero utilization and no KFD
  PIDs. This is a snapshot, not a reservation or free-memory capacity claim.
  The remote workspace remains preserved. Local and remote final evidence
  archive hashes match.
- Packaged the complete raw model run and checked every published archive for
  safe member paths and absence of shared libraries. Exact configured-credential
  scans passed on publication files and archive members. `artifacts.json`
  records final SHA-256 checksums; no task or experiment policy changed.
