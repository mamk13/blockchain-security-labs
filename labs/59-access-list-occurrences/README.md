# Access-list occurrence accounting

Original AI-assisted educational model prepared December3,2026. No exploit replay or deployed patch.

## Invariant and threat model

Charge supplied list occurrences while warming distinct address/key pairs; deduplicating execution sets must not deduplicate the bill.

The deliberately unsafe path is a negative control for a mistaken model/estimator. The default implements the selected educational rule, not a production security guarantee.

## Reproduce

Hosted workflow runtime pin: CPython3.12.14. Actual local runtime: CPython3.12.16; standard library only.

```sh
cd labs/59-access-list-occurrences
python3 -m unittest -v test_model
```

Actual automated local CPython3.12.16 execution December3,2026: 10 tests in 0.001s, exit0. Hosted CI must be observed separately at the exact publication SHA. See [exercise](EXERCISE.md) and [separated solution](SOLUTION.md).

## Assumptions and limits

Only decoded-list shape, selected per-occurrence charges and new warm sets. No RLP, signature, chain ID, transaction gas limit, pre-existing initial warm sets, actual storage access, net gas savings or live fork support. Bytes are synthetic. Returned immutable sets are independent of input list mutation.

No wallet, RPC, live financial transaction, EVM/client implementation, human experiment or current fork attestation. Python integers are unbounded except explicit uint256 validation in Lab57.

## Sources and attribution

Primary references inspected December3,2026:
- https://eips.ethereum.org/EIPS/eip-2930

The linked specifications retain their author attribution and CC0 notices. Original synthetic Python implementation/tests; no upstream implementation copied. Repository license remains unselected. Maintained by Mohammad Khezer with AI assistance; no sole-human-authorship, discovery, affected-deployment or financial-loss claim. Article source is a separate handoff to the Medium publisher; no public article URL yet verified.
