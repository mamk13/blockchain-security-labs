# Solution — SSZ list length commitment

Mix the element count into the schema-limited data root. A root commits the value under the chosen schema, not a unique identifier for every possible schema.

Only a selected List[Bytes32,limit], with model limit1–64. The length mix-in is the count of elements, not byte length. Different limits that round to the same padded tree width can have equal roots; this hash is not a universal SSZ type identifier. Other basic types require packing; lists, vectors, bitlists and containers are not interchangeable. No full SSZ library, consensus or incident validation.
