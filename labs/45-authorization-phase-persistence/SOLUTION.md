# Solution and trade-off

Take the execution checkpoint after processing the ordered authorization list. Invalid tuples are skipped. The last valid update wins, not the last input tuple. Outer and authorization nonces survive execution failure. Clearing delegation is another valid state update. Changing snapshot placement is essential; merely catching the exception still restores the wrong phase.

Explain it yourself: which state belongs to which phase, which inputs are trusted, and which assertion would fail if you moved the boundary? The smaller model makes the invariant inspectable but excludes production validation listed in the README.
