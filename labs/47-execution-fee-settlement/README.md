# Execution fee settlement

Original AI-assisted educational model prepared November23,2026. No incident replay, deployed patch or production validation.

## Invariant and threat model

For admitted fixtures, effective price never exceeds the cap; burned base plus producer priority equals the charged execution fee; maximum-reservation release is nonnegative.

The deliberately vulnerable path (`vulnerable=True`) is a negative control showing an incorrect simulator/accounting decision. The default path is the corrected educational model; this does not label the protocol itself vulnerable. Callers control synthetic requests; trusted inputs and exclusions appear below.

## Run exactly

Pinned runtime CPython3.12.14; standard library only, no third-party dependencies or compiler.

```sh
cd labs/47-execution-fee-settlement
python3 -m unittest -v test_model
```

Actual local result November23,2026: 10 tests in 0.003s, exit0. Hosted CI is recorded separately; a local pass does not establish hosted success.

Read [exercise](EXERCISE.md), predict the outcome and compare [solution](SOLUTION.md). `model.py` exposes the vulnerable switch and corrected default; `test_model.py` checks both, including boundary/sequence cases.

## Assumptions and limits

Reservation is an application-ledger abstraction, not a claim about exact client debit order. used is a trusted already-accounted execution gas fixture; intrinsic gas, refund caps, calldata floors, access-list costs, block validity, RPC, signing and inclusion are excluded. Integer wei per gas, never floating point.

Python integers are unbounded. This is a selected state-transition/arithmetic model, not a full standards implementation or client compatibility test. No wallet, RPC, network attack or financial transaction runs.

## Sources and provenance

Primary reference: [EIP-1559](https://eips.ethereum.org/EIPS/eip-1559), inspected November23,2026. The EIP text carries a CC0 copyright notice. No upstream implementation copied. Repository license remains unselected; these references do not license the collection. Maintained by Mohammad Khezer with AI assistance; no sole-human-authorship or incident-discovery claim. Article source is delivered separately to the authorized Medium publisher; actual public URL remains unverified.
