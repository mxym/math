# The orthogonal 018 splits at a rank-38 norm-28 axis: six native, three nonnative

Zhang, Yongxian

Fix either orientation of a neutral integral field h of squared norm 28, **whether or not h is unit**. Write an actual unordered splitting into genuine 018s as h/2 ± w. Thus w²=11, w·h=0, with w defined up to sign. At rank 38 a family of such splittings with pairwise *real* orthogonal w has size at most **six if h is native**, **three if h is nonnative**. There is no palette assumption on this assertion.

Use the six-dimensional nondegenerate residual quadratic space over F7 in the [physical box atlas](../2026-12-24-rank38-thirteen-physical-boxes/README.md); it has square Gram determinant, in the original scalar-product normalization, as in the [020 odd anchor](../2026-12-28-odd-020-anchor/README.md). The bar of the half-vector is defined by dividing by 2 in F7. Native is precisely zero residue. The w have finite norm 11 = 4 mod 7; mutually orthogonal w descend to an orthogonal family of nonisotropic vectors and hence are independent. This gives six in the native case.

For nonzero isotropic u=bar(h), choose v with u·v=1 and replace v by v−(v²/2)u. Their plane now has determinant −1, nonsquare in F7. Its orthogonal complement realizes the nondegenerate quotient u-perp / <u>, of dimension four and nonsquare determinant. The midpoint images therein still have norm four and are mutually orthogonal. Four such images would be a basis of square determinant 4⁴, a contradiction: changing basis multiplies a Gram determinant by a nonzero square. In particular we do not count points or isotropic *classes* as actual splittings.

The atlas gives |w·w'|=0,1,3. The other axes w±w' have squared norms 22 and 22, 20 and 24, or 16 and 28, respectively. The fields of norms 16,20,24 so obtained must be unit: a coordinate of absolute value at least two would give, after a single station correction, a charge-one field of norm at most 24+23−28=19, below its minimum 21. Thus **without an ordinary 016 and without at least one of genuine 020 and 024**, *all* splittings at h are orthogonal. This applies to **both** surviving five-marker cases of the [first-entry census](../2026-12-29-no026-marker-support/README.md).

Let H=C028/2 be the native shelf including nonunit fields, c4 the marked same-projective-residue angle-four 018 pairs, a4 all angle-four pairs, and U0,U1 the actual (22,22,28) boxes sorted by the native/nonnative 028. From the [matched 028 banks](../2026-12-29-no026-ordinary-matched-split-banks/README.md), the tuples (number of axes, number of unordered splittings, number of pairs of distinct splittings) are (H,c4,U0) and (L28−H,a4−c4,U1). No factors of two: each physical box here has one 028 direction. All three columns with zero, one, or two 028 in the general census have been checked by this restriction: (16,28,28) and (20,24,28) give no contribution here. The verifier tests each signed inequality on (1,j,binom(j,2)) for **every** integer 0≤j≤6 or 0≤j≤3, then lifts to the full original 221-coordinate identity.

## Exact consequences

For the five-marker support **W** (230 present, 020 absent) we obtain
```
2024 ≤ N018 ≤ 2459,   a7 ≥ 63312,   a7−6L22 ≥ 4920,   a4−c4 ≥ 128873.
```
For the five-marker support **L** (020 present, 230 absent) we obtain
```
2369 ≤ N018 ≤ 3010,   a7 ≥ 10739,   c4 ≥ 829,   a4−c4 ≥ 154140,   U0 ≥ 307.
```
The lower N bounds are from the [previous demand package](../2026-12-29-five-marker-022-split-demand/README.md). W also retains its previously established [sixteen-split ledger](../2026-12-29-022-sixteen-split-cap/README.md); it is not used for L. Thus the layer 2460–2483 of the previous W window is now excluded, but neither support is eliminated. U0≥307 counts boxes, not 307 different native axes.

Run `python3 -IB verify.py` in a checkout; the original atlas, base, stock, station and flag file paths may alternatively be passed as in the previous package. The verifier recomputes all exact multipliers over the 221-coordinate rows from the source atlas and also rebuilds the prior 022 finite ledger. No optimizer or nonstandard software is needed.
