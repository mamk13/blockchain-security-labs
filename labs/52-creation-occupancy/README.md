# Creation occupancy and prefunding

Admit selected creation when destination nonce is zero and code empty, independently of prefunded balance; establish nonzero nonce before constructor recursion.

## Run

Pinned runtime: CPython 3.12.14; standard library only.

```sh
python3 -m unittest -v test_model
```

Run inside this lab directory. Negative controls demonstrate deliberately wrong behavior; accepted transitions and rejection integrity are checked independently.

## Reference and provenance

https://eips.ethereum.org/EIPS/eip-1014 (Buterin), collision clarification referring to EIP-684 and EIP-161; conceptual references.

Original synthetic educational model and tests prepared with AI assistance November 26, 2026. No upstream code copied; no human-only authorship, incident discovery or exploit reconstruction claimed. Repository license remains unselected. Source licenses do not relicense this collection.

## Limitations

Fixed destination identifiers replace actual CREATE/CREATE2 address derivation. Constructor result and nested rejection are fixtures. No hashing, gas, init-code execution, opcode semantics, EIP-161 empty-account cleanup, account proofs or complete client behavior. Failed creation rollback is modeled for the selected destination ledger only; transaction fees are excluded.

[Exercise](EXERCISE.md) · [Solution](SOLUTION.md) · [Dated validation](../../docs/VALIDATION_20261126.md)
