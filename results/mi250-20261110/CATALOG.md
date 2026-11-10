# AMD fault catalog

48 synthetic task candidates; 48 admitted by the supplied GPU run.
Groups and named mechanisms can be related; kernel-context labels do not imply independent operators.
Seeds, launch repetitions, and hardware placements are test conditions, not additional faults.

| ID | Group | Mutation mechanism | Kernel context | GPU status |
|---|---|---|---|---|
| amd001 | wave_collectives | ballot_width | predicate_count | Admitted |
| amd002 | lane_permutation | byte_addressed_shuffle | register_gather | Admitted |
| amd003 | lane_uniformity | readfirstlane_misuse | indexed_global_gather | Admitted |
| amd004 | wave_collectives | incomplete_reduction | row_sum | Admitted |
| amd005 | wave_collectives | subgroup_ballot_alignment | subgroup_predicate_count | Admitted |
| amd006 | buffer_descriptors | descriptor_range_units | buffer_gather | Admitted |
| amd007 | wave_collectives | popcount_operand_width | predicate_count | Admitted |
| amd008 | wave_collectives | first_set_bit_operand_width | first_match | Admitted |
| amd009 | wave_collectives | last_set_bit_operand_width | last_match | Admitted |
| amd010 | wave_collectives | ballot_bit_index_alias | predicate_membership | Admitted |
| amd011 | wave_collectives | prefix_mask_lane_alias | compaction_rank | Admitted |
| amd012 | lane_indexing | mbcnt_missing_low_half_carry | compaction_rank | Admitted |
| amd013 | lane_indexing | mbcnt_lane_id_missing_high_half | lane_addressed_copy | Admitted |
| amd014 | lane_permutation | shuffle_width_assumption | indexed_wave_gather | Admitted |
| amd015 | lane_permutation | shuffle_width_assumption | xor_pair_sum | Admitted |
| amd016 | wave_scans | scan_missing_wave64_stage | inclusive_sum_scan | Admitted |
| amd017 | lane_permutation | shuffle_width_assumption | previous_lane_difference | Admitted |
| amd018 | lane_permutation | shuffle_width_assumption | next_lane_difference | Admitted |
| amd019 | lane_permutation | lane_selector_truncation | register_gather | Admitted |
| amd020 | lane_permutation | gather_scatter_instruction_confusion | register_permutation | Admitted |
| amd021 | buffer_addressing | raw_buffer_vector_offset_units | buffer_gather | Admitted |
| amd022 | buffer_addressing | descriptor_missing_row_base | batched_buffer_gather | Admitted |
| amd023 | buffer_addressing | raw_buffer_scalar_offset_units | window_gather | Admitted |
| amd024 | buffer_addressing | descriptor_base_counted_twice | batched_buffer_gather | Admitted |
| amd025 | buffer_descriptors | descriptor_range_units | masked_buffer_store | Admitted |
| amd026 | buffer_payloads | raw_store_bitcast_vs_conversion | integer_buffer_copy | Admitted |
| amd027 | buffer_payloads | raw_load_conversion_vs_bitcast | integer_buffer_gather | Admitted |
| amd028 | lane_uniformity | readfirstlane_misuse | weighted_row_sum | Admitted |
| amd029 | lane_uniformity | readfirstlane_misuse | per_lane_sign_transform | Admitted |
| amd030 | lane_uniformity | fixed_first_lane_vs_selected_lane | selected_lane_broadcast | Admitted |
| amd031 | packed_arithmetic | packed_dot_signedness | int8_dot_product | Admitted |
| amd032 | packed_arithmetic | packed_dot_accumulator_dropped | biased_int8_dot | Admitted |
| amd033 | packed_arithmetic | packed_dot_saturation_flag | saturating_int8_accumulate | Admitted |
| amd034 | packed_layout | byte_perm_operand_order | packed_pair_interleave | Admitted |
| amd035 | packed_layout | byte_perm_selector_half | packed_pair_interleave | Admitted |
| amd036 | packed_layout | byte_perm_selector_order | packed_byte_reverse | Admitted |
| amd037 | wave_scans | subgroup_scan_guard_uses_wave_lane | segmented_prefix_sum | Admitted |
| amd038 | wave_collectives | subgroup_broadcast_uses_wave_width | segmented_row_sum | Admitted |
| amd039 | wave_partitioning | wave_index_uses_warp32_divisor | two_wave_gather | Admitted |
| amd040 | wave_partitioning | gather_omits_wave_base | two_wave_gather | Admitted |
| amd041 | dpp_lane_operations | dpp_row_shift_direction | row_neighbor_difference | Admitted |
| amd042 | dpp_lane_operations | dpp_quad_selector_order | quad_reverse | Admitted |
| amd043 | dpp_lane_operations | dpp_row_enable_mask | quad_reverse | Admitted |
| amd044 | dpp_lane_operations | dpp_bank_enable_mask | quad_reverse | Admitted |
| amd045 | dpp_lane_operations | dpp_row_vs_halfrow_mirror | row_reverse | Admitted |
| amd046 | wave_collectives | all_vote_mask_uses_warp32_constant | wave_consensus | Admitted |
| amd047 | wave_collectives | incomplete_reduction | row_maximum | Admitted |
| amd048 | buffer_addressing | vector_buffer_stride_units | vector_pair_copy | Admitted |
