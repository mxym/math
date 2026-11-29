# Two-layer rigidity for large-alphabet non-overlapping codes

For all sufficiently large lengths n and all alphabet sizes q ≥ C₀n for a single absolute constant C₀, the exact optimum is the larger of two explicitly prescribed candidates: the floor-rounded one-block code, and the ceiling-rounded code with an optimally chosen second-layer split. Every maximizing partition, after reversal if needed, has no left layer above level 2. The second choice is a one-dimensional strictly concave integer maximum, evaluated by a short recurrence and binary search.

This is a structural result throughout a range extending far below the quadratic eventual Blackburn cutoff. It does not specify the onset, the best C₀, or the behavior at smaller ratios. The argument keeps the integer rounding: a continuous transfer exposes the high-layer penalty, a rounded comparison makes the total high-layer mass microscopic, and a strict signed derivative then forces its exact absence.

- [Proof and formula](PROOF.md)
- [Pinned prior work](UPSTREAM.md)
- [Finite exact checks](RESULTS.txt)

Run both included Python 3 checkers without the -O flag.
