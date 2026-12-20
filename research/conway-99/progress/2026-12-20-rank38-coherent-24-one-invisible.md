# A forced unique invisible direction in two rank-31 triangle charts

Zhang, Yongxian · 2026-12-20

Consider the two ordered-root coherent-shadow representatives numbered 1 (zero based) for cycle partitions (4,2) and (2,2,2) in the [companion intrinsic atlas](2026-12-20-rank38-coherent-shadow-atlas.md). This is a conditional statement about those explicit charts, not a covering assumption on all triangles or all prism-free graphs. In each case the 36 near vertices induce a cubic graph consisting of a 24-component and a 12-component; the 39 old vertices have modular Gram rank 31.

Let W be the adjacency matrix of the 24-component, C its 24-by-60 incidence to the far vertices, and let H be the centered kernel of 3I−W over F7. Then dim H = 4 and, in any rank-38 completion, dim ker(Cᵀ|H) = 1. The computations described here do not assert that any completion exists.

## Necessity

The component has eight vertices in each of the three wings. Write Q = CCᵀ. The diagonal is 10; off diagonal Q_ij = 2 − W_ij − (W²)_ij − [color i = color j] by the graph's common-neighbor rules. Row sums are 40. Each far point has two neighbors per wing. Moreover it meets this component exactly four times: the 60 component-incidence column sums t satisfy Σt=240 and Σt²=24·40=960, so Σ(t−4)²=0. No two far points have the identical local four-contact subset, since they would already share four neighbors. Testing the SRG upper bounds and per-wing capacity gives the finite catalogue in the script. For a putative invisible h each counted local 4-contact has residue sum zero modulo 7.

Extend the elements of H by zeros to the 39 old sites. Exact elimination verifies that each has sum zero separately on each wing, so the old modular Gram matrix M = 3I−A+J/9 annihilates it, and its full product into the far coordinates is −Cᵀh. A nonsingular principal 31-block splits off; pick independent resulting functionals on the far coordinates. The remaining Gram has rank at least twice the number of independent functionals (on the near harmonic vectors and dual far coordinates it has a block of the form [0,I;I,*]). Thus at rank 38 there are at most three nonzero independent currents and at least one invisible harmonic direction.

## Exact integer residue profiles rule out a second direction

There are 400 projective rays in H. For a fixed representative h, color each local site by its residue h_i. Index F by the 28 unordered pairs of residues (with repetition) and the 30 zero-sum unordered multisets of four residues. Its entry counts how often the corresponding pair occurs in a 4-multiset. The nonnegative integer unknown p counts occurrences of these types among the 60 actual far points. Hence Fp = a, with a the exact residue-pair totals from the entries of Q off the diagonal. Each p_j is bounded above both by the number of distinct individual candidate 4-subsets of that type and by the individual pair budgets. F has rational rank 25. The program enumerates the five free entries exhaustively within those bounds using exact inverse numerators, checks integrality, all 28 equations, and every cap. It generates actual color-permuting automorphisms of the component to avoid repeating calculations; no automorphism of the completed graph is assumed. Orbit representatives and counts remain printed.

For the (4,2) chart 150 of 400 rays pass, in 15 orbits. For (2,2,2), 132 pass, in 8 orbits. No F7-projective line has all eight rays among either surviving set: for each two distinct surviving rays a,b, test the rays a and ja+b for j=0,…,6. This independently proves the asserted equality, not merely an expected dimension. In particular a future full extension test has only three independent hyperbolic pairs plus one anisotropic one-dimensional remainder after the old 31-space. It still needs actual far neighborhoods; these local profiles are not 99-point graphs.

Reproduction: Python 3 with NumPy and SymPy; no graph files, optimiser, or externally supplied group table. Run `python3 2026-12-20-rank38-coherent-24-one-invisible.py`. Expected stdout follows.

```text
PROFPLANES (4, 2) 0 []
PROFILE (4, 2) open lines 150 total400 openorbits 15 max profile count 8 [(4, 1, 12), (16, 1, 12), (17, 1, 12), (22, 1, 12), (24, 1, 12), (32, 1, 12), (33, 1, 12), (34, 7, 12), (46, 8, 12), (48, 1, 12), (49, 3, 4), (53, 1, 12), (137, 1, 6), (189, 1, 4), (223, 1, 4)]
PROFPLANES (2, 2, 2) 0 []
PROFILE (2, 2, 2) open lines 132 total400 openorbits 8 max profile count 4 [(9, 1, 24), (16, 2, 24), (17, 4, 24), (19, 1, 24), (20, 2, 12), (45, 1, 12), (47, 3, 8), (181, 1, 4)]
```