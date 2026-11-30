# Initcode size and pre-execution metering

Reject oversized initcode in the correct selected context and charge rounded words before any constructor marker.

## Reproduce

```sh
cd labs/55-initcode-metering
python3 -m unittest -v test_model
```

The tests compare deliberately unsafe behavior with corrected behavior and independent expected results. Read [exercise](EXERCISE.md), predict the boundary, then inspect [solution](SOLUTION.md).

Runtime: CPython3.12.14, standard library only. Synthetic local educational model; no RPC, wallet or financial transaction. No complete EVM, production patch or incident replay.

Limitations: Pinned EIP3860 selected rules, not automatic detection of any chain current fork. Size-only fixtures; no bytecode/hash execution. Gas input is remaining budget for this selected word subtotal only; excludes32000 creation base, calldata intrinsic costs, memory expansion, forwarding and constructor execution. No fee/refund accounting.

## Sources and provenance

- https://eips.ethereum.org/EIPS/eip-3860

Primary specifications supply selected semantics; model and fixtures are original AI-assisted educational work prepared November30,2026. No upstream implementation copied. Reference authors retain attribution at linked sources. No repository license selected or changed. Actual results are in docs/VALIDATION_20261130.md.
