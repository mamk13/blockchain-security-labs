# Warm access rollback

Original AI-assisted educational model prepared November23,2026. No incident replay, deployed patch or production validation.

## Invariant and threat model

A reverted child loses access-set additions made inside that child; the CALL target warmed in its caller remains warm unless that caller later reverts.

The deliberately vulnerable path (`vulnerable=True`) is a negative control showing an incorrect simulator/accounting decision. The default path is the corrected educational model; this does not label the protocol itself vulnerable. Callers control synthetic requests; trusted inputs and exclusions appear below.

## Run exactly

Pinned runtime CPython3.12.14; standard library only, no third-party dependencies or compiler.

```sh
cd labs/46-warm-access-rollback
python3 -m unittest -v test_model
```

Actual local result November23,2026: 10 tests in 0.001s, exit0. Hosted CI is recorded separately; a local pass does not establish hosted success.

Read [exercise](EXERCISE.md), predict the outcome and compare [solution](SOLUTION.md). `model.py` exposes the vulnerable switch and corrected default; `test_model.py` checks both, including boundary/sequence cases.

## Assumptions and limits

Only selected account-access and SLOAD access costs are modeled. No full gas meter, balances, storage writes, precompile initialization, access-list transaction, creation, SSTORE refund or EVM execution. Slot reads take an explicit execution owner fixture.

Python integers are unbounded. This is a selected state-transition/arithmetic model, not a full standards implementation or client compatibility test. No wallet, RPC, network attack or financial transaction runs.

## Sources and provenance

Primary reference: [EIP-2929](https://eips.ethereum.org/EIPS/eip-2929), inspected November23,2026. The EIP text carries a CC0 copyright notice. No upstream implementation copied. Repository license remains unselected; these references do not license the collection. Maintained by Mohammad Khezer with AI assistance; no sole-human-authorship or incident-discovery claim. Article source is delivered separately to the authorized Medium publisher; actual public URL remains unverified.
