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
