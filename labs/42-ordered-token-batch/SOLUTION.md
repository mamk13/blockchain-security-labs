# Solution

Use a private working ledger and read each debit from the previous step's state. Commit only after every step succeeds. Repeated IDs are not independent balances; self-transfer debits and credits the same key in each step.

No receiver callbacks, event emission, operator authorization, mint/burn, reentrancy, EVM execution or complete ERC-1155 implementation. Ledger inputs are trusted valid uint256 fixture balances.
