# Solution and trade-off

Compute a signed delta from original/current/new before committing anything. Recreating a cleared originally nonzero slot cancels the earlier clear credit. Restoring the original adds the selected reset difference. Check stipend and selected cost before mutating current, refund or spent. The exhaustive three-value, four-write oracle checks net cost against a direct final transition plus warm read costs for extra writes.

One prewarmed slot only; no cold surcharge, bytecode, nested-frame journaling, static mode, transaction settlement or fork detection. Constructor fields are trusted typed fixture state. Signed frame deltas are not automatically valid transaction-wide refund counters. Selected constants are READ100/SET20000/RESET2900/CLEAR4800. No claim that these rules apply to every current chain.
