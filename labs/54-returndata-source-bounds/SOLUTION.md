# Solution: Return-data source bounds and replacement

Unlike zero-filled uninitialized memory, return data has a finite source interval. Test source validity independently of allocation or copy-volume limits. A later call replaces the buffer, including an empty result. Failure status does not imply empty data.

Runtime: CPython3.12.14, standard library only. Synthetic local educational model; no RPC, wallet or financial transaction. No complete EVM, production patch or incident replay.

Limitations: Source failure is represented as IndexError, not simulated exceptional-halt gas consumption. Trusted call outcomes; no actual CALL/REVERT/CREATE. Selected destination-memory gas, artificial4096-byte cap, no ABI decoding or resource-bomb prevention.
