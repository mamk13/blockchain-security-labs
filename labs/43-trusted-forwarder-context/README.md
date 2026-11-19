# Trusted forwarder context

Original AI-assisted educational model, prepared November19,2026. Not an incident replay, standard-compliant token/wallet implementation or production patch.

## Invariant

Only a currently trusted immediate caller with at least20 calldata bytes can supply a forwarded sender suffix.

## Run

Pinned runtime: CPython3.12.14, standard library only. From this directory:

```sh
python3 -m unittest -v test_model
```

Negative controls deliberately accept an unsafe transition; tests demonstrate the failure, rather than expecting the suite itself to fail. Read [exercise](EXERCISE.md) before [solution](SOLUTION.md).

## Threat model and limitations

No forwarder implementation, signature verification, nonce/deadline policy, gas/value semantics, nested delegatecall or multicall. Forwarder trust is an explicit fixture assumption; a trusted malicious forwarder can still impersonate senders.

## Source and attribution

Primary reference: https://eips.ethereum.org/EIPS/eip-2771 . ERC specification text is CC0; no upstream implementation or reference code copied. Repository license remains unselected. No personal discovery or sole-human-authorship claim. Actual dated results are in [validation](../../docs/VALIDATION_20261119.md), separate from hosted CI.

## Explain it yourself

Append the owner address to an arbitrary caller's calldata. Should that authenticate the owner? Then test the same bytes from a trusted forwarder and after revoking forwarder trust.

Why is the corrected guarantee narrower than a complete production implementation?
