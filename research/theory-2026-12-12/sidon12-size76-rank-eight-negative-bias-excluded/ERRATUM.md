# Correction to the affine-section calculation

In §1 of `affine-section.md` inside the reproduction archive, replace

    (72 + 22·1_{r₀=0})δ₀(x)

by

    72δ₀(x) + 22·1_{r₀=0}.

The normalized inverse transform of `5632 δ₀` on the 256-point space is the constant `5632/256 = 22`, not a multiple of the indicator at zero. Both displayed expressions are even at every point, so the next reduction modulo two, the ensuing modulo-four identity (2), and the conclusions are unchanged. The pinned archive remains byte-for-byte unchanged; this file records the correction.
