# SCALE compact u32 canonicality

## Reproduce

Pinned CI CPython 3.12.14; actual local runtime is recorded in dated validation. Standard library only.

```sh
cd labs/75-scale-compact-u32
python3 -m unittest -v test_model
```

## Invariant and limitations

Selected Compact<u32> only. Prefix decoder returns consumed length; exact decoder additionally rejects trailing data as a local envelope policy. No Rust execution or general SCALE schema parser.

Read [exercise](EXERCISE.md) and [separate solution](SOLUTION.md). The deliberately weakened local guard is a negative control, not an upstream vulnerability claim. No network, RPC, wallets, financial transactions or exploit reproduction.

## Attribution

Primary source inspected December 17, 2026: https://github.com/paritytech/parity-scale-codec/blob/v3.7.5/src/compact.rs

Parity Technologies contributors, Apache-2.0. Python implementation is an independent derivation, not translated upstream source. Original AI-assisted synthetic educational implementation and tests. No upstream implementation copied; no sole-human authorship, personal discovery or deployed patch claimed. Referenced licenses do not choose a license for this repository; its license remains unselected.
