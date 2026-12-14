# Solution — SSZ branch position

Require exact depth and ordered left/right concatenation. Binding an attacker-selected position does not establish that it is the position the application intended.

Single branches of32-byte nodes, maximum depth32 (chosen work bound). Caller identity, trusted root selection and schema-derived generalized index are external obligations. No SSZ parsing, multiproofs, fork selection, finality, chain RPC, signatures or proof of leaf semantics. Different from Lab14 allocation binding.
