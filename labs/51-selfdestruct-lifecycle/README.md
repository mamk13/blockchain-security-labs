# SELFDESTRUCT lifecycle

Under selected EIP-6780 semantics, distinguish balance movement from deletion and defer same-transaction creation deletion until finalization.

## Run

Pinned runtime: CPython 3.12.14; standard library only.

```sh
python3 -m unittest -v test_model
```

Run inside this lab directory. Negative controls demonstrate deliberately wrong behavior; accepted transitions and rejection integrity are checked independently.

## Reference and provenance

https://eips.ethereum.org/EIPS/eip-6780 (Ballet, Buterin, Feist; CC0) and https://eips.ethereum.org/EIPS/eip-1014 (Buterin).

Original synthetic educational model and tests prepared with AI assistance November 26, 2026. No upstream code copied; no human-only authorship, incident discovery or exploit reconstruction claimed. Repository license remains unselected. Source licenses do not relicense this collection.

## Limitations

Post-EIP-6780 successful-path ledger abstraction. No opcode interpreter, gas, refunds, precompiles, access lists, nested frames, CREATE2 hashing or fork detection. Atomic rejection is selected model behavior; production SELFDESTRUCT has additional gas/failure rules. Finalization models scheduled deletion, not client internals.

[Exercise](EXERCISE.md) · [Solution](SOLUTION.md) · [Dated validation](../../docs/VALIDATION_20261126.md)
