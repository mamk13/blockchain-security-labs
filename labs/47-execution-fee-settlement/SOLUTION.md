# Solution and trade-off

Clip priority to cap minus base before settling. In the selected example price12, burn600, priority120, reservation1200 and release480. Admission requires value plus the maximum fee commitment, not a favorable estimate. A failed included execution still incurs its execution fee; modeled value transfer occurs only on success.

Explain it yourself: which state belongs to which phase, which inputs are trusted, and which assertion would fail if you moved the boundary? The smaller model makes the invariant inspectable but excludes production validation listed in the README.
