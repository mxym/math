# At least 392 positive-charge 121s and 23,917 positive-charge 230s on the three-missing first-entrance face

Zhang, Yongxian

On the rank-38 first entrance assume genuine 020,024,226 are all absent. Then, with D the **unoriented** ordinary 016 count, g the true positive-charge 121 count, and G230 the positive-charge 230 count (all are unit),
~~~
22 ≤ D ≤ 90,    g ≥ 392,    G230 ≥ 23,917.
~~~
These are three separate necessary inequalities. No absence of positive-charge 121, genuine 228 or raw neutral 026 is assumed. This is not closure of the face.

Use the [preceding local inventory and chart definitions](../2026-12-31-ordinary-eight-prices/README.md) with its rank-38 total of at most eight splittings per ordinary root. Strengthen its local real orthogonality limit from five to four using the [rank-free physical K5 exclusion](../2026-12-31-ordinary-orthogonal-four/README.md). In the nonzero projective class graph, every edgeless collection together with all zero and isolated-class midpoints thus has size at most four, so a pair of classes with o+l_i+l_j≥5 must be an edge. The total number Z of real zero pairs satisfies the four-partite Turán bound. Subtract one when at least three balanced parts have size ≥2: equality forces the complete balanced four-partite graph and has three disjoint pairs within parts giving three nonsingular 2×2 modular Gram blocks, impossible in the five-dimensional mod-seven perpendicular. This step uses rank 38, although the independent geometric bound of four does not.

`ord.py` enumerates the complete local outer hull under those requirements. A nonisolated class is incident to an edge; its members are equal up to sign modulo seven. Isolated classes are relaxed between the balanced three-value lower number of equal pairs and the all-equal upper. For ≥7 nonisolated classes we relax the number of nonzero pairs to the range from the largest of the compulsory crossing weights, half the total nonisolated weight rounded up, and binom(n,2)−Zmax, through all interclass crossing weights. Both endpoints are used; a linear functional cannot be missed by omitting intermediate integers. The original global coordinates and physical 236/339/137 star prices are unchanged. In particular raw026≤8g is kept.

`python3 -IB verify.py` uses the same six original221 inputs as the preceding price. It checks all 221 coefficients of each identity and uses 126/124/127 exact multipliers. The verified ceilings are g≥392, **oriented** G016≥43 hence D≥22, and G230≥23917. No optimizer or floating-point code is needed for replay.
