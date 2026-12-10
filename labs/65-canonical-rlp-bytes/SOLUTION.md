# Solution — Canonical RLP byte strings

Reject redundant single-byte and length forms before accepting payload bytes. Bounds and canonicality are separate checks. Enforce integer rules only when an integer schema actually requires them.

Only one RLP byte string, maximum 4096 payload bytes. Lists and nested structures are rejected, not decoded. Integer minimality is a separate schema rule: a byte string containing a leading zero remains a valid byte string. No transaction/header/signature or client-conformance claim. This is different from Lab 38 dynamic ABI encoding.
