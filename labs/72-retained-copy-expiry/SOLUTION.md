# Solution — Retained copy expiry

Propagate the original deadline, deny reads at expiry, and track each known outstanding removal. Logical denial does not prove physical deletion; receipts cover only named copies.

Trusted monotonic nonnegative clock, preapproved expiry policy, complete known copy inventory and truthful deletion acknowledgments are assumptions. No actual file, backup, secure erasure, legal-retention recommendation, storage-provider acknowledgment or physical deletion occurs. Unknown copies and legal holds are outside the model. A clone is not a newly authorized retention period. This is a separate defensive exercise prompted by retention lessons, not Stacked incident code.
