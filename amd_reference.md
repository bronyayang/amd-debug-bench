# AMD execution reference

This note describes execution semantics shared across tasks. It contains no case
identifiers, fault locations, or candidate repairs. The harness saves and hashes
the note used in each documentation comparison and counts its tokens as cost.

- **Target:** AMD Instinct MI250 (gfx90a) and MI355X (gfx950). Their wavefronts
  contain 64 lanes. HIP
  exposes the device wave width through `hipDeviceProp_t::warpSize`. AMD GPU
  architectures do not all use the same wave width.
- **Collectives:** HIP ballot results on a 64-lane wave require 64 bits to retain
  all participating lane predicates. The width of subsequent masks, shifts,
  and bit-count operations also matters. A subgroup is a subset of a wave;
  wave-wide ballot bits are indexed by physical lane position.
- **Lane permutation:** `__builtin_amdgcn_ds_bpermute` selects another lane's
  32-bit register value using a byte-address argument. CK's shuffle wrappers
  convert a source-lane index to this address. The selected lane must participate
  in the operation for the benchmark's defined gather contract.
- **Uniform values:** `__builtin_amdgcn_readfirstlane` obtains a value from the
  first active lane. It is useful when a value is known to be the same throughout
  the wave; it does not preserve distinct per-lane values.
- **Wave and subgroup indexing:** A block can contain multiple waves. A thread's
  index in the block is distinct from its lane within a wave. Shuffle widths
  partition the wave into groups; scans and reductions must cover the intended
  group. Hardware lane-count instructions count lower and upper halves of a
  wave separately and can carry the lower-half count into the upper-half step.
- **Raw buffer resources:** A resource describes the base, range, and access
  configuration used by AMD buffer instructions. For the stride-zero raw-buffer
  configuration used here, offsets and ranges are in bytes. Instruction-level
  bounds behavior is distinct from the logical shape of a framework tensor.
- **Packed data:** A 32-bit word can contain multiple smaller integer fields.
  Field order, signedness, accumulation, and saturation are separate choices.
  Reinterpreting payload bits preserves the representation; a numeric cast can
  change it. Byte permutation instructions select bytes from their source words.
- **DPP operations:** Data Parallel Primitives move register values between
  lanes according to a control code. Row and bank masks determine participation;
  movement direction and boundary behavior are part of the operation. Operations
  that update an existing value can preserve that value in masked-out lanes.
- **Validation:** Correctness includes index outputs and complete writes, not
  just finite numerical values. Host-visible output should be checked only after
  the producing stream has completed.

References are recorded in `provenance/source_audit.json`: AITER's ballot and
subgroup helpers; CK's lane-permutation, readfirstlane, and buffer-resource
wrappers; and the gfx9 resource configuration. Source hashes and license notices
are preserved alongside the audit. No claim of a compiler defect follows from
an incorrect result alone.
