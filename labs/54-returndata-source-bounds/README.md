# Return-data source bounds and replacement

Check the complete source interval even for zero length; a subsequent call replaces the previous return buffer.

## Reproduce

```sh
cd labs/54-returndata-source-bounds
python3 -m unittest -v test_model
```

The tests compare deliberately unsafe behavior with corrected behavior and independent expected results. Read [exercise](EXERCISE.md), predict the boundary, then inspect [solution](SOLUTION.md).

Runtime: CPython3.12.14, standard library only. Synthetic local educational model; no RPC, wallet or financial transaction. No complete EVM, production patch or incident replay.

Limitations: Source failure is represented as IndexError, not simulated exceptional-halt gas consumption. Trusted call outcomes; no actual CALL/REVERT/CREATE. Selected destination-memory gas, artificial4096-byte cap, no ABI decoding or resource-bomb prevention.

## Sources and provenance

- https://eips.ethereum.org/EIPS/eip-211

Primary specifications supply selected semantics; model and fixtures are original AI-assisted educational work prepared November30,2026. No upstream implementation copied. Reference authors retain attribution at linked sources. No repository license selected or changed. Actual results are in docs/VALIDATION_20261130.md.
