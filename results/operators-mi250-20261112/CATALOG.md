# AMD fault catalog

6 task candidates; 6 admitted by the supplied GPU run.
Groups and named mechanisms can be related; kernel-context labels do not imply independent operators.
Seeds, launch repetitions, and hardware placements are test conditions, not additional faults.

| ID | Group | Mutation mechanism | Kernel context | GPU status |
|---|---|---|---|---|
| amd049 | operator_partitioning | amd049 | Compute C_out = alpha * (A @ B) + beta * C with configurable split-K execution. | Admitted |
| amd050 | operator_epilogue | amd050 | Compute alpha * (A @ B) + beta * C for configurable matrix storage and output packing. | Admitted |
| amd051 | operator_scheduling | amd051 | Compute the routing-weighted sum of expert linear projections. | Admitted |
| amd052 | operator_pipeline | amd052 | Compute a two-stage gated projection with a padded intermediate width. | Admitted |
| amd053 | operator_dispatch | amd053 | Compute rowwise weighted sums and return values rounded once to BF16. | Admitted |
| amd054 | operator_workspace | amd054 | Compute exclusive prefix sums plus per-element base offsets using caller-owned scratch. | Admitted |
