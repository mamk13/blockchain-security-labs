# Token account identity

Accept a debit only from the configured initialized token account, owned by the expected token program, with the expected mint and authority and a present authority signer.

## Run

Pinned runtime: CPython 3.12.14; standard library only.

```sh
python3 -m unittest -v test_model
```

Run inside this lab directory. Negative controls demonstrate deliberately wrong behavior; accepted transitions and rejection integrity are checked independently.

## Reference and provenance

https://solana.com/docs/tokens/basics/create-token-account and https://solana.com/docs/tokens/basics/transfer-tokens ; Solana Foundation documentation, conceptual references.

Original synthetic educational model and tests prepared with AI assistance November 26, 2026. No upstream code copied; no human-only authorship, incident discovery or exploit reconstruction claimed. Repository license remains unselected. Source licenses do not relicense this collection.

## Limitations

Addresses and decoded account fields are trusted fixtures. No actual serialization, discriminator, PDA derivation, signature, Token-2022 extensions, multisig, delegates, CPI, rent, decimal or runtime validation. The policy deliberately permits only the configured direct authority; it is not a complete token processor.

[Exercise](EXERCISE.md) · [Solution](SOLUTION.md) · [Dated validation](../../docs/VALIDATION_20261126.md)
