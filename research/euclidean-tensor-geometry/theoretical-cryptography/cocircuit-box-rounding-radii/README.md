# Exact box-rounding radii

Given a rational subspace K, how far must a coordinate box around every real point of K grow before it contains an integer point of K? First round the endpoints and allow a real solution: the exact radius is the larger of a one-coordinate obstruction and a finite list of sharp elementary dual obstructions.

For totally unimodular kernels the relaxed and integer radii coincide. In a circulation lattice with equal widths, the exact radius is one minus the reciprocal of the largest bond size, so the worst radius is NP-hard to compute even though each given rational target can be rounded optimally in polynomial time. Low row-mass real-spanning integer frames are a different requirement: the logarithmic worst-case size of their mass is compatible with a radius below one.

See PROOF.md for the formula with asymmetric coordinate widths, UPSTREAM.md for the classical box and matroid ingredients, and RESULTS.md for the independent exact checks.
