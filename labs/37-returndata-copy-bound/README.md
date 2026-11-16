# Lab 37 — Return-data copy bound

Bound the caller-side copy before allocating the returned bytes, on both success and failure.

## Reproduce

Pinned runtime: CPython 3.12.14. Standard library only; no dependency installation, network, wallet, chain RPC or financial transaction.

```sh
cd labs/37-returndata-copy-bound
python3 --version
python3 -m unittest -v test_model
```

Read [exercise](EXERCISE.md) before [solution](SOLUTION.md). See [dated validation](../../docs/VALIDATION_20261116.md) for actual local results; hosted CI is a separate observation.

## Invariant and threat model

An untrusted callee controls result size. The configured cap and the buffer metadata/read fixture are trusted. Every accepted result is complete, at most cap bytes, and retains the original success flag. An oversized result triggers no modeled copy at all.

## Boundaries

This models requested Python copy lengths, not actual EVM gas, memory expansion, call overhead, child execution or compiler output. The huge-size fixture is rejected without allocating its claimed contents. A malicious Python fixture is outside the model. Real assembly must also select a bounded CALL output area before any later RETURNDATACOPY; a Solidity bytes allocation followed by a size check can already be too late. No generic proxy behavior or safe universal cap is claimed.

## Sources and provenance

Primary conceptual reference inspected November 16, 2026: https://eips.ethereum.org/EIPS/eip-211

Original AI-assisted synthetic implementation and tests for this collection; no upstream source copied. OpenZeppelin reference source is MIT-licensed; EIP-211 carries CC0. Sources are references, not installed dependencies. Existing repository license remains unselected. No personal discovery, sole-human-authorship, exploit replay, compiler/VM execution or production-validation claim.
