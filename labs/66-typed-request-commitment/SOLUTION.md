# Solution — Typed execution-request commitments

Validate the chosen grouping policy, omit groups with no data, SHA256 each retained type-plus-data group, concatenate the 32-byte digests and SHA256 again. Never infer request authorization from the final hash.

Unique ascending type groups, including type-only groups, are a deliberately selected ingress policy. EIP-7685 requires ordering of committed nonempty types; this lab does not claim its extra ingress constraints are a full fork rule. Payload bytes remain opaque; a matching commitment is not semantic validity, authorization, inclusion or processing. No type-specific parser, RLP encoding, consensus client or chain operation.
