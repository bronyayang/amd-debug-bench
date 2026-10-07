# AMD execution reference — draft

This note describes execution semantics shared across tasks. It contains no case
identifiers, fault locations, or candidate repairs. Freeze and hash its final
contents before running the documentation comparison; count its tokens as cost.

- **Target:** AMD Instinct MI355X, gfx950. Its wavefront contains 64 lanes. HIP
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
- **Raw buffer resources:** A resource describes the base, range, and access
  configuration used by AMD buffer instructions. For the stride-zero raw-buffer
  configuration used here, offsets and ranges are in bytes. Instruction-level
  bounds behavior is distinct from the logical shape of a framework tensor.
- **Validation:** Correctness includes index outputs and complete writes, not
  just finite numerical values. Host-visible output should be checked only after
  the producing stream has completed.

References are recorded in `provenance/source_audit.json`: AITER's ballot and
subgroup helpers; CK's lane-permutation, readfirstlane, and buffer-resource
wrappers; and the gfx9 resource configuration. Source hashes and license notices
are preserved alongside the audit. No claim of a compiler defect follows from
an incorrect result alone.
