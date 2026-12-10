# Solution — Execution-history admission window

Write parent hash at(number-1)%window before transactions, restrict query to current-window through current-1, and retain zero for untouched in-window storage. The window advances by block number; it does not certify finality.

Trusted sequential post-activation block fixtures with activation>=1. No genesis system call, reorg handling, RPC, EVM gas/warming or root validation. Current height is local trusted state, not caller-selected get input. Untouched in-window activation slots return zero, as modeled storage does; range admission is not proof of populated historical data. EIP-2935 does not extend the BLOCKHASH opcode window.
