# Ordered token batch accounting

Original AI-assisted educational model, prepared November19,2026. Not an incident replay, standard-compliant token/wallet implementation or production patch.

## Invariant

Process repeated token IDs against the evolving ledger, preserve per-ID totals and revert the entire batch on rejection.

## Run

Pinned runtime: CPython3.12.14, standard library only. From this directory:

```sh
python3 -m unittest -v test_model
```

Negative controls deliberately accept an unsafe transition; tests demonstrate the failure, rather than expecting the suite itself to fail. Read [exercise](EXERCISE.md) before [solution](SOLUTION.md).

## Threat model and limitations

No receiver callbacks, event emission, operator authorization, mint/burn, reentrancy, EVM execution or complete ERC-1155 implementation. Ledger inputs are trusted valid uint256 fixture balances.

## Source and attribution

Primary reference: https://eips.ethereum.org/EIPS/eip-1155 . ERC specification text is CC0; no upstream implementation or reference code copied. Repository license remains unselected. No personal discovery or sole-human-authorship claim. Actual dated results are in [validation](../../docs/VALIDATION_20261119.md), separate from hosted CI.

## Explain it yourself

Try repeated ID1 with amounts7 and7 from a balance10. Compare to a self-transfer with amounts10 and10. Explain why summing amounts before all self-transfers would reject a valid ordered sequence.

Why is the corrected guarantee narrower than a complete production implementation?
