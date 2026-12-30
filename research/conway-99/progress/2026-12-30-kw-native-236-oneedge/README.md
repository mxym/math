# Exactly-one-edge triples of native 22-cocliques: no kw layer J=27

Zhang, Yongxian

On the rank-38 four-marker support **kw** (exactly genuine 018, 024, 026 and 230), the count of original-native Hoffman 22-cocliques now satisfies **18≤J≤26**. This rules out the entire J=27 layer, not the full support or the mixed 018/026 branch. The new physical inequality below applies throughout rank 38; it does not need the kw marker assumptions.

## The physical three-set bound

Choose n distinct native Hoffman sets; write A for their singleton-intersection graph. A nonedge is an intersection of eight sites. Let I be the number of three-set subfamilies inducing exactly one edge. Then
~~~
I ≤ C236 − 693 − 17S + 9⌊n/6⌋,
~~~
where C236 is the raw native charge-two cost-36 count (counting actual vectors of the specified charge, not sign pairs), and S=C123−99 counts genuine native 123s. Indeed if AB is the unique edge, and C the remaining set, the oriented vector W=χ_C−χ_A−χ_B has coordinate sum −22, cost 66+2(1−8−8)=36 and is native as an integral combination of native coclique fields. It has **no positive double**. It need not be unit. The [exact positive-double 236 census](../2026-12-21-last-six-native339-Hoffman-prices/edge-prices.md) gives at least 693+17S unusable vectors without a marker assumption: for every edge xy the vector d_x+d_y has two positive doubles. For every genuine charge-one native Y and every one of its 17 negative sites y, Y+d_y has its unique positive double at y. Here d_y=(3I−A_graph)e_y, with norm 23 and Y·d_y=7Y(y)+2. The labels of both families are recovered from their positive doubles.

Two distinct representations of one W have disjoint three-label supports: their mod-two sum is a relation on the symmetric difference, and the [native short-relation classification](https://github.com/mxym/math/commit/33a99297623a0fc3f014ef581764c8a8b46b18d6) forbids nonempty support below six. Equal three-supports already have the same oriented representation because their singleton edge is unique. A collision therefore supplies a six-word, whose singleton graph consists of two disjoint triangles and whose real three-sums on the two components agree. The signed relation for this W must be this component partition up to exchange: each representation has its negative labels on an edge of one component and its positive label in the other. Equivalently the original three-sum equality, paired with a label, forces its component split (the Gram is nonsingular off the single signed relation). In either description there are at most nine unordered colliding pairs per six-word: select one positive label in each triangle; the opposite triangle's two other labels form its negative pair. Distinct six-word supports are [pairwise disjoint at rank 38](https://github.com/mxym/math/commit/9eab715164f7baff1a729f716df867e69bc89f77), giving at most ⌊n/6⌋ words. Bounding the occupancy excess by the number of collision pairs proves the inequality.

## Original-221 prices

Assume J=n=27 on kw; let q count intersections eight and p=351−q singleton edges. Station multiplicities sum to 594, so the sum of their second binomials is at least 99·binom(6,2). Since it equals 351+7q, one has q≥162. The hereditary 24-set span bound gives real native dimension at least 16, leaving the orthogonal true-018 span at most 28 on kw. The kw span lower bound gives native dimension at most 17. We use the [same full 221-row cone](https://github.com/mxym/math/commit/76efad7d86d7a7e7649adc2c948662d47d03ee5d), particularly F≤1 and the [pairwise distinct genuine native 028s reserved from all 018 splits](https://github.com/mxym/math/commit/f5c532be9bad439dd7e56dcc34e1a5273f01c1fc). Both certificates are exact. If q≥230, reserving 230 such axes gives J≤26 (156 terms, no fixed-J equality). Reserving 162 with J=27 gives **C236−693−17S≤500** (153 terms); this uses the [five canonical C rows](../2026-12-26-rank38-no-low-dense/verify.py) for C236, **not** that verifier's no-H dense-face hypothesis or any of its conditional prices. Hence I≤536.

## Opposite spectral bound

The label Gram (9/7 times the centered indicator Gram) is H=18I+4·11ᵀ−9A. It is PSD of rank at most 17. Consequently at least 27−18=9 eigenvalues of A equal 2. Its Perron eigenvalue ρ satisfies μ=2p/27≤ρ≤14, and is greater than two in the remaining interval 162≤q≤229. Remove ρ and nine copies of two. The remaining d=17 real eigenvalues have sum s₁=−ρ−18 and squared sum s₂=2p−ρ²−36. For a lower bound ℓ on their minimum we may use both −ρ and
~~~
(s₁−sqrt((d−1)(d s₂−s₁²)))/d
~~~
by applying Cauchy to the other d−1 eigenvalues. This ℓ is also a lower bound for the full spectrum if chosen ≤2.

Let τ count triangles. For any real c, sum (λ−c)²(λ−ℓ)≥0 over the residual eigenvalues and use trace(A³)=6τ:
~~~
6τ ≥ ρ³+72+(2c+ℓ)s₂−(c²+2cℓ)s₁+d c²ℓ.
~~~
All eigenvalues belong to [ℓ,ρ]. On testing (A−ℓI)(ρI−A) against the all-ones vector, the squared-degree sum is at most 2p(ρ+ℓ)−27ρℓ. Finally, summing the number of nonneighbors common to both ends of an edge gives the exact identity
~~~
I = 27p − sum_i degree(i)² + 3τ.
~~~

The portable verifier encloses ρ for each of the 68 values of q in consecutive intervals [a/200,(a+1)/200], including the endpoints. A negative upper bound on d s₂−s₁² discards an impossible interval; all others are checked. `isqrt` rounded upwards and outward endpoint choices certify ℓ, with no numerical eigenvalue assumptions. The rational test parameter c is chosen near (s₁−ℓ)/(d−1); either endpoint is allowed since the quadratic is squared. For the upper degree bound it uses (A−ℓI)(bI−A) with the upper interval endpoint b. Across all 29,876 remaining intervals the integer lower bound is **I≥546**, contradicting 536.

Run `python3 -IBu verify.py` in the published tree, or give the same dependency arguments as the preceding kw native-339 verifier if running from a relocated worktree. The 309 original price terms and all spectral intervals use only the standard library.
