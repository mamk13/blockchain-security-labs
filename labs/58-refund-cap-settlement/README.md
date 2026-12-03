# Refund cap settlement

Original AI-assisted educational model prepared December3,2026. No exploit replay or deployed patch.

## Invariant and threat model

Apply a selected transaction refund cap after execution; refund units cannot fund the next operation.

The deliberately unsafe path is a negative control for a mistaken model/estimator. The default implements the selected educational rule, not a production security guarantee.

## Reproduce

Hosted workflow runtime pin: CPython3.12.14. Actual local runtime: CPython3.12.16; standard library only.

```sh
cd labs/58-refund-cap-settlement
python3 -m unittest -v test_model
```

Actual automated local CPython3.12.16 execution December3,2026: 10 tests in 0.020s, exit0. Hosted CI must be observed separately at the exact publication SHA. See [exercise](EXERCISE.md) and [separated solution](SOLUTION.md).

## Assumptions and limits

Trusted aggregate gross-gas and nonnegative transaction counter fixtures. No generation/journaling of refunds, failed-call or transaction processing, calldata floor, fee price, payer balance or monetary refund is implemented. Released units are arithmetic, not an actual transfer. Do not feed a negative frame-local delta directly into this transaction interface.

No wallet, RPC, live financial transaction, EVM/client implementation, human experiment or current fork attestation. Python integers are unbounded except explicit uint256 validation in Lab57.

## Sources and attribution

Primary references inspected December3,2026:
- https://eips.ethereum.org/EIPS/eip-3529

The linked specifications retain their author attribution and CC0 notices. Original synthetic Python implementation/tests; no upstream implementation copied. Repository license remains unselected. Maintained by Mohammad Khezer with AI assistance; no sole-human-authorship, discovery, affected-deployment or financial-loss claim. Article source is a separate handoff to the Medium publisher; no public article URL yet verified.
