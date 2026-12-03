# SSTORE refund transitions

Original AI-assisted educational model prepared December3,2026. No exploit replay or deployed patch.

## Invariant and threat model

Track original/current/new values and signed refund deltas for a prewarmed slot; rejection preserves the whole local fixture.

The deliberately unsafe path is a negative control for a mistaken model/estimator. The default implements the selected educational rule, not a production security guarantee.

## Reproduce

Hosted workflow runtime pin: CPython3.12.14. Actual local runtime: CPython3.12.16; standard library only.

```sh
cd labs/57-sstore-refund-transitions
python3 -m unittest -v test_model
```

Actual automated local CPython3.12.16 execution December3,2026: 10 tests in 0.001s, exit0. Hosted CI must be observed separately at the exact publication SHA. See [exercise](EXERCISE.md) and [separated solution](SOLUTION.md).

## Assumptions and limits

One prewarmed slot only; no cold surcharge, bytecode, nested-frame journaling, static mode, transaction settlement or fork detection. Constructor fields are trusted typed fixture state. Signed frame deltas are not automatically valid transaction-wide refund counters. Selected constants are READ100/SET20000/RESET2900/CLEAR4800. No claim that these rules apply to every current chain.

No wallet, RPC, live financial transaction, EVM/client implementation, human experiment or current fork attestation. Python integers are unbounded except explicit uint256 validation in Lab57.

## Sources and attribution

Primary references inspected December3,2026:
- https://eips.ethereum.org/EIPS/eip-2200
- https://eips.ethereum.org/EIPS/eip-2929
- https://eips.ethereum.org/EIPS/eip-3529

The linked specifications retain their author attribution and CC0 notices. Original synthetic Python implementation/tests; no upstream implementation copied. Repository license remains unselected. Maintained by Mohammad Khezer with AI assistance; no sole-human-authorship, discovery, affected-deployment or financial-loss claim. Article source is a separate handoff to the Medium publisher; no public article URL yet verified.
