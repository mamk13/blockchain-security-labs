# Lab 72 — Retained copy expiry

A derivative cannot refresh its source expiry; logical denial and acknowledged removal are different states.

## Reproduce

Pinned CI runtime CPython 3.12.14; actual local CPython 3.12.16 evidence is recorded in [dated validation](../../docs/VALIDATION_20261214.md). Standard library only, no dependency installation, wallet, network, RPC or financial transactions.

```sh
cd labs/72-retained-copy-expiry
python3 --version
python3 -m unittest -v test_model
```

Read the [exercise](EXERCISE.md), predict the negative control and compare the [solution](SOLUTION.md). Ten regression methods cover boundary conditions, input rejection and the selected invariant. Negative controls deliberately weaken a local guard; they are not upstream vulnerability claims.

## Trust and limits

Trusted monotonic nonnegative clock, preapproved expiry policy, complete known copy inventory and truthful deletion acknowledgments are assumptions. No actual file, backup, secure erasure, legal-retention recommendation, storage-provider acknowledgment or physical deletion occurs. Unknown copies and legal holds are outside the model. A clone is not a newly authorized retention period. This is a separate defensive exercise prompted by retention lessons, not Stacked incident code.

## Sources and provenance

Primary conceptual reference inspected December 14, 2026: https://stackedbitcoin.com/security-incident/

Original AI-assisted synthetic educational implementation and tests; no upstream code copied, incident reproduction, production patch, personal discovery or sole-human authorship. SSZ references are pinned to consensus-specs v1.4.0 (CC0), not a claim about a current client fork. OWASP/report material credited to its authors. Referenced licenses do not choose a license for this repository; its license remains unselected.
