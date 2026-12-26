# The exterior overlap selector and a 16-split two-double bound

Zhang, Yongxian

At any rank suppose true signed-unit 016 and 026 are absent. For a neutral nonunit 026 axis, the single-site sign words of its genuine 018 decompositions are **distinct equiangular lines**: every pair of words has absolute inner product 2. This holds for both the 22-coordinate single-double and the 18-coordinate two-double words, without assuming that 337 is absent. In the two-double case there are **at most 16 decompositions**. This bound uses no mother-board search. At rank 38 with no genuine 016, 026, 337, the original-221 cone consequently forces **g≥2110**, **at least 362 doubled 121 edges**, and **at least 66 five/six-line graph triangles**. The remaining J=0 case is not excluded.

## Matching two splittings at both ends

Choose one orientation for the nonunit axis Q. Write each unordered split as (Q+w)/2,(Q−w)/2, choosing either sign of w. It has w²=46 since both endpoints are true 018 and Q²=26. For another split v, put k=w·v. The endpoint products (26±k)/4 show that k is one of ±2,±6: the [018 angular classification](../2026-12-24-nonunit026-splits/README.md) gives ±2,±6,±14 generally; at ±14 the two true 018s having inner product 10 differ by a cost-16 nonzero field, necessarily unit, contrary to absence of 016. There is no coincident cross endpoint: it would determine its partner from Q, hence the same split.

Write s,s' for the ±1 coordinates on the t singly occupied sites, t=22 or 18. Both w and v vanish at the doubles of Q. Apart from these singles they have exactly l=(46−t)/4 sites of magnitude two, namely 6 or 7. Let I,O be respectively the number of common exterior sites at which w/2 and v/2 have identical, opposite signs. The differences ((Q+w)/2)−((Q+v)/2) and ((Q+w)/2)−((Q−v)/2) are neutral integer fields of costs (46−k)/2 and (46+k)/2. They have respectively O and I double coordinates, and all other entries are single or zero. A neutral cost at most 24 cannot have a double: subtract the matching signed station d_i, using d_i²=23 and d_i·h=7h_i for neutral h, to obtain an absolute-charge-one field of cost at most 19, below 21. At cost 26 a nonunit field has exactly one double, or two opposite doubles on the main edge of the associated true 121, by the [actual inversion](../2026-12-24-nonunit026-splits/README.md). The unit case at 26 is ruled out here by hypothesis.

Orient v so k>0. At k=2 both costs 22 and 24 are unit, hence I=O=0 and s·s'=2. At k=6 the cost-20 field gives O=0, and the cost-26 field gives I=1 or 2. Consequently s·s'=6−4I is again ±2. The negative orientations follow by reversing v. In the two-contact case the common exterior points have opposite signs within each split and are adjacent, since they are the two signed doubles of the cost-26 field. In particular repeated or antipodal t-signatures cannot give different splittings.

## An integral Frobenius bound on three six-coordinate blocks

For a two-double axis index the 18 entries by the 3 O / 3 A far singles, the 6 M near negative singles and 6 P near positive singles of the [full two-double diagram](../2026-12-24-nonunit026-splits/README.md). In Aw=−4w the two double sites have value zero; their inactive neighbors and common cap also have w=0, so each group M and P has sign sum zero. Orthogonality w·Q=0 then says that the O sign sum equals the A sign sum. Flip all three A signs in every word: the first group O,A now has zero sign sum as well. Thus each of the three length-six blocks is a balanced ±1 word. This fixed sign isometry leaves all the dot products unchanged.

Suppose there are 17 lines, discard extras if necessary, and orient arbitrarily. Put their three blocks into n by 6 sign matrices S_a with n=17. Let R be the sum over all unordered pairs of words of the number of blocks that agree up to overall sign. Each block alphabet has only binom(6,3)/2=10 antipodal lines, so each contributes at least seven equal-line pairs by distributing 17 among ten boxes. Therefore R≥21.

Write B=Σ_{a<b} ||S_a^T S_b||_F². For a pair of different rows orient to inner product +2, which leaves both R and its contribution to B unchanged. Their three block inner products are 6−4d_a for integers d_a from 0 to 3 with sum 4. Up to permuting blocks the only possibilities for d are (0,1,3),(0,2,2),(1,1,2): the number r of equal projective blocks is respectively 2,1,0 and the sum of the three cross products (6−4d_a)(6−4d_b) is respectively −36,−20,−4, i.e. −4−16r. Each diagonal row contributes 3·36=108. Expanding the squared matrices entry by entry over ordered row pairs yields exactly
    B = 108n − 8 binom(n,2) − 32R = 4(n(28−n)−8R).
For n=17 this is at most 76. But each of the 108 individual entries in the three matrices S_a^T S_b is a sum of seventeen ±1, hence odd and of squared magnitude at least one. Therefore B≥108, impossible.

## Whole-three-absence consequence and replay

The retained [single-double cap 3](https://github.com/mxym/math/commit/617e6b0d75aacbf9f5d65c852a653621b4912f2c) and actual 3g:g axis inventories give E5≤(3·3+16)g=25g. On the rank-38 true three-absence face the earlier [J≥1 exclusion](https://github.com/mxym/math/commit/0c2ec607f4f6f3519e4903d1b20c4302469b2228) leaves J=0. The exact rational lower bound is in cert.json; it lies strictly between 2108 and 2110. Because g is even, g≥2110. The 693 graph edges carry at most two lines each, and their sum is g/2, so at least 362 carry two. The 231 triangles partition the edges. If n5,n6 count graph triangles with exactly five or six lines, then n5+2n6≥g/2−4·231≥131; thus n5+n6≥66. Different triangles, not multiple choices of rays on the same triangle, are counted here.

Run the pure-integer geometry check, then the exact 221-coordinate dual using the source.zip/base.py with the SHA checks embedded in the verifier. Neither program imports a solver.
    
    python3 -I geometry.py
    python3 -I verify.py source.zip base.py cert.json

Independent cloud-side replay of both scripts returned PASS: full sign-overlap case list, Frobenius obstruction 108>76, and exact 221-coordinate dual with 100 nonzero multipliers, 73 positive inequality weights. The lower bound g≥2110 and the two physical population consequences were verified.
