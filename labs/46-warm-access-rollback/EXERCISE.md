# Diagnose before editing

A caller accesses child, child reads slot0 and touches inside, then reverts. Which of child, inside and (child,0) remains warm? Now wrap the whole sequence in a reverting parent.

Run the negative control, then remove its unsafe assumption. Add a new counterexample and explain what your test cannot establish. Do not delete the negative-control assertion merely to make the suite pass.
