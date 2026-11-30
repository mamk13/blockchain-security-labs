# MCOPY overlap and expansion

Snapshot source bytes before an overlapping move; charge selected expansion before allocation; zero-length copies do not expand memory.

## Reproduce

```sh
cd labs/53-mcopy-overlap
python3 -m unittest -v test_model
```

The tests compare deliberately unsafe behavior with corrected behavior and independent expected results. Read [exercise](EXERCISE.md), predict the boundary, then inspect [solution](SOLUTION.md).

Runtime: CPython3.12.14, standard library only. Synthetic local educational model; no RPC, wallet or financial transaction. No complete EVM, production patch or incident replay.

Limitations: 4096-byte allocation cap is teaching policy, not an EVM limit. Selected MCOPY/memory gas only; no stack, bytecode, frame failure or fork activation. Valid input memory is word-aligned. Python allocation behavior is not a client-performance recommendation.

## Sources and provenance

- https://eips.ethereum.org/EIPS/eip-5656

Primary specifications supply selected semantics; model and fixtures are original AI-assisted educational work prepared November30,2026. No upstream implementation copied. Reference authors retain attribution at linked sources. No repository license selected or changed. Actual results are in docs/VALIDATION_20261130.md.
