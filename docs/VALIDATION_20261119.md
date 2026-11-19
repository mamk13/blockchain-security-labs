# Validation — November19,2026

Runtime: CPython3.12.14, standard library only. Each new lab ran in a separate local process, from its own directory: `python3 -m unittest -v test_model`.

| Lab | Tests | Time | Exit |
|---|---:|---:|---:|
|41 token approval lifetime|10|0.001s|0|
|42 ordered token batch|10|0.002s|0|
|43 trusted forwarder context|10|0.001s|0|
|44 contract signature result|12|0.006s|0|

Total42 tests. Negative controls assert the unsafe outcome while corrected cases enforce the selected invariant. Lab42 enumerates588 small duplicate-amount/destination cases; Lab43 compares390 context cases plus20 short inputs; Lab44 rejects8160 one-byte first-word mutations and32 truncated prefixes.

No Solidity compilation, EVM, chain RPC, real signatures or financial transfer. No incident replay or production validation. Fixtures are not implementations of the referenced ERCs. Lab42's copy-on-write models atomicity without callbacks. Lab44 does not enforce STATICCALL or bound wallet gas/return-data copying. Sources and threat assumptions are in each README. Existing suites were not rerun locally; the preserved hosted workflow runs all44 suites. Hosted results must be checked separately at the exact new commit.
