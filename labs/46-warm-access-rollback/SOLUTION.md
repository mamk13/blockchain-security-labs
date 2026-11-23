# Solution and trade-off

Checkpoint both access sets on frame entry. Warm the CALL target before child entry. Restore the sets on child rejection without subtracting charges already incurred. Successful grandchildren still roll back when their ancestor rejects. Transaction-wide visibility does not mean immunity to frame rollback.

Explain it yourself: which state belongs to which phase, which inputs are trusted, and which assertion would fail if you moved the boundary? The smaller model makes the invariant inspectable but excludes production validation listed in the README.
