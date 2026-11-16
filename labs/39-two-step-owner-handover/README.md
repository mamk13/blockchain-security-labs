# Lab 39 — Two-step owner handover

Separate nomination from authority: only the current pending candidate can accept; replacement or cancellation invalidates the old candidate.

## Reproduce

Pinned runtime: CPython 3.12.14. Standard library only; no dependency installation, network, wallet, chain RPC or financial transaction.

```sh
cd labs/39-two-step-owner-handover
python3 --version
python3 -m unittest -v test_model
```

Read [exercise](EXERCISE.md) before [solution](SOLUTION.md). See [dated validation](../../docs/VALIDATION_20261116.md) for actual local results; hosted CI is a separate observation.

## Invariant and threat model

Caller identities are authenticated string fixtures. The current owner can nominate or cancel; only a nonempty current pending identity can accept. Nomination preserves owner and protected limit. Acceptance changes owner and clears pending together. Failed operations preserve all state.

## Boundaries

Not an Ownable2Step implementation: None is a cancellation marker, not an Ethereum caller/address. Authentication, private keys, events, multisigs, delays, chain reorganization and inherited renounceOwnership behavior are excluded. There is no renounce method. The referenced OpenZeppelin release permits zero-address cancellation and includes inherited functionality; do not infer its entire API from this model. No external calls or concurrency.

## Sources and provenance

Primary conceptual reference inspected November 16, 2026: https://github.com/OpenZeppelin/openzeppelin-contracts/blob/v5.4.0/contracts/access/Ownable2Step.sol

Original AI-assisted synthetic implementation and tests for this collection; no upstream source copied. OpenZeppelin reference source is MIT-licensed; EIP-211 carries CC0. Sources are references, not installed dependencies. Existing repository license remains unselected. No personal discovery, sole-human-authorship, exploit replay, compiler/VM execution or production-validation claim.
