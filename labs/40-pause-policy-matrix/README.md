# Lab 40 — Pause policy matrix

Enforce every funding path during pause while preserving fixed-claim withdrawal under an explicitly selected escrow policy.

## Reproduce

Pinned runtime: CPython 3.12.14. Standard library only; no dependency installation, network, wallet, chain RPC or financial transaction.

```sh
cd labs/40-pause-policy-matrix
python3 --version
python3 -m unittest -v test_model
```

Read [exercise](EXERCISE.md) before [solution](SOLUTION.md). See [dated validation](../../docs/VALIDATION_20261116.md) for actual local results; hosted CI is a separate observation.

## Invariant and threat model

A trusted fixed-claim ledger starts with reserve 80 and claims 50/30. Guardian or admin may pause; only admin may resume. During pause both individual and batch funding reject; claims remain withdrawable only by their owner. Rejections preserve state and reserve equals total outstanding claims after every accepted action.

## Boundaries

Policy model only. Funding amount is a trusted matching receipt fixture; no tokens, callbacks, accounting disputes, price risk, losses, external effects, signature authentication or EVM rollback. Paid records an internal modeled payout, not a transfer. Permitting exits is justified only for the fully backed fixed claims assumed here; real incidents may require withdrawals to stop. No general emergency-response recommendation or OpenZeppelin implementation claim.

## Sources and provenance

Primary conceptual reference inspected November 16, 2026: https://github.com/OpenZeppelin/openzeppelin-contracts/blob/v5.4.0/contracts/utils/Pausable.sol

Original AI-assisted synthetic implementation and tests for this collection; no upstream source copied. OpenZeppelin reference source is MIT-licensed; EIP-211 carries CC0. Sources are references, not installed dependencies. Existing repository license remains unselected. No personal discovery, sole-human-authorship, exploit replay, compiler/VM execution or production-validation claim.
