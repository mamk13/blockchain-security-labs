# Local validation — December 17, 2026

3.12.16 (main, Dec  8 2026, 22:30:23) [Clang 23.1.3 ]

32 new test methods in four isolated processes, standard library only. CI runtime remains pinned CPython 3.12.14. No old suite rerun locally; final hosted result must be verified separately.

## 73-ssz-basic-vector-packing
Command: `python3 -m unittest -v test_model` in that lab directory.
```text
test_all_sizes (test_model.Tests.test_all_sizes) ... ok
test_exact_shape (test_model.Tests.test_exact_shape) ... ok
test_negative_control (test_model.Tests.test_negative_control) ... ok
test_order (test_model.Tests.test_order) ... ok
test_seventeen_boundary (test_model.Tests.test_seventeen_boundary) ... ok
test_single_chunk (test_model.Tests.test_single_chunk) ... ok
test_sixteen_boundary (test_model.Tests.test_sixteen_boundary) ... ok
test_type_and_range (test_model.Tests.test_type_and_range) ... ok

----------------------------------------------------------------------
Ran 8 tests in 0.001s

OK
```

## 74-ssz-bitlist-delimiter
Command: `python3 -m unittest -v test_model` in that lab directory.
```text
test_all_small_patterns (test_model.Tests.test_all_small_patterns) ... ok
test_byte_boundary (test_model.Tests.test_byte_boundary) ... ok
test_empty (test_model.Tests.test_empty) ... ok
test_fixture (test_model.Tests.test_fixture) ... ok
test_length_not_padding (test_model.Tests.test_length_not_padding) ... ok
test_limits_and_types (test_model.Tests.test_limits_and_types) ... ok
test_malformed (test_model.Tests.test_malformed) ... ok
test_negative_control (test_model.Tests.test_negative_control) ... ok

----------------------------------------------------------------------
Ran 8 tests in 0.003s

OK
```

## 75-scale-compact-u32
Command: `python3 -m unittest -v test_model` in that lab directory.
```text
test_envelope (test_model.Tests.test_envelope) ... ok
test_input_range (test_model.Tests.test_input_range) ... ok
test_many_roundtrips (test_model.Tests.test_many_roundtrips) ... ok
test_minimality (test_model.Tests.test_minimality) ... ok
test_mode_width (test_model.Tests.test_mode_width) ... ok
test_negative_control (test_model.Tests.test_negative_control) ... ok
test_truncation (test_model.Tests.test_truncation) ... ok
test_vectors (test_model.Tests.test_vectors) ... ok

----------------------------------------------------------------------
Ran 8 tests in 0.002s

OK
```

## 76-bitcoin-compactsize
Command: `python3 -m unittest -v test_model` in that lab directory.
```text
test_cap (test_model.Tests.test_cap) ... ok
test_many_roundtrips (test_model.Tests.test_many_roundtrips) ... ok
test_negative_control (test_model.Tests.test_negative_control) ... ok
test_nonminimal (test_model.Tests.test_nonminimal) ... ok
test_prefix_remainder (test_model.Tests.test_prefix_remainder) ... ok
test_truncation (test_model.Tests.test_truncation) ... ok
test_type_and_max (test_model.Tests.test_type_and_max) ... ok
test_vectors (test_model.Tests.test_vectors) ... ok

----------------------------------------------------------------------
Ran 8 tests in 0.002s

OK
```
