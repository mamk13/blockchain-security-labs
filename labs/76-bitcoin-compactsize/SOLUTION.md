# Solution

CompactSize uses threshold tags rather than SCALE low mode bits. Canonicality rejects wider representations of smaller numbers. Admission limits resource use after parsing; a successful count parse does not validate any payload.

Selected uint64 CompactSize, not Bitcoin Core VARINT, not transaction validation. Prefix parsing rejects nonminimal widths; a caller-selected allocation cap is separate from representability. No Bitcoin node or C++ execution.
