# A Fano packing bound excludes the 39-field candidate without 121

Zhang, Yongxian

At rank 38 the exactly-five support **020/024/127/226/337** under global absence of 018 and 026 is impossible. The graph-wide number of oriented Fano 014 fields is at least 126 on this face by an exact station-chart dual, but the same hypotheses allow at most 80. This removes one of the nine supports left by the [61/70 sweep without 121](../2026-12-21-rank38-five-support-no121/README.md). The earlier 39-field concentration bound is not needed for this contradiction. In combination with the [55/56 with-121 result](../2026-12-21-rank38-five-support-55.md), **117/126** exactly-five supports have been excluded in the stated branch. This does not exclude all of rank 38.

## Physical-to-modular packing

Choose one representative of each unoriented genuine Fano line. The [original-site angle transfers](../../unpublished-neighbor-sieve/shared-norm-18/original-site-fano-four.md) say that the only nonzero absolute products are 1, 2, and 4. The absences of 121 and 125 forbid 1; absence of 230 forbids 4 (absence of 020 would suffice instead). The [three-orthogonal-Fano obstruction](../../unpublished-neighbor-sieve/README.md#three-orthogonal-fano-configurations-cannot-coexist) makes the graph of physical orthogonality triangle-free.

A neutral Fano is an integral vector in the real −4 eigenspace. Reduce its vector in the six-dimensional nonsingular constituent at 7, using [the rank-38 lattice splitting and discriminant calculation](../2026-12-20-rank38-337-seven-common-pair.md). The reduction preserves the literal scalar product modulo seven; every Fano image is isotropic since its squared norm is 14. Consequently physical orthogonality is precisely modular product zero for distinct lines under these absences. If an image is zero, the remaining lines form a pairwise nonorthogonal family. Repeated nonzero projective images can occur only on orthogonal edges, so they never duplicate vertices in a pairwise nonorthogonal family.

In the six-space, a pairwise nonorthogonal family of such marks has at most eight members. To normalize a pair, orient it to product 2. Its span is a hyperbolic plane, and the space is the direct sum of two hyperbolic planes and an anisotropic two-space with the ordinary dot form. Using Witt extension, pin the pair to the first hyperbolic plane. Orient any other point to have product 2 with the first anchor, so its form is $a f+e+v$ for $a=1$ or $-1$, where the anchors have $f\cdot e=2$ and $v$ lies in the four-dimensional complement. The complete residue enumeration leaves 700 possible relative points. In the exact bitset clique search their adjacency is the condition that the scalar product is $2$ or $-2$. A greedy coloring of the live candidates provides only an upper bound for pruning; the full branch search returns a clique of six additional points and rules out seven, with 384,242 nodes.

If there is no zero image, fix a line $w$. Its orthogonal neighbors project to the four-dimensional quotient $w^\perp/\langle w\rangle$. They are pairwise nonorthogonal by triangle-freeness. The analogous pinning in this quotient leaves sixteen candidates, and at most three can join the pinned two. Thus the orthogonality graph has maximum degree at most five. Brooks's theorem gives colorability with at most five colors: the graph is triangle-free, and an odd cycle needs only three. Each independent set has at most eight lines, giving at most 40 unoriented or 80 oriented Fanos. A zero image instead gives at most nine unoriented lines. No regularity or uniform multiplicity of reductions is assumed.

## Exact lower dual and replay

The chart dual uses the global absences 016, 018, 026, 121, 125, 228 and 230 and expresses the oriented Fano count as a sum of nonnegative chart terms and a positive rational constant, namely

$$\frac{23446425109809438286163334311400}{186122197432334411528276147131}>125.$$

The support assumption would satisfy those absences and nonnegativity constraints. Extract `replay.tar.gz` and run `python3 verify.py && python3 quotient.py && python3 six.py`. The lower certificate checks all 138 coordinates; the residue checks use integer arithmetic. The archive SHA-256 is `dd65a460ce8956db164c9219edc2a596b7aff0be4432853e851f24d25a724a45`. The 110 selected original chart forms were independently matched against the [station atlas](../2026-12-21-rank38-five-support-54/README.md#rebuilding-the-station-chart) in its canonical basis.
