# Bitcoin CompactSize bounds

## Reproduce

Pinned CI CPython 3.12.14; actual local runtime is recorded in dated validation. Standard library only.

```sh
cd labs/76-bitcoin-compactsize
python3 -m unittest -v test_model
```

## Invariant and limitations

Selected uint64 CompactSize, not Bitcoin Core VARINT, not transaction validation. Prefix parsing rejects nonminimal widths; a caller-selected allocation cap is separate from representability. No Bitcoin node or C++ execution.

Read [exercise](EXERCISE.md) and [separate solution](SOLUTION.md). The deliberately weakened local guard is a negative control, not an upstream vulnerability claim. No network, RPC, wallets, financial transactions or exploit reproduction.

## Attribution

Primary source inspected December 17, 2026: https://github.com/bitcoin/bitcoin/blob/v28.0/src/serialize.h

Bitcoin Core contributors, MIT. Python implementation is an independent educational derivation, not copied C++ code. Original AI-assisted synthetic educational implementation and tests. No upstream implementation copied; no sole-human authorship, personal discovery or deployed patch claimed. Referenced licenses do not choose a license for this repository; its license remains unselected.
