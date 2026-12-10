# Lab 65 — Canonical RLP byte strings

Reject alternate encodings and incomplete envelopes before returning one bounded byte string.

## Reproduce

Pinned CI runtime: CPython 3.12.14, standard library only. Actual local validation uses CPython 3.12.16; see [dated results](../../docs/VALIDATION_20261210.md).

```sh
cd labs/65-canonical-rlp-bytes
python3 --version
python3 -m unittest -v test_model
```

Read [exercise](EXERCISE.md), predict the negative control, then compare the [solution](SOLUTION.md). Ten regression methods cover boundary vectors, rejection behavior and a deliberately weakened guard. No wallet, RPC, network, financial operation or dependency installation.

## Trust and limits

Only one RLP byte string, maximum 4096 payload bytes. Lists and nested structures are rejected, not decoded. Integer minimality is a separate schema rule: a byte string containing a leading zero remains a valid byte string. No transaction/header/signature or client-conformance claim. This is different from Lab 38 dynamic ABI encoding.

These are original synthetic educational models, not deployed patches or incident/exploit reproductions. Negative controls are comparisons local to these fixtures, not claims about an upstream defect. No upstream source copied.

## Primary reference

Inspected December 10, 2026: https://ethereum.org/developers/docs/data-structures-and-encoding/rlp/

EIP texts waive related rights via CC0; ethereum.org material is credited to its contributors. References are not installed libraries. AI assistance was used for implementation, tests and explanations; executable results are reported with actual provenance. No sole-human authorship, personal discovery or production-validation claim. Repository license remains unselected.
