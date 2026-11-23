# Validation — November23,2026

CPython3.12.14, standard library only. Four separate processes ran `python3 -m unittest -v test_model` from the four new lab directories. All41 tests passed; no test execution is attributed to a human.

```text
45-authorization-phase-persistence
test_bad_tuple_does_not_abort_later (test_model.Tests.test_bad_tuple_does_not_abort_later) ... ok
test_clear_also_persists (test_model.Tests.test_clear_also_persists) ... ok
test_domain_nonce_signature_matrix (test_model.Tests.test_domain_nonce_signature_matrix) ... ok
test_failure_keeps_authority_not_execution (test_model.Tests.test_failure_keeps_authority_not_execution) ... ok
test_last_valid_not_last_tuple (test_model.Tests.test_last_valid_not_last_tuple) ... ok
test_negative_control_erases_authority (test_model.Tests.test_negative_control_erases_authority) ... ok
test_ordinary_code_excluded (test_model.Tests.test_ordinary_code_excluded) ... ok
test_replay_cannot_replace (test_model.Tests.test_replay_cannot_replace) ... ok
test_self_sponsored_order (test_model.Tests.test_self_sponsored_order) ... ok
test_success_execution (test_model.Tests.test_success_execution) ... ok

----------------------------------------------------------------------
Ran 10 tests in 0.002s

OK

46-warm-access-rollback
test_all_two_level_outcomes (test_model.Tests.test_all_two_level_outcomes) ... ok
test_ancestor_failure_removes_successful_descendant (test_model.Tests.test_ancestor_failure_removes_successful_descendant) ... ok
test_call_target_stays_warm_in_parent (test_model.Tests.test_call_target_stays_warm_in_parent) ... ok
test_failed_child_slot_is_cold_again (test_model.Tests.test_failed_child_slot_is_cold_again) ... ok
test_gas_charges_not_refunded (test_model.Tests.test_gas_charges_not_refunded) ... ok
test_inner_address_is_cold_again (test_model.Tests.test_inner_address_is_cold_again) ... ok
test_negative_control_leaks_child_slot (test_model.Tests.test_negative_control_leaks_child_slot) ... ok
test_parent_warmth_survives_child_failure (test_model.Tests.test_parent_warmth_survives_child_failure) ... ok
test_storage_owner_separates_keys (test_model.Tests.test_storage_owner_separates_keys) ... ok
test_success_keeps_descendant_warmth (test_model.Tests.test_success_keeps_descendant_warmth) ... ok

----------------------------------------------------------------------
Ran 10 tests in 0.001s

OK

47-execution-fee-settlement
test_affordability_uses_max_not_estimate (test_model.Tests.test_affordability_uses_max_not_estimate) ... ok
test_base_above_cap (test_model.Tests.test_base_above_cap) ... ok
test_cap_not_price (test_model.Tests.test_cap_not_price) ... ok
test_failed_execution_still_pays (test_model.Tests.test_failed_execution_still_pays) ... ok
test_invalid_units_and_gas (test_model.Tests.test_invalid_units_and_gas) ... ok
test_negative_control_exceeds_cap (test_model.Tests.test_negative_control_exceeds_cap) ... ok
test_priority_clipped (test_model.Tests.test_priority_clipped) ... ok
test_small_fee_domain_conservation (test_model.Tests.test_small_fee_domain_conservation) ... ok
test_tip_above_cap (test_model.Tests.test_tip_above_cap) ... ok
test_value_only_moves_on_success (test_model.Tests.test_value_only_moves_on_success) ... ok

----------------------------------------------------------------------
Ran 10 tests in 0.003s

OK

48-blob-fee-admission
test_blob_cap_checked_independently (test_model.Tests.test_blob_cap_checked_independently) ... ok
test_blob_fee_has_no_priority_component (test_model.Tests.test_blob_fee_has_no_priority_component) ... ok
test_caps_are_not_prices (test_model.Tests.test_caps_are_not_prices) ... ok
test_combined_affordability (test_model.Tests.test_combined_affordability) ... ok
test_count_policy_is_explicit (test_model.Tests.test_count_policy_is_explicit) ... ok
test_exact_maximum_balance_and_one_less (test_model.Tests.test_exact_maximum_balance_and_one_less) ... ok
test_failure_restores_value_not_fees (test_model.Tests.test_failure_restores_value_not_fees) ... ok
test_malformed_fixture (test_model.Tests.test_malformed_fixture) ... ok
test_matrix (test_model.Tests.test_matrix) ... ok
test_negative_control_forgets_blob_affordability (test_model.Tests.test_negative_control_forgets_blob_affordability) ... ok
test_negative_control_refunds_failed_blob (test_model.Tests.test_negative_control_refunds_failed_blob) ... ok

----------------------------------------------------------------------
Ran 11 tests in 0.002s

OK

```

Model limitations and source attribution are in each README. Hosted CI must be verified at the exact publication SHA; no release or production validation is claimed by this local record.
