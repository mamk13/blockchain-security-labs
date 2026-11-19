# Solution

Check the immediate caller's trust before suffix extraction; treat short input as direct calldata. Resolve sender and data together so authorization and argument processing share one context policy.

No forwarder implementation, signature verification, nonce/deadline policy, gas/value semantics, nested delegatecall or multicall. Forwarder trust is an explicit fixture assumption; a trusted malicious forwarder can still impersonate senders.
