# Lab 66 — Typed execution-request commitments

Separate grouping policy, empty-data exclusion and the nested SHA256 commitment from request validity.

## Reproduce

Pinned CI runtime: CPython 3.12.14, standard library only. Actual local validation uses CPython 3.12.16; see [dated results](../../docs/VALIDATION_20261210.md).

```sh
cd labs/66-typed-request-commitment
python3 --version
python3 -m unittest -v test_model
```

Read [exercise](EXERCISE.md), predict the negative control, then compare the [solution](SOLUTION.md). Ten regression methods cover boundary vectors, rejection behavior and a deliberately weakened guard. No wallet, RPC, network, financial operation or dependency installation.

## Trust and limits

Unique ascending type groups, including type-only groups, are a deliberately selected ingress policy. EIP-7685 requires ordering of committed nonempty types; this lab does not claim its extra ingress constraints are a full fork rule. Payload bytes remain opaque; a matching commitment is not semantic validity, authorization, inclusion or processing. No type-specific parser, RLP encoding, consensus client or chain operation.

These are original synthetic educational models, not deployed patches or incident/exploit reproductions. Negative controls are comparisons local to these fixtures, not claims about an upstream defect. No upstream source copied.

## Primary reference

Inspected December 10, 2026: https://eips.ethereum.org/EIPS/eip-7685

EIP texts waive related rights via CC0; ethereum.org material is credited to its contributors. References are not installed libraries. AI assistance was used for implementation, tests and explanations; executable results are reported with actual provenance. No sole-human authorship, personal discovery or production-validation claim. Repository license remains unselected.
