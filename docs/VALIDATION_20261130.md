# Local validation — November30,2026

CPython3.12.14; standard library only. Four isolated processes ran `python3 -m unittest -v test_model` in the respective lab directories.43 tests passed. This is local evidence, not a hosted-CI result. No EVM, chain RPC, wallet or financial transaction. The initial Lab53 test budget for expanding source memory to96 bytes was corrected from9 to12 selected gas; implementation did not change. Previous validation dates are preserved.

## 53-mcopy-overlap

Exit 0

```text
test_destination_expands (test_model.TestCopy.test_destination_expands) ... ok
test_exact_gas_and_shortfall (test_model.TestCopy.test_exact_gas_and_shortfall) ... ok
test_inputs_and_fixture_unchanged (test_model.TestCopy.test_inputs_and_fixture_unchanged) ... ok
test_left_overlap (test_model.TestCopy.test_left_overlap) ... ok
test_model_capacity (test_model.TestCopy.test_model_capacity) ... ok
test_right_overlap (test_model.TestCopy.test_right_overlap) ... ok
test_small_domain_snapshot_oracle (test_model.TestCopy.test_small_domain_snapshot_oracle) ... ok
test_source_expands (test_model.TestCopy.test_source_expands) ... ok
test_unsafe_right_overlap (test_model.TestCopy.test_unsafe_right_overlap) ... ok
test_zero_length_huge_offsets (test_model.TestCopy.test_zero_length_huge_offsets) ... ok

----------------------------------------------------------------------
Ran 10 tests in 0.002s

OK
```

## 54-returndata-source-bounds

Exit 0

```text
test_creation_success_clears (test_model.TestReturn.test_creation_success_clears) ... ok
test_empty_call_clears (test_model.TestReturn.test_empty_call_clears) ... ok
test_exact_interval (test_model.TestReturn.test_exact_interval) ... ok
test_failed_call_has_data (test_model.TestReturn.test_failed_call_has_data) ... ok
test_gas_reject_preserves (test_model.TestReturn.test_gas_reject_preserves) ... ok
test_overlong_source (test_model.TestReturn.test_overlong_source) ... ok
test_subsequent_call_replaces (test_model.TestReturn.test_subsequent_call_replaces) ... ok
test_subtraction_bound_oracle (test_model.TestReturn.test_subtraction_bound_oracle) ... ok
test_unsafe_zero_fill (test_model.TestReturn.test_unsafe_zero_fill) ... ok
test_zero_at_end (test_model.TestReturn.test_zero_at_end) ... ok
test_zero_past_end (test_model.TestReturn.test_zero_past_end) ... ok

----------------------------------------------------------------------
Ran 11 tests in 0.001s

OK
```

## 55-initcode-metering

Exit 0

```text
test_create2_subtotal (test_model.TestInit.test_create2_subtotal) ... ok
test_exact_limit (test_model.TestInit.test_exact_limit) ... ok
test_instruction_size_abort (test_model.TestInit.test_instruction_size_abort) ... ok
test_invalid_input_no_marker (test_model.TestInit.test_invalid_input_no_marker) ... ok
test_monotone_words (test_model.TestInit.test_monotone_words) ... ok
test_rounding_boundaries (test_model.TestInit.test_rounding_boundaries) ... ok
test_short_gas_no_constructor (test_model.TestInit.test_short_gas_no_constructor) ... ok
test_tx_size_invalid (test_model.TestInit.test_tx_size_invalid) ... ok
test_unsafe_accepts_oversize (test_model.TestInit.test_unsafe_accepts_oversize) ... ok
test_unsafe_floor_undercharges (test_model.TestInit.test_unsafe_floor_undercharges) ... ok

----------------------------------------------------------------------
Ran 10 tests in 0.001s

OK
```

## 56-runtime-code-admission

Exit 0

```text
test_all_first_bytes (test_model.TestRuntime.test_all_first_bytes) ... ok
test_ef_prefix (test_model.TestRuntime.test_ef_prefix) ... ok
test_empty_runtime (test_model.TestRuntime.test_empty_runtime) ... ok
test_exact_limit (test_model.TestRuntime.test_exact_limit) ... ok
test_existing_registry_entry_unchanged (test_model.TestRuntime.test_existing_registry_entry_unchanged) ... ok
test_fe_prefix_is_admitted_not_executed (test_model.TestRuntime.test_fe_prefix_is_admitted_not_executed) ... ok
test_large_init_small_runtime (test_model.TestRuntime.test_large_init_small_runtime) ... ok
test_nonprefix_ef_allowed (test_model.TestRuntime.test_nonprefix_ef_allowed) ... ok
test_oversize_rejected (test_model.TestRuntime.test_oversize_rejected) ... ok
test_shortfall_preserves_registry (test_model.TestRuntime.test_shortfall_preserves_registry) ... ok
test_unsafe_checks_wrong_artifact (test_model.TestRuntime.test_unsafe_checks_wrong_artifact) ... ok
test_unsafe_publishes_before_deposit_check (test_model.TestRuntime.test_unsafe_publishes_before_deposit_check) ... ok

----------------------------------------------------------------------
Ran 12 tests in 0.001s

OK
```
