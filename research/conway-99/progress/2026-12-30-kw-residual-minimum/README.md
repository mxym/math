# A gap in the projection onto the thirty true-018 dimensions

Zhang, Yongxian

On the rank-38 kw support (precisely 018,024,026,230) with exactly seventeen original-native Hoffman 22-cocliques, let W be the real span of the genuine 018s and P its orthogonal projection. If X is any real vector such that its pairings with **all** true 018s are multiples of seven, then
```
                    PX = 0   or   ||PX||² > 7 .
```
The norm here is the ordinary sum of squares on the graph, not the station Gram norm scaled by 9/7. In particular the assertion applies to original-native fields, any signed sum of actual station fields, and sums of those with the named Hoffman fields. This is a necessary condition on all diagrams, not an exclusion of any diagram merely from its number of possible marked rows.

**Input.** By [the packed-span result](https://github.com/mxym/math/commit/7b788b6e85fcbb06ecb9cd7613d2c36dfb659606), W is the 30-dimensional complement of the centered native Hoffman span in the −4 eigenspace; absolute products between distinct 018 axes are at most seven. The number N of unoriented 018 axes is at most 2549. We use exactly the two dimension-29 scalar terms of the [kw 29/J price](https://github.com/mxym/math/commit/e86f1ab2cec85886a16e552206751a061a9ebb75); its other terms remain valid in dimension 30.

**The high set is small.** Suppose 0<||PX||²≤7. Its scalar products with true 018s have absolute value strictly less than 14 by Cauchy, so they are zero or ±7. There must be at least one nonzero product because the true 018s span W. Orient the m high axes to have product +7. Their unit normalizations all have the same height √p along PX, where p=49/(18||PX||²) lies in [7/18,1]. Lows have height zero.

Project off this direction. Distinct highs now have product j/18−p≤0. Their Gram is positive semidefinite and has rank at most 29. On each connected component of the graph of *strictly negative* off-diagonal entries its nullity is at most one: for nontrivial components subtract that Gram block from a sufficiently large scalar matrix and apply simplicity of the largest eigenvalue of an irreducible symmetric nonnegative matrix. Singleton blocks satisfy the same nullity bound. If p>7/18 every off-diagonal is negative, hence m≤30. At p=7/18 representatives from different components have actual product 7. Their finite residue directions in the six-dimensional rank-38 neutral residue space are orthogonal and have norm 18≡4 mod 7, so there are at most six components. Thus m≤35 at this endpoint. Also nonnegativity of the squared norm of the sum of the projected highs gives
```
Σ_{i≠j}(7−fᵢ·fⱼ) ≤ 11m−(18p−7)m² .
```
In particular m≤11/(18p−7) above the endpoint. Each actual off-diagonal product j is at least 18(2p−1) by the residual Cauchy inequality.

**Dimension-price check.** Put d=29, s=1−p. As in the [native-123 projection proof](https://github.com/mxym/math/commit/448987ffe3b984711135a643d056864e6d47fe4e), let a,b be the two strictly positive exact scalar spherical-kernel multipliers, and weight the degree-two highs by u=1−6(d+2)pb/[d(d+1)a] and the degree-four highs by 1. Lows have weight 1 for both. For a cross pair of normalized vectors whose original inner product is x, put
```
K₂(x,v)=(dx²−v)/(d−1),
K₄(x,v)=((d+2)(d+4)x⁴−6(d+2)x²v+3v²)/((d−1)(d+1)),
D=a[K₂(x,1)−uK₂(x,s)]+b[K₄(x,1)−K₄(x,s)] .
```
D is independent of x by direct cancellation. The combined high–high term, as a function of the original integer inner product j, is
```
B(j)=a[K₂(j/18,1)−u²K₂(j/18−p,s²)]
    +b[K₄(j/18,1)−K₄(j/18−p,s²)] .
```
These are the two original formal kernels minus the two positive semidefinite quadratic forms in the projected 29-dimensional space. Lows against lows cancel. If K≥0 satisfies B(j)≥B(7)−K(7−j) for all geometrically allowed off-diagonal j, then the *total* is bounded below by
```
2m·2549·min(0,D)+m·min(0,B(18))+m(m−1)·min(0,B(7))
−K[11m−(18p−7)m²].
```
When m=1 only the diagonal is needed, but charging the nonnegative deficit budget remains safe. On each of 160 closed subintervals of [7/18,1] the checker uses rational degree-four Bernstein coefficients (five exact interpolation values and a fixed inverse change of basis). It bounds K by the largest Bernstein coefficient of (B(7)−B(j))/(7−j), admitting every integer j≥18(2pₗ−1), j≤6 and j≥−7, for pₗ the lower endpoint. It relaxes the deficit using pₗ. It handles m≤35 in the first whole interval and m≤30 above; every admissible integer m is covered. A control polynomial difference is bounded by the differences of the corresponding coefficients, not a sampled maximum. The resulting global loss is less than 403/1000, while the original-coordinate price has floor >17.5. Thus J>17, impossible on the proposed layer.

**Station implications.** In the scaled station units, write rᵤ=P dᵤ. Every rᵤ and every rᵤ±rᵥ has squared length zero or strictly greater than nine in those units, because dᵤ·f=7f(u). Equivalently the scaled energy of a station projected onto the centered native span is either 28 or strictly less than 19. The same gap applies simultaneously to any signed integral collection of stations, with its actual incidences; one cannot arbitrarily assign pair adjacencies to avoid it.

**Replay.** Run `python3 -IBu verify.py PATH_TO_KW_EIGHTEEN_DIMENSION_TARIFFS` (the published sibling is the default). Only rational arithmetic and the published source certificate are used.
