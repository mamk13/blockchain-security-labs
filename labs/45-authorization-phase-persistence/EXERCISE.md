# Diagnose before editing

Why does a self-sponsored authorization use the nonce after the outer transaction increment? Predict the result of valid nonce0 targetA, valid nonce1 targetB, stale nonce1 targetC. Then make execution fail.

Run the negative control, then remove its unsafe assumption. Add a new counterexample and explain what your test cannot establish. Do not delete the negative-control assertion merely to make the suite pass.
