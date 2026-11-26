# Validation — November26,2026

Runtime: CPython3.12.14, standard library only. Command in each directory: `python3 -m unittest -v test_model`. Four isolated processes;41 tests passed, exit0. Timing below is unittest-reported duration, not compilation or host startup.

|Lab|Tests|Duration|Exit|
|---|---:|---:|---:|
|49-token-account-identity|10|0.001s|0|
|50-cpi-capability-forwarding|10|0.000s|0|
|51-selfdestruct-lifecycle|10|0.001s|0|
|52-creation-occupancy|11|0.001s|0|

Tests include deliberately unsafe negative controls, rejection integrity, privilege-lattice enumeration, balance conservation and creation occupancy combinations. No source from old labs changed or counted again. Local output is not hosted CI; verify the exact published SHA separately. No actual Solana/EVM execution, cryptographic or live financial testing.

## 49-token-account-identity

```text
test_boundary_amounts (test_model.TestIdentity.test_boundary_amounts) ... ok
test_drain_exact (test_model.TestIdentity.test_drain_exact) ... ok
test_each_identity_dimension (test_model.TestIdentity.test_each_identity_dimension) ... ok
test_fake_program_negative_control (test_model.TestIdentity.test_fake_program_negative_control) ... ok
test_original_is_unchanged (test_model.TestIdentity.test_original_is_unchanged) ... ok
test_reject_preserves_input (test_model.TestIdentity.test_reject_preserves_input) ... ok
test_signer_is_not_authority (test_model.TestIdentity.test_signer_is_not_authority) ... ok
test_small_domain_conservation (test_model.TestIdentity.test_small_domain_conservation) ... ok
test_uninitialized (test_model.TestIdentity.test_uninitialized) ... ok
test_valid (test_model.TestIdentity.test_valid) ... ok

----------------------------------------------------------------------
Ran 10 tests in 0.001s

OK
```

## 50-cpi-capability-forwarding

```text
test_allowlist_alone_not_least_privilege (test_model.TestCaps.test_allowlist_alone_not_least_privilege) ... ok
test_exhaustive_privilege_lattice (test_model.TestCaps.test_exhaustive_privilege_lattice) ... ok
test_minimal (test_model.TestCaps.test_minimal) ... ok
test_missing (test_model.TestCaps.test_missing) ... ok
test_output_not_alias (test_model.TestCaps.test_output_not_alias) ... ok
test_readonly_downgrade (test_model.TestCaps.test_readonly_downgrade) ... ok
test_rejection_preserves_inputs (test_model.TestCaps.test_rejection_preserves_inputs) ... ok
test_signer_escalation (test_model.TestCaps.test_signer_escalation) ... ok
test_untrusted_negative_control (test_model.TestCaps.test_untrusted_negative_control) ... ok
test_writable_escalation (test_model.TestCaps.test_writable_escalation) ... ok

----------------------------------------------------------------------
Ran 10 tests in 0.000s

OK
```

## 51-selfdestruct-lifecycle

```text
test_fresh_deletion_is_deferred (test_model.TestDestruct.test_fresh_deletion_is_deferred) ... ok
test_fresh_self_burn (test_model.TestDestruct.test_fresh_self_burn) ... ok
test_multiple_transfers_no_double_credit (test_model.TestDestruct.test_multiple_transfers_no_double_credit) ... ok
test_old_keeps_identity (test_model.TestDestruct.test_old_keeps_identity) ... ok
test_old_self_no_burn (test_model.TestDestruct.test_old_self_no_burn) ... ok
test_old_transfers (test_model.TestDestruct.test_old_transfers) ... ok
test_rejected_missing_unchanged (test_model.TestDestruct.test_rejected_missing_unchanged) ... ok
test_small_domain_conservation (test_model.TestDestruct.test_small_domain_conservation) ... ok
test_unsafe_old_deletion (test_model.TestDestruct.test_unsafe_old_deletion) ... ok
test_zero_balance_still_deletes_fresh (test_model.TestDestruct.test_zero_balance_still_deletes_fresh) ... ok

----------------------------------------------------------------------
Ran 10 tests in 0.001s

OK
```

## 52-creation-occupancy

```text
test_absent (test_model.TestCreate.test_absent) ... ok
test_code_blocks_even_no_nonce (test_model.TestCreate.test_code_blocks_even_no_nonce) ... ok
test_constructor_failure_restores_prefund (test_model.TestCreate.test_constructor_failure_restores_prefund) ... ok
test_exhaustive_occupancy (test_model.TestCreate.test_exhaustive_occupancy) ... ok
test_failure_removes_new_destination (test_model.TestCreate.test_failure_removes_new_destination) ... ok
test_invalid_endowment (test_model.TestCreate.test_invalid_endowment) ... ok
test_nonce_blocks_even_no_code (test_model.TestCreate.test_nonce_blocks_even_no_code) ... ok
test_prefund (test_model.TestCreate.test_prefund) ... ok
test_recursive_same_destination_rejected (test_model.TestCreate.test_recursive_same_destination_rejected) ... ok
test_unsafe_prefund_rejection (test_model.TestCreate.test_unsafe_prefund_rejection) ... ok
test_unsafe_recursive_creation (test_model.TestCreate.test_unsafe_recursive_creation) ... ok

----------------------------------------------------------------------
Ran 11 tests in 0.001s

OK
```

