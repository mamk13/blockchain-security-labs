# SSZ basic vector packing

## Reproduce

Pinned CI CPython 3.12.14; actual local runtime is recorded in dated validation. Standard library only.

```sh
cd labs/73-ssz-basic-vector-packing
python3 -m unittest -v test_model
```

## Invariant and limitations

Fixed Vector[uint16,N], N from 1 to 64. Little-endian elements are packed before chunking; no list length mix-in. No general SSZ decoder, current-fork claim or client validation.

Read [exercise](EXERCISE.md) and [separate solution](SOLUTION.md). The deliberately weakened local guard is a negative control, not an upstream vulnerability claim. No network, RPC, wallets, financial transactions or exploit reproduction.

## Attribution

Primary source inspected December 17, 2026: https://github.com/ethereum/consensus-specs/blob/v1.4.0/ssz/simple-serialize.md

Ethereum consensus-specs contributors, CC0. Selected historical v1.4.0 snapshot. Original AI-assisted synthetic educational implementation and tests. No upstream implementation copied; no sole-human authorship, personal discovery or deployed patch claimed. Referenced licenses do not choose a license for this repository; its license remains unselected.
