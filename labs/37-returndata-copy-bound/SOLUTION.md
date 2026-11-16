# Solution — Return-data copy bound

The negative control copies first and checks later. The guarded path checks size first, rejects oversize and never silently truncates. Success and failure share the same resource boundary; False remains False. A diagnostic-prefix policy could be designed separately, but it must advertise truncation and must not be treated as a full ABI result.

This models requested Python copy lengths, not actual EVM gas, memory expansion, call overhead, child execution or compiler output. The huge-size fixture is rejected without allocating its claimed contents. A malicious Python fixture is outside the model. Real assembly must also select a bounded CALL output area before any later RETURNDATACOPY; a Solidity bytes allocation followed by a size check can already be too late. No generic proxy behavior or safe universal cap is claimed.
