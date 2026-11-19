# Contract signature result validation

Original AI-assisted educational model, prepared November19,2026. Not an incident replay, standard-compliant token/wallet implementation or production patch.

## Invariant

A completed wallet call is not approval: require successful transport and an ABI-padded ERC-1271 magic response.

## Run

Pinned runtime: CPython3.12.14, standard library only. From this directory:

```sh
python3 -m unittest -v test_model
```

Negative controls deliberately accept an unsafe transition; tests demonstrate the failure, rather than expecting the suite itself to fail. Read [exercise](EXERCISE.md) before [solution](SOLUTION.md).

## Threat model and limitations

No cryptography, EOA fallback, STATICCALL enforcement, gas/return-data resource limits, ERC-6492 deployment, on-chain execution or production wallet integration. A hostile fixture can lie; the trusted signer contract is an assumption. Strict padding is a chosen consumer policy, not a universal interoperability claim.

## Source and attribution

Primary reference: https://eips.ethereum.org/EIPS/eip-1271 . ERC specification text is CC0; no upstream implementation or reference code copied. Repository license remains unselected. No personal discovery or sole-human-authorship claim. Actual dated results are in [validation](../../docs/VALIDATION_20261119.md), separate from hosted CI.

## Explain it yourself

Make the wallet return an invalid magic value without reverting. Can a transport-success-only consumer distinguish it? Test empty, four-byte,31-byte, dirty-padded and reverted responses separately.

Why is the corrected guarantee narrower than a complete production implementation?
