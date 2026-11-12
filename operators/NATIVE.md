# Native precision and GPU execution

This revision upgrades **amd055, amd057, and amd059 under their existing IDs**.
The benchmark remains 72 tasks: 48 L1, 12 L2, and 12 L3. These three tasks are L2
because their repairs concern the complete operator. Their model repair success
has not been measured.

| Task | Previous implementation | Current implementation | Upstream mechanism |
|---|---|---|---|
| amd055 | Scalar FP64 GEMMs and softmax | FP16 inputs, probabilities and output; FP32 accumulation; two MFMA GEMMs, LDS tiles, wave softmax, matrix descriptors | CK #3564: score mask constructed from output width |
| amd057 | Scalar FP64 input and expanded quantized values | Native FP16/BF16 input; 16-byte loads; four-wave scale reduction; packed INT8 stores and separate FP32 scales | AITER #6677: an unmasked vector tail contaminates scale |
| amd059 | Scalar FP64 grouped GEMM | BF16 MFMA with FP32 residual/output; group descriptors; alternating LDS buffers; main-loop/tail dispatch | CK #3466: K0/K1 units disagree at the main-loop threshold |

The kernels have 143, 99 and 104 lines respectively. Their additional code
implements data movement, collective execution, storage conversions and launch
planning. They remain authored HIP adaptations: full CK/AITER template and
dispatch stacks are not rebuilt. Attention materializes scores and probabilities
between kernels; it is not the upstream fused attention kernel. Grouped GEMM
preserves the K0 threshold mechanism but does not reproduce the full CK split-K
specialization compatibility checks. Quantization preserves row-scale tail
contamination, with row-strided storage and INT8 output; it does not reproduce
the entire original per-tensor/FP8 dispatch path.

The source mapping and archived patches are in
[the implementation provenance](../research/native-implementation-20261112/provenance.json).
The native MFMA operand/accumulator layouts were checked against pinned CK
definitions. Existing CK/AITER license notices remain in `provenance/`.

## Storage and numerical checking

`native_runtime.py` is selected only by these task definitions. Each input has
its own dtype; output fields can have different dtypes and byte offsets. For
quantization, the output holds INT8 values followed by aligned FP32 scales.
Guards operate on bytes, and hashes preserve the FP16/BF16 bit representation.
Comparison promotes outputs to FP64 before applying the declared tolerance.

`native_data.py` first rounds generated inputs to the actual tensor format.
Its references compute the mathematical operation without following GPU tile
ownership, main-loop dispatch or vector-tail handling. Attention explicitly
rounds probabilities to FP16 before its second GEMM. Quantized integers must
match exactly; floating outputs use the tolerance in the operation contract.

Each task has four visible and six withheld configurations. Five repetitions of
healthy, faulty and restored versions give 150 operator invocations per task.
Additional stress configurations and author-written incomplete patches check
the evaluator; they do not increase the task count or measure model performance.

## Running

Build and validate the upgraded subset with:

```bash
python3 bench.py build --root my-native --cases amd055,amd057,amd059
python3 bench.py validate --root my-native --run my-mi250 --repeats 5
python3 bench.py pack --root my-native --run my-mi250 --destination packages/my-native
```

Use MI250/gfx90a with the recorded ROCm environment. New native implementations
require their own GPU validation on another architecture. Their earlier FP64
sources and evidence remain available in the prior source archives; they are
different versions of the same tasks, not additional cases.
