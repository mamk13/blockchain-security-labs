# Lab 38 — Canonical dynamic ABI policy

Reject truncated, overlapping-head, gapped, oversized or noncanonical input before accepting exactly one (uint256, bytes) encoding.

## Reproduce

Pinned runtime: CPython 3.12.14. Standard library only; no dependency installation, network, wallet, chain RPC or financial transaction.

```sh
cd labs/38-canonical-dynamic-abi
python3 --version
python3 -m unittest -v test_model
```

Read [exercise](EXERCISE.md) before [solution](SOLUTION.md). See [dated validation](../../docs/VALIDATION_20261116.md) for actual local results; hosted CI is a separate observation.

## Invariant and threat model

An untrusted producer supplies already materialized bytes. The schema is exactly (uint256, bytes), without a function selector; payload limit 256 is application policy. Accepted encodings roundtrip byte-for-byte under encode, with offset 64, complete length/payload, zero padding and no trailing data.

## Boundaries

Not a general ABI library or emulation of abi.decode. Nested tuples, arrays, strings, selectors, signed words, cryptography, compiler behavior and calldata gas are excluded. Solidity 0.8.30 documentation explicitly says its decoder does not enforce strict encoding mode. Rejection of all gaps/trailing data here is chosen application policy, not a claim that every such byte sequence is unsafe under every ABI consumer. Input is already allocated, so this cannot replace Lab 37.

## Sources and provenance

Primary conceptual reference inspected November 16, 2026: https://docs.soliditylang.org/en/v0.8.30/abi-spec.html

Original AI-assisted synthetic implementation and tests for this collection; no upstream source copied. OpenZeppelin reference source is MIT-licensed; EIP-211 carries CC0. Sources are references, not installed dependencies. Existing repository license remains unselected. No personal discovery, sole-human-authorship, exploit replay, compiler/VM execution or production-validation claim.
