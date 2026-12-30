# Opposite native pins force 2,433 actual 022 marks and fifty line-disjoint pairs

Zhang, Yongxian

Assume the [rank-38 single-native-Hoffman region](https://github.com/mxym/math/commit/4906051cf6800225f8c4ff49c6d261b8f0aa8771). Fix its actual Hoffman 22-coclique C. Genuine 018 lines are balanced on C, with t=0,1,2,3 sites in each shore and populations n_t. Different signed representatives have products in 0, ±1, ±2, ±3, ±4, ±7. Fix one ordering of each unordered pair I={p,q} of C sites; orient each participating line positive at p and negative at q. Let m be the number chosen at this pencil and e the number of unordered pairs of them at signed product seven. Such a pair has a genuine 022 difference (cost 22 neutral is unit). These are *opposite* marks, not the same-sign pencil previously studied.

**Local and global bounds.** Every chosen subfamily satisfies 2e≥7(m−21). If E counts the marks on all 231 pencils, with their actual unordered C keys, then
~~~
E ≥ 2433 + 7(n0+n3).
~~~
At least 609 different 018 line pairs carry such a mark, including a matching of at least 50 pairs with no reused mother. At least 2427+7(n0+n3) different **(genuine unoriented 022 axis, unordered opposite C pair)** signatures occur; an axis can occur at several different keys. In fact no signature is repeated except possibly at the unique C pair of an actual Fano, even there at most twice, with at most six excess copies over the whole graph. These are necessary conditions, not a J=1 exclusion.

## Root geometry

Put D=d_p−d_q, where d_x=(3I−A)e_x, so D²=42 and D·f=14 for every participant. For two distinct sources f,g with product j, D−f−g is neutral of cost 22+2j and values +1,−1 on p,q. This forbids −3,−1,+1 since neutral norms 16,20,24 are empty here: their possible doubles would correct to a charge-one field below the minimum 21, and genuine fields of those norms are absent. Product −7 is impossible by the common +1 of the sources at p (the sum of norm 22 would have a double). Thus the local alphabet is −4,−2,0,2,3,4,7. At −4 the correction is a Fano, oriented positive at p and negative at q. In this palette at most one Fano line exists, is nonnative, and it has one positive and one negative site on C; see the [fixed Fano and native anchor proof](https://github.com/mxym/math/commit/52134a80e6c239e34a1b1df8e11432d599e1f334) and the [no orthogonal Fano theorem](../2026-12-24-no-orthogonal-fano/). Thus only its one exceptional C pair could see −4.

At −2 the correction h=D−f−g is a genuine 018 with the same pins. It has products −2 with both, and the three are distinct. For fixed f, D−f has squared norm 32: two different decompositions into other pairs on the pencil are impossible since the four cross products sum to at most 28 (a common signed summand cancels). In the **complete** pencil the −2 graph is therefore a vertex-disjoint union of triangles and singletons. Every outside participant meets each such triangle in products summing to 14 (the triangle sums to D), hence has either (0,7,7) or (3,4,7). This does not say every subfamily contains the third mother.

## A sparse six-space rank test

Write S=Σf_i, d=Σ_{i<j, j_ij≠7}(4−j_ij). Then S²=14m+4m²+6e−2d. Projection onto D gives the useful first inequality
~~~
9e ≥ m(m−21)+3d .
~~~
It already implies the claimed slope for m≥32; for m≤21 the slope is nonpositive. For 22≤m≤31 the following short integer calculation includes the possible Fano exception everywhere, so never assumes the raw norm-26 shell is empty.

Take k nearest m/3, V=S−kD, r=m−3k (0 or ±1), n=V²=14m+4m²+6e−2d−28km+42k². At a selected mother let z be its seven-degree, b its sum of deficiencies 4−j over the remaining neighbors. Then V·f=v=14+4m−14k+3z−b. The sums of z,b are respectively 2e,2d. Apply
~~~
(3v−14r)² ≤ 40(3n−14r²)
~~~
by Cauchy off D (D·V=14r). For V=0 both v,r vanish. If n=14, V is a Fano and the only signed products v with an 018 are 0,±1,±2,±5, by the linked fixed-Fano proof. If n=18 then V is genuine; for r≠0 its orientation rV belongs to this pencil (possibly outside the selection); for r=0 it cannot be the signed copy of one of these mothers. At most one vertex ever attains |v|=18. Only nonnegative even n are allowed; 0 and all n≥14 other than 16,20,24 are retained before these short-field tests.

Over F7 the actual Gram (f_i·f_j) factors through the rank-38 six-dimensional nondegenerate finite space ([normalization and square determinant](../2026-12-20-rank38-337-seven-common-pair.md)). Therefore A=(f_i·f_j−4) mod 7 has rank ≤7 and zero diagonal. Its support graph has e plus at most d edges; every edge counted by a positive z or b has nonzero residue because −3 is not in the pencil. If a vertices are nonisolated there are at least a−(e+d) nontrivial components, each giving rank ≥2 from a principal edge minor. Hence a≤e+d+3. Also a≤7 max(z+b): the supports of a basis of at most seven columns cover all nonzero rows. For m=30,n=0,d=3 the vertex equation forces every b divisible by 3. At most two vertices can then be deficient, necessitating a single edge of deficiency three, i.e. the impossible product +1.

The supplied standard-library dynamic program tries each of the 20 integer (m,e) cases between the elementary projection bound and the desired slope. For each allowed d it takes every single-vertex (z,b) passing the displayed tests and computes the *minimum* possible nonisolated population at totals 2e,2d and at most one self-copy. It does not assume a degree sequence suffices to make a graph. Every case fails; keeping no field-specific prohibition on raw norm 26 is material.

## Inverting repeated signatures

For a fixed sign of a genuine axis δ and the chosen I, order each signed pair f_i,g_i so f_i−g_i=δ. Distinct pairs have four distinct lines (the pencil orientation is fixed; a switched summand would force one of 2f−g or 2g−f of norm 62 to be a mother). The equalities f_i·δ=11, g_i·δ=−11 force cross products s,s−11 under equal/crossed ordering. The only compatible values in this pencil are (7,−4). Consequently an ordinary pencil uses δ at most once. Even in the exceptional one, every cross sum f_i+g_j=f_j+g_i is the *same* S₀=D−F for i≠j, by the unique sign of the Fano on I. A third realization on the same δ would force equal summands. Thus each signature has multiplicity at most two.

In fact at most three unordered pairs in the complete pencil split S₀ into 018s (that is, have product −4). They are disjoint by cancellation. Since S₀²=28, between two such pairs all four cross products must equal seven. Their (individually oriented) difference vectors have cost 44 and are orthogonal to each other and to S₀. In the finite six-space [S₀]=−[F] is nonzero isotropic: the station difference has zero class, the Fano is not native. Its orthogonal quotient by the isotropic line is nondegenerate of dimension four and nonsquare determinant (the ambient determinant is square and a hyperbolic plane has determinant −1, nonsquare mod 7). Four orthogonal differences of norm 44≡2 would be a basis of square Gram determinant, impossible. This gives at most three decompositions. Every duplicate (δ,I) gives two distinct such cross-pair decompositions; two fixed decompositions permit only the two ways of pairing their four mothers across them. So the total number of excess signature copies is at most 2 binom(3,2)=6.

## Actual graph totals

The [native prices](https://github.com/mxym/math/commit/f50e619d3b728c2d8ebbd47bbdb3c793085a63d6) give 3T−2N≥5546 for T=Σ t n_t, N=Σn_t. Hence Σ m=Σ t² n_t=3T−2N+2(n0+n3)≥5546+2(n0+n3); each axis meets t² **unordered** opposite C pairs. Summing 2e≥7(m−21) on all 231 gives the stated integer lower bound. Any marked pair has at most two common C positives and at most two common C negatives (an entire triple on one shore determines a t3 source in this region), so pays at most four opposite keys. Thus the same mark sum counts at least ceil(E/4) distinct source pairs.

Remove both endpoints of a maximal matching of size M in that whole source-pair graph. Each remaining pencil has no marked pair, hence ≤21 lines. The removed lines can supply at most 18M incidences in all, and at most 8M+5n3 by charging at most four on each line of type ≤2. Thus
~~~
18M ≥ 695+2(n0+n3),    8M+5n3 ≥ 695+2(n0+n3),
~~~
implying 70M≥3475+10n0 and M≥50. These are not additional pairs to add to the same-shore or general wedge matchings.

Run `python3 -IB verify.py`. The finite calculation takes under a second on ordinary hardware.
