# Calldata floor admission

Original AI-assisted educational model prepared December3,2026. No exploit replay or deployed patch.

## Invariant and threat model

Distinguish ordinary intrinsic cost, a calldata-dependent reservation floor and post-refund selected gas usage.

The deliberately unsafe path is a negative control for a mistaken model/estimator. The default implements the selected educational rule, not a production security guarantee.

## Reproduce

Hosted workflow runtime pin: CPython3.12.14. Actual local runtime: CPython3.12.16; standard library only.

```sh
cd labs/60-calldata-floor
python3 -m unittest -v test_model
```

Actual automated local CPython3.12.16 execution December3,2026: 11 tests in 0.002s, exit0. Hosted CI must be observed separately at the exact publication SHA. See [exercise](EXERCISE.md) and [separated solution](SOLUTION.md).

## Assumptions and limits

Explicitly selected ordinary-call fixtures with nonnegative execution gas already adjusted for refunds; no transaction creation, access list, EIP-7702 authorization, exceptional execution, refund generation, sender funds, fee price or blob costs. The two labs on admission are not a combined transaction estimator. No current chain activation or receipt generalization is claimed.

No wallet, RPC, live financial transaction, EVM/client implementation, human experiment or current fork attestation. Python integers are unbounded except explicit uint256 validation in Lab57.

## Sources and attribution

Primary references inspected December3,2026:
- https://eips.ethereum.org/EIPS/eip-7623

The linked specifications retain their author attribution and CC0 notices. Original synthetic Python implementation/tests; no upstream implementation copied. Repository license remains unselected. Maintained by Mohammad Khezer with AI assistance; no sole-human-authorship, discovery, affected-deployment or financial-loss claim. Article source is a separate handoff to the Medium publisher; no public article URL yet verified.
