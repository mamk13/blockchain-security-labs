# Solution: Initcode size and pre-execution metering

Apply the size gate and ceil division before permitting execution. The CREATE2 subtotal retains six existing hash gas per word in addition to two initcode gas per word. This is not a full creation gas quote or client debit sequence.

Runtime: CPython3.12.14, standard library only. Synthetic local educational model; no RPC, wallet or financial transaction. No complete EVM, production patch or incident replay.

Limitations: Pinned EIP3860 selected rules, not automatic detection of any chain current fork. Size-only fixtures; no bytecode/hash execution. Gas input is remaining budget for this selected word subtotal only; excludes32000 creation base, calldata intrinsic costs, memory expansion, forwarding and constructor execution. No fee/refund accounting.
