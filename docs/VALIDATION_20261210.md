# Validation — December 10, 2026

Actual local runtime: 3.12.16 (main, Oct 26 2026, 14:08:45) [Clang 23.1.3 ]. Standard library only. Forty new test methods in four independent processes, all exit0. No old lab suite rerun locally. Hosted CI must be checked at the final published SHA; its result is not inferred here.

## 65-canonical-rlp-bytes
Working directory: labs/65-canonical-rlp-bytes; command: `python3 -m unittest -v test_model`.
```text
test_all_proper_prefixes (test_model.TestRLP.test_all_proper_prefixes) ... ok
test_all_single_bytes (test_model.TestRLP.test_all_single_bytes) ... ok
test_bytes_are_not_integer_validation (test_model.TestRLP.test_bytes_are_not_integer_validation) ... ok
test_caps (test_model.TestRLP.test_caps) ... ok
test_leading_zero_length (test_model.TestRLP.test_leading_zero_length) ... ok
test_length_boundaries (test_model.TestRLP.test_length_boundaries) ... ok
test_literal_vectors (test_model.TestRLP.test_literal_vectors) ... ok
test_long_form_for_short (test_model.TestRLP.test_long_form_for_short) ... ok
test_nonminimal_single_negative_control (test_model.TestRLP.test_nonminimal_single_negative_control) ... ok
test_trailing_and_lists (test_model.TestRLP.test_trailing_and_lists) ... ok

----------------------------------------------------------------------
Ran 10 tests in 0.001s

OK
```

## 66-typed-request-commitment
Working directory: labs/66-typed-request-commitment; command: `python3 -m unittest -v test_model`.
```text
test_bad_order_and_duplicates (test_model.TestRequests.test_bad_order_and_duplicates) ... ok
test_empty_literal (test_model.TestRequests.test_empty_literal) ... ok
test_empty_type_groups_do_not_change_digest (test_model.TestRequests.test_empty_type_groups_do_not_change_digest) ... ok
test_including_empty_negative_control (test_model.TestRequests.test_including_empty_negative_control) ... ok
test_input_not_modified (test_model.TestRequests.test_input_not_modified) ... ok
test_mutation_sensitivity (test_model.TestRequests.test_mutation_sensitivity) ... ok
test_no_type_rejected (test_model.TestRequests.test_no_type_rejected) ... ok
test_opaque_data_preserved (test_model.TestRequests.test_opaque_data_preserved) ... ok
test_two_stage_hash_and_type_binding (test_model.TestRequests.test_two_stage_hash_and_type_binding) ... ok
test_verify_length_and_mismatch (test_model.TestRequests.test_verify_length_and_mismatch) ... ok

----------------------------------------------------------------------
Ran 10 tests in 0.001s

OK
```

## 67-beacon-root-timestamp-ring
Working directory: labs/67-beacon-root-timestamp-ring; command: `python3 -m unittest -v test_model`.
```text
test_bounded_storage_and_tag_oracle (test_model.TestRootHistory.test_bounded_storage_and_tag_oracle) ... ok
test_collision_negative_control (test_model.TestRootHistory.test_collision_negative_control) ... ok
test_exact_lookup (test_model.TestRootHistory.test_exact_lookup) ... ok
test_rejection_preserves_state (test_model.TestRootHistory.test_rejection_preserves_state) ... ok
test_repeated_parent_root_different_times (test_model.TestRootHistory.test_repeated_parent_root_different_times) ... ok
test_skipped_timestamp_alias (test_model.TestRootHistory.test_skipped_timestamp_alias) ... ok
test_uint256_boundary (test_model.TestRootHistory.test_uint256_boundary) ... ok
test_unwritten_rejected (test_model.TestRootHistory.test_unwritten_rejected) ... ok
test_zero_and_width (test_model.TestRootHistory.test_zero_and_width) ... ok
test_zero_root_is_a_value (test_model.TestRootHistory.test_zero_root_is_a_value) ... ok

----------------------------------------------------------------------
Ran 10 tests in 0.001s

OK
```

## 68-execution-history-window
Working directory: labs/68-execution-history-window; command: `python3 -m unittest -v test_model`.
```text
test_activation_does_not_backfill (test_model.TestBlockHistory.test_activation_does_not_backfill) ... ok
test_configuration (test_model.TestBlockHistory.test_configuration) ... ok
test_exhaustive_small_windows (test_model.TestBlockHistory.test_exhaustive_small_windows) ... ok
test_full_warmup (test_model.TestBlockHistory.test_full_warmup) ... ok
test_parent_written_before_lookup (test_model.TestBlockHistory.test_parent_written_before_lookup) ... ok
test_sequential_rejection_atomicity (test_model.TestBlockHistory.test_sequential_rejection_atomicity) ... ok
test_stale_alias_negative_control (test_model.TestBlockHistory.test_stale_alias_negative_control) ... ok
test_unborn_current_and_future (test_model.TestBlockHistory.test_unborn_current_and_future) ... ok
test_width (test_model.TestBlockHistory.test_width) ... ok
test_window_endpoints (test_model.TestBlockHistory.test_window_endpoints) ... ok

----------------------------------------------------------------------
Ran 10 tests in 0.015s

OK
```

Additional fixtures inside the40 methods: all256 one-byte RLP values, all259 proper prefixes of a256-byte encoded payload;24 single-bit request-payload mutations;297 timestamp queries against a last-tag oracle over three ring sizes;8640 block-height/query pairs over nine small windows. These are bounded synthetic checks, not independent incident reproductions. No official client test suite, EVM gas, deployment bytecode, wallet, RPC, asset transfer, exploit or production validation.
