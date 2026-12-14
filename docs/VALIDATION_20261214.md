# Validation — December 14, 2026

Actual local runtime: 3.12.16 (main, Oct 26 2026, 14:08:45) [Clang 23.1.3 ]. Standard library only. Forty new test methods in four independent processes, all exit 0. No old lab suite rerun locally. Hosted CI must be checked at the final published SHA; its result is not inferred here.

## 69-ssz-branch-position
Working directory: labs/69-ssz-branch-position; command: `python3 -m unittest -v test_model`.
```text
test_all_small_tree_positions (test_model.TestBranch.test_all_small_tree_positions) ... ok
test_branch_order (test_model.TestBranch.test_branch_order) ... ok
test_exact_depth (test_model.TestBranch.test_exact_depth) ... ok
test_extra_root_bit_negative_control (test_model.TestBranch.test_extra_root_bit_negative_control) ... ok
test_four_leaf_manual_tree (test_model.TestBranch.test_four_leaf_manual_tree) ... ok
test_model_work_bounds (test_model.TestBranch.test_model_work_bounds) ... ok
test_node_widths (test_model.TestBranch.test_node_widths) ... ok
test_position_changes_answer (test_model.TestBranch.test_position_changes_answer) ... ok
test_root_identity (test_model.TestBranch.test_root_identity) ... ok
test_wrong_root (test_model.TestBranch.test_wrong_root) ... ok

----------------------------------------------------------------------
Ran 10 tests in 0.001s

OK
```

## 70-ssz-list-length
Working directory: labs/70-ssz-list-length; command: `python3 -m unittest -v test_model`.
```text
test_all_zero_lengths (test_model.TestList.test_all_zero_lengths) ... ok
test_bad_width (test_model.TestList.test_bad_width) ... ok
test_empty_manual (test_model.TestList.test_empty_manual) ... ok
test_empty_not_one_zero (test_model.TestList.test_empty_not_one_zero) ... ok
test_limits (test_model.TestList.test_limits) ... ok
test_manual_singleton (test_model.TestList.test_manual_singleton) ... ok
test_order (test_model.TestList.test_order) ... ok
test_over_limit (test_model.TestList.test_over_limit) ... ok
test_schema_capacity (test_model.TestList.test_schema_capacity) ... ok
test_trailing_zero_negative_control (test_model.TestList.test_trailing_zero_negative_control) ... ok

----------------------------------------------------------------------
Ran 10 tests in 0.027s

OK
```

## 71-scoped-record-projection
Working directory: labs/71-scoped-record-projection; command: `python3 -m unittest -v test_model`.
```text
test_bad_paging_and_duplicates (test_model.TestExport.test_bad_paging_and_duplicates) ... ok
test_deny_columns (test_model.TestExport.test_deny_columns) ... ok
test_fields_do_not_replace_scope_negative (test_model.TestExport.test_fields_do_not_replace_scope_negative) ... ok
test_interleaving_invariant (test_model.TestExport.test_interleaving_invariant) ... ok
test_invalid_context (test_model.TestExport.test_invalid_context) ... ok
test_limit_zero (test_model.TestExport.test_limit_zero) ... ok
test_no_global_count (test_model.TestExport.test_no_global_count) ... ok
test_no_input_mutation (test_model.TestExport.test_no_input_mutation) ... ok
test_scope_before_pagination (test_model.TestExport.test_scope_before_pagination) ... ok
test_subject_rows_and_count (test_model.TestExport.test_subject_rows_and_count) ... ok

----------------------------------------------------------------------
Ran 10 tests in 0.001s

OK
```

## 72-retained-copy-expiry
Working directory: labs/72-retained-copy-expiry; command: `python3 -m unittest -v test_model`.
```text
test_bad_receipt_is_atomic (test_model.TestExpiry.test_bad_receipt_is_atomic) ... ok
test_clone_inherits_deadline (test_model.TestExpiry.test_clone_inherits_deadline) ... ok
test_complete_known_inventory (test_model.TestExpiry.test_complete_known_inventory) ... ok
test_descendants_never_refresh (test_model.TestExpiry.test_descendants_never_refresh) ... ok
test_exact_deadline (test_model.TestExpiry.test_exact_deadline) ... ok
test_expired_copy_negative_control (test_model.TestExpiry.test_expired_copy_negative_control) ... ok
test_independent_expiry_and_clock (test_model.TestExpiry.test_independent_expiry_and_clock) ... ok
test_missing_receipt_stays_pending (test_model.TestExpiry.test_missing_receipt_stays_pending) ... ok
test_no_resurrection (test_model.TestExpiry.test_no_resurrection) ... ok
test_source_receipt_not_family_erasure (test_model.TestExpiry.test_source_receipt_not_family_erasure) ... ok

----------------------------------------------------------------------
Ran 10 tests in 0.001s

OK
```

Additional bounded fixtures inside the 40 methods: all 126 leaf positions across complete trees of depths 1–6; all 560 zero-list lengths across limits 1–32; 30 foreign-row insertion cases; a ten-copy derivative chain. These cases are synthetic regression checks, not independent incident reproductions. No official SSZ vectors, client suite, live data, EVM, RPC, filesystem erasure or production validation.
