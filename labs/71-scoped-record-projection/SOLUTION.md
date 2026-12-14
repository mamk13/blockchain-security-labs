# Solution — Scoped record projection

Apply row scope first, then compute the permitted count and projection/page. Authentication context is assumed trusted; field minimization cannot replace object authorization.

Trusted subject context and immutable field policy fixtures, not a login/session system. Every Row is well-formed trusted input. No SQL, database, network, identifiers from real customers, cryptography, encryption, key management or side-channel protection. Scope-before-projection is an original defensive exercise, not a claimed Stacked implementation defect or reconstruction. Masking fields does not anonymize relationships.
