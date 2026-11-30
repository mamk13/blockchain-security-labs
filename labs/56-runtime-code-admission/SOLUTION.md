# Solution: Returned runtime-code admission

Initcode and returned runtime have different gates. The selected legacy prefix policy checks the first byte, not every occurrence. Make all admission checks before publishing; actual constructor execution and transaction rollback still require a runtime test harness.

Runtime: CPython3.12.14, standard library only. Synthetic local educational model; no RPC, wallet or financial transaction. No complete EVM, production patch or incident replay.

Limitations: Explicit legacy EIP170/EIP3541 policy, not EOF validation or a claim about every current fork/chain. Deposit gas is a selected200-per-byte subtotal, not total deployment cost. Registry models artifact publication only, not balances/nonces/constructor storage/receipt status or an actual client journal. Existence check is local registry policy, not EIP684.
