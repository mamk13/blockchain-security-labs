# Lab 69 — SSZ branch position

Bind branch depth and left/right hash order to an independently selected generalized index.

## Reproduce

Pinned CI runtime CPython 3.12.14; actual local CPython 3.12.16 evidence is recorded in [dated validation](../../docs/VALIDATION_20261214.md). Standard library only, no dependency installation, wallet, network, RPC or financial transactions.

```sh
cd labs/69-ssz-branch-position
python3 --version
python3 -m unittest -v test_model
```

Read the [exercise](EXERCISE.md), predict the negative control and compare the [solution](SOLUTION.md). Ten regression methods cover boundary conditions, input rejection and the selected invariant. Negative controls deliberately weaken a local guard; they are not upstream vulnerability claims.

## Trust and limits

Single branches of32-byte nodes, maximum depth32 (chosen work bound). Caller identity, trusted root selection and schema-derived generalized index are external obligations. No SSZ parsing, multiproofs, fork selection, finality, chain RPC, signatures or proof of leaf semantics. Different from Lab14 allocation binding.

## Sources and provenance

Primary conceptual reference inspected December 14, 2026: https://github.com/ethereum/consensus-specs/blob/v1.4.0/ssz/merkle-proofs.md

Original AI-assisted synthetic educational implementation and tests; no upstream code copied, incident reproduction, production patch, personal discovery or sole-human authorship. SSZ references are pinned to consensus-specs v1.4.0 (CC0), not a claim about a current client fork. OWASP/report material credited to its authors. Referenced licenses do not choose a license for this repository; its license remains unselected.
