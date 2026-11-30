# Returned runtime-code admission

Validate the returned runtime bytes, their legacy-format prefix and deposit budget before publishing a code artifact.

## Reproduce

```sh
cd labs/56-runtime-code-admission
python3 -m unittest -v test_model
```

The tests compare deliberately unsafe behavior with corrected behavior and independent expected results. Read [exercise](EXERCISE.md), predict the boundary, then inspect [solution](SOLUTION.md).

Runtime: CPython3.12.14, standard library only. Synthetic local educational model; no RPC, wallet or financial transaction. No complete EVM, production patch or incident replay.

Limitations: Explicit legacy EIP170/EIP3541 policy, not EOF validation or a claim about every current fork/chain. Deposit gas is a selected200-per-byte subtotal, not total deployment cost. Registry models artifact publication only, not balances/nonces/constructor storage/receipt status or an actual client journal. Existence check is local registry policy, not EIP684.

## Sources and provenance

- https://eips.ethereum.org/EIPS/eip-170
- https://eips.ethereum.org/EIPS/eip-3541
- https://eips.ethereum.org/EIPS/eip-3860

Primary specifications supply selected semantics; model and fixtures are original AI-assisted educational work prepared November30,2026. No upstream implementation copied. Reference authors retain attribution at linked sources. No repository license selected or changed. Actual results are in docs/VALIDATION_20261130.md.
