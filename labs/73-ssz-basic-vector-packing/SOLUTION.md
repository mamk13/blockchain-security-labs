# Solution

Pack serialized basic values together first. Chunking and Merkle hashing follow packing; small fixed vectors can have a root equal to the padded serialized bytes. Root shape does not establish a unique type.

Fixed Vector[uint16,N], N from 1 to 64. Little-endian elements are packed before chunking; no list length mix-in. No general SSZ decoder, current-fork claim or client validation.
