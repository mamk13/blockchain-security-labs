# Solution — Beacon-root timestamp identity

Store timestamp and root together at the same modulo index; only return a root if the exact query timestamp equals its stored tag. The negative control confuses a location with identity.

Trusted nonzero timestamp/root update fixtures; the system-write API is not externally reachable in this model. Reads use exact 32-byte uint256 input. Size 8191 is the specification default; small sizes accelerate collision tests. Genesis, EVM caller dispatch, gas, reorgs, SSZ proofs and consensus validation are excluded. The value is a parent beacon block root indexed by execution timestamp, not a state root or proof of finality.
