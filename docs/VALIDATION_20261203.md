# Validation — December3,2026

Actual local runtime CPython3.12.16, standard library only. Each new lab ran in a separate process: `python3 -m unittest -v test_model`. All41 tests passed. Existing hosted workflow remains pinned to CPython3.12.14 and requires separate exact-SHA verification. No automated test execution is attributed to a human.

## 57-sstore-refund-transitions

```text
test_clear_then_recreate (test_model.Tests.test_clear_then_recreate) ... ok
test_dirty_frame_negative (test_model.Tests.test_dirty_frame_negative) ... ok
test_invalid_uint_atomic (test_model.Tests.test_invalid_uint_atomic) ... ok
test_negative_control_keeps_cancelled_credit (test_model.Tests.test_negative_control_keeps_cancelled_credit) ... ok
test_nonzero_restore (test_model.Tests.test_nonzero_restore) ... ok
test_noop_no_refund (test_model.Tests.test_noop_no_refund) ... ok
test_sequence_net_cost_oracle (test_model.Tests.test_sequence_net_cost_oracle) ... ok
test_shortfall_atomic (test_model.Tests.test_shortfall_atomic) ... ok
test_stipend_even_noop (test_model.Tests.test_stipend_even_noop) ... ok
test_zero_original_restore (test_model.Tests.test_zero_original_restore) ... ok

----------------------------------------------------------------------
Ran 10 tests in 0.001s

OK
```

## 58-refund-cap-settlement

```text
test_cap (test_model.Tests.test_cap) ... ok
test_exact_execution_boundary (test_model.Tests.test_exact_execution_boundary) ... ok
test_floor_division (test_model.Tests.test_floor_division) ... ok
test_gross_over_limit (test_model.Tests.test_gross_over_limit) ... ok
test_invalid_values (test_model.Tests.test_invalid_values) ... ok
test_old_half_negative_control (test_model.Tests.test_old_half_negative_control) ... ok
test_refund_cannot_run_operation (test_model.Tests.test_refund_cannot_run_operation) ... ok
test_small_counter (test_model.Tests.test_small_counter) ... ok
test_small_domain_conservation (test_model.Tests.test_small_domain_conservation) ... ok
test_unused_is_not_refund (test_model.Tests.test_unused_is_not_refund) ... ok

----------------------------------------------------------------------
Ran 10 tests in 0.020s

OK
```

## 59-access-list-occurrences

```text
test_duplicate_address_charged (test_model.Tests.test_duplicate_address_charged) ... ok
test_duplicate_key_charged (test_model.Tests.test_duplicate_key_charged) ... ok
test_empty (test_model.Tests.test_empty) ... ok
test_exact_width_and_shapes (test_model.Tests.test_exact_width_and_shapes) ... ok
test_key_bound_to_address (test_model.Tests.test_key_bound_to_address) ... ok
test_late_invalid_input_untouched (test_model.Tests.test_late_invalid_input_untouched) ... ok
test_negative_control_same_sets_wrong_cost (test_model.Tests.test_negative_control_same_sets_wrong_cost) ... ok
test_occurrence_oracle (test_model.Tests.test_occurrence_oracle) ... ok
test_reordering_same_result (test_model.Tests.test_reordering_same_result) ... ok
test_result_immutable (test_model.Tests.test_result_immutable) ... ok

----------------------------------------------------------------------
Ran 10 tests in 0.001s

OK
```

## 60-calldata-floor

```text
test_empty (test_model.Tests.test_empty) ... ok
test_equal_length_different_cost (test_model.Tests.test_equal_length_different_cost) ... ok
test_exact_admission (test_model.Tests.test_exact_admission) ... ok
test_execution_dominates (test_model.Tests.test_execution_dominates) ... ok
test_floor_admission_not_old_intrinsic (test_model.Tests.test_floor_admission_not_old_intrinsic) ... ok
test_floor_is_max_not_addition (test_model.Tests.test_floor_is_max_not_addition) ... ok
test_input_boundaries (test_model.Tests.test_input_boundaries) ... ok
test_limit_not_estimate (test_model.Tests.test_limit_not_estimate) ... ok
test_refund_adjusted_fixture_still_floored (test_model.Tests.test_refund_adjusted_fixture_still_floored) ... ok
test_small_domain_oracle (test_model.Tests.test_small_domain_oracle) ... ok
test_zero_and_nonzero_tokens (test_model.Tests.test_zero_and_nonzero_tokens) ... ok

----------------------------------------------------------------------
Ran 11 tests in 0.002s

OK
```

These are selected educational rules, not complete EVM/transaction validation or an incident replay. Full assumptions and sources appear per lab.
