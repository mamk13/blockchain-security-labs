# CPI capability forwarding

Forward only the accounts and signer/writable privileges required by the selected trusted CPI, within the caller ceiling.

## Run

Pinned runtime: CPython 3.12.14; standard library only.

```sh
python3 -m unittest -v test_model
```

Run inside this lab directory. Negative controls demonstrate deliberately wrong behavior; accepted transitions and rejection integrity are checked independently.

## Reference and provenance

https://solana.com/developers/docs/core/cpi ; Solana documentation on arbitrary CPI and forwarded privileges.

Original synthetic educational model and tests prepared with AI assistance November 26, 2026. No upstream code copied; no human-only authorship, incident discovery or exploit reconstruction claimed. Repository license remains unselected. Source licenses do not relicense this collection.

## Limitations

Pure capability-set model, not the Solana runtime. Trusted program identities and caller privilege fixtures are assumed; no PDA seed signing, account serialization, borrow checks, invocation stack, compute units or actual CPI. A compromised allowlisted program can still misuse the capabilities it legitimately receives.

[Exercise](EXERCISE.md) · [Solution](SOLUTION.md) · [Dated validation](../../docs/VALIDATION_20261126.md)
