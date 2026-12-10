# Lab 67 — Beacon-root timestamp identity

A modulo index is not the identity of a timestamp; require the stored timestamp tag to match.

## Reproduce

Pinned CI runtime: CPython 3.12.14, standard library only. Actual local validation uses CPython 3.12.16; see [dated results](../../docs/VALIDATION_20261210.md).

```sh
cd labs/67-beacon-root-timestamp-ring
python3 --version
python3 -m unittest -v test_model
```

Read [exercise](EXERCISE.md), predict the negative control, then compare the [solution](SOLUTION.md). Ten regression methods cover boundary vectors, rejection behavior and a deliberately weakened guard. No wallet, RPC, network, financial operation or dependency installation.

## Trust and limits

Trusted nonzero timestamp/root update fixtures; the system-write API is not externally reachable in this model. Reads use exact 32-byte uint256 input. Size 8191 is the specification default; small sizes accelerate collision tests. Genesis, EVM caller dispatch, gas, reorgs, SSZ proofs and consensus validation are excluded. The value is a parent beacon block root indexed by execution timestamp, not a state root or proof of finality.

These are original synthetic educational models, not deployed patches or incident/exploit reproductions. Negative controls are comparisons local to these fixtures, not claims about an upstream defect. No upstream source copied.

## Primary reference

Inspected December 10, 2026: https://eips.ethereum.org/EIPS/eip-4788

EIP texts waive related rights via CC0; ethereum.org material is credited to its contributors. References are not installed libraries. AI assistance was used for implementation, tests and explanations; executable results are reported with actual provenance. No sole-human authorship, personal discovery or production-validation claim. Repository license remains unselected.
