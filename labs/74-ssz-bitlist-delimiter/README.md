# SSZ bitlist delimiter

## Reproduce

Pinned CI CPython 3.12.14; actual local runtime is recorded in dated validation. Standard library only.

```sh
cd labs/74-ssz-bitlist-delimiter
python3 -m unittest -v test_model
```

## Invariant and limitations

Bitlist limit chosen from 1 to 64 bits, so one padded data chunk suffices. Serialization has a delimiter; hash-tree input excludes it and mixes bit count. No multiproof, vector decoder or full SSZ conformance.

Read [exercise](EXERCISE.md) and [separate solution](SOLUTION.md). The deliberately weakened local guard is a negative control, not an upstream vulnerability claim. No network, RPC, wallets, financial transactions or exploit reproduction.

## Attribution

Primary source inspected December 17, 2026: https://github.com/ethereum/consensus-specs/blob/v1.4.0/ssz/simple-serialize.md

Ethereum consensus-specs contributors, CC0. Selected historical v1.4.0 snapshot. Original AI-assisted synthetic educational implementation and tests. No upstream implementation copied; no sole-human authorship, personal discovery or deployed patch claimed. Referenced licenses do not choose a license for this repository; its license remains unselected.
