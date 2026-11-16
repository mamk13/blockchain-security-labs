# Solution — Canonical dynamic ABI policy

Python slices tolerate missing bytes. Check the complete header, exact schema-specific offset, bounded declared length, padded total size and padding before slicing. The gap fixture is decodable by the permissive example but rejected deliberately. This is stricter than a generic Solidity ABI decoder; strict mode and bounds safety are different properties.

Not a general ABI library or emulation of abi.decode. Nested tuples, arrays, strings, selectors, signed words, cryptography, compiler behavior and calldata gas are excluded. Solidity 0.8.30 documentation explicitly says its decoder does not enforce strict encoding mode. Rejection of all gaps/trailing data here is chosen application policy, not a claim that every such byte sequence is unsafe under every ABI consumer. Input is already allocated, so this cannot replace Lab 37.
