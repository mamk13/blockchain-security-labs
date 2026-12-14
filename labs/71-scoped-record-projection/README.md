# Lab 71 — Scoped record projection

Apply trusted subject scope before field projection, pagination and returned count.

## Reproduce

Pinned CI runtime CPython 3.12.14; actual local CPython 3.12.16 evidence is recorded in [dated validation](../../docs/VALIDATION_20261214.md). Standard library only, no dependency installation, wallet, network, RPC or financial transactions.

```sh
cd labs/71-scoped-record-projection
python3 --version
python3 -m unittest -v test_model
```

Read the [exercise](EXERCISE.md), predict the negative control and compare the [solution](SOLUTION.md). Ten regression methods cover boundary conditions, input rejection and the selected invariant. Negative controls deliberately weaken a local guard; they are not upstream vulnerability claims.

## Trust and limits

Trusted subject context and immutable field policy fixtures, not a login/session system. Every Row is well-formed trusted input. No SQL, database, network, identifiers from real customers, cryptography, encryption, key management or side-channel protection. Scope-before-projection is an original defensive exercise, not a claimed Stacked implementation defect or reconstruction. Masking fields does not anonymize relationships.

## Sources and provenance

Primary conceptual reference inspected December 14, 2026: https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html

Original AI-assisted synthetic educational implementation and tests; no upstream code copied, incident reproduction, production patch, personal discovery or sole-human authorship. SSZ references are pinned to consensus-specs v1.4.0 (CC0), not a claim about a current client fork. OWASP/report material credited to its authors. Referenced licenses do not choose a license for this repository; its license remains unselected.
