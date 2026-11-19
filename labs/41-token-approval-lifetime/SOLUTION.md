# Solution

Clear token-specific approval on every successful transfer; look up operator authorization using the current owner. An operator entry for Alice remains relevant to Alice's other tokens, not to Bob's newly received token.

No ERC-721 receiver hooks, burns, mints, events, signatures or production address validation. Authenticated string identities are fixtures. Transfer model only; not a complete ERC-721 implementation.
