# Solution: MCOPY overlap and expansion

Overlapping writes must not feed later reads from the same move. Source and destination both contribute to positive-length expansion; zero-length ignores their endpoints. Gas is checked before allocating. A bounded temporary copy is intentionally used here, not prescribed for client implementations.

Runtime: CPython3.12.14, standard library only. Synthetic local educational model; no RPC, wallet or financial transaction. No complete EVM, production patch or incident replay.

Limitations: 4096-byte allocation cap is teaching policy, not an EVM limit. Selected MCOPY/memory gas only; no stack, bytecode, frame failure or fork activation. Valid input memory is word-aligned. Python allocation behavior is not a client-performance recommendation.
