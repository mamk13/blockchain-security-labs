# Solution and trade-off

Cap the valid transaction counter by floor(gross/5). Subtract only the applied amount from gross. Unused pre-execution budget and post-execution refund are separate quantities. Preserve limit=charged+released_units. The execution affordability helper ignores refund_counter; settlement does not replenish execution gas.

Trusted aggregate gross-gas and nonnegative transaction counter fixtures. No generation/journaling of refunds, failed-call or transaction processing, calldata floor, fee price, payer balance or monetary refund is implemented. Released units are arithmetic, not an actual transfer. Do not feed a negative frame-local delta directly into this transaction interface.
