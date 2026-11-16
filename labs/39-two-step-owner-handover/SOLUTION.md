# Solution — Two-step owner handover

Keep current authority while the handover is pending. Only the currently pending candidate may finalize. Clear pending on acceptance, and allow owner cancellation through None. Replacing a nominee invalidates the prior nomination. This proves control of the nominated fixture identity, not that the address is intended or secure.

Not an Ownable2Step implementation: None is a cancellation marker, not an Ethereum caller/address. Authentication, private keys, events, multisigs, delays, chain reorganization and inherited renounceOwnership behavior are excluded. There is no renounce method. The referenced OpenZeppelin release permits zero-address cancellation and includes inherited functionality; do not infer its entire API from this model. No external calls or concurrency.
