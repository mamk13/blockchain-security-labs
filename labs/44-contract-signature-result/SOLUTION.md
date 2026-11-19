# Solution

Inspect transport status and the decoded result independently. This model selects a strict first-word ABI policy, tolerates trailing words and fails closed on a wallet exception. It passes the exact digest/signature to the fixture each time.

No cryptography, EOA fallback, STATICCALL enforcement, gas/return-data resource limits, ERC-6492 deployment, on-chain execution or production wallet integration. A hostile fixture can lie; the trusted signer contract is an assumption. Strict padding is a chosen consumer policy, not a universal interoperability claim.
