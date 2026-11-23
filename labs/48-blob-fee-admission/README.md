# Blob fee admission

Original AI-assisted educational model prepared November23,2026. No incident replay, deployed patch or production validation.

## Invariant and threat model

Admission checks both independent price caps and combined maximum commitments; actual blob charge is unchanged by execution success or failure.

The deliberately vulnerable path (`vulnerable=True`) is a negative control showing an incorrect simulator/accounting decision. The default path is the corrected educational model; this does not label the protocol itself vulnerable. Callers control synthetic requests; trusted inputs and exclusions appear below.

## Run exactly

Pinned runtime CPython3.12.14; standard library only, no third-party dependencies or compiler.

```sh
cd labs/48-blob-fee-admission
python3 -m unittest -v test_model
```

Actual local result November23,2026: 11 tests in 0.002s, exit0. Hosted CI is recorded separately; a local pass does not establish hosted success.

Read [exercise](EXERCISE.md), predict the outcome and compare [solution](SOLUTION.md). `model.py` exposes the vulnerable switch and corrected default; `test_model.py` checks both, including boundary/sequence cases.

## Assumptions and limits

No blobs, KZG, hashes, sidecars, consensus availability, header fee evolution, network limits, intrinsic gas or EVM execution are validated. count limit6 is an explicit configurable historical-style fixture, not a claim about current network capacity. Actual base fees and used execution gas are trusted inputs.

Python integers are unbounded. This is a selected state-transition/arithmetic model, not a full standards implementation or client compatibility test. No wallet, RPC, network attack or financial transaction runs.

## Sources and provenance

Primary reference: [EIP-4844](https://eips.ethereum.org/EIPS/eip-4844), inspected November23,2026. The EIP text carries a CC0 copyright notice. No upstream implementation copied. Repository license remains unselected; these references do not license the collection. Maintained by Mohammad Khezer with AI assistance; no sole-human-authorship or incident-discovery claim. Article source is delivered separately to the authorized Medium publisher; actual public URL remains unverified.
