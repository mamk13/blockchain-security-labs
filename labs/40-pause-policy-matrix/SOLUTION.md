# Solution — Pause policy matrix

Use an explicit operation-by-state matrix. Both funding entrypoints guard before mutation; batch input validates completely before posting. Withdrawal reduces the caller claim and reserve together, so no other claimant is debited. Guardian cannot resume. BlanketPause is a negative control only relative to this chosen fixed-claim exit policy, not a universal vulnerability.

Policy model only. Funding amount is a trusted matching receipt fixture; no tokens, callbacks, accounting disputes, price risk, losses, external effects, signature authentication or EVM rollback. Paid records an internal modeled payout, not a transfer. Permitting exits is justified only for the fully backed fixed claims assumed here; real incidents may require withdrawals to stop. No general emergency-response recommendation or OpenZeppelin implementation claim.
