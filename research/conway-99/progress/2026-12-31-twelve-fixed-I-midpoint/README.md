# A fixed −2 set on twelve odd sites: midpoint defect, small fibers, and unmarked inverse receipts

Zhang, Yongxian

Let W be a four-direction 226 square field with twelve odd sites and no pole, in a hypothetical SRG(99,14,1,2). Keep the physical square hypotheses (W≤1, AW=−4W−8), but take **all ranks and all palettes.** Write W=σ−2·1_I, σ=1_P−1_M, t=|P|, |M|=12−t, |I|=16+t and k=e(I). Throughout, different W means different **fields**, not necessarily different labeled presentations.

Use the three [signed-defect identities](../2026-12-31-twelve-middle-binary-inverse/) with H=Aσ/2−1_I, d=A1_I, f(x)=x(x+1)/2:
```
 d = 4·1 + 2W + H + 1_I,
 sum H = 13t−100,        sum f(H)=D=t²−3t+6−3k,
 (A+2 Id)H = 4σ+2·1_I+(2t−16)·1.
```
Alternatively the first identity follows from AW, the last from A²=12 Id−A+2J, and the scalar identities by the expansion in the signed-defect proof.

**Unconditional distance bound.** For two fields at the same unlabelled actual I, t and k coincide. The first formula implies H−H′=−2(W−W′). Thus M₀=(H+H′)/2 is integral at every station. Let r=||W−W′||² and put
```
 b(I) = sum_{v in I} binom(d_v,2)
        + #{v outside I:d_v=0}
        + sum_{v outside I:d_v≥7} binom(d_v−5,2).
```
Completing the square gives **r=2D−2 sum f(M₀)≤2(D−b(I))**. Indeed at v in I one has M₀=d_v−1, while outside, d_v−6≤M₀≤d_v−2. The least f on this integer interval is 1 for d_v=0, is 0 for 1≤d_v≤6, and is binom(d_v−5,2) for d_v≥7.

If D−b(I)≤6, I has at most one W: a nonzero integral neutral difference has norm at least 14. In particular this covers **every t=2 or 3**, as well as t=4,k≥2, t=5,k≥4, and t=6,k≥6. A single actual I cannot have distinct t because its cardinality determines t. No claim on the total number of independent sets is required.

**Next radii.** For D−b(I)≤8 there are at most two fields; for D−b(I)≤9 there are at most four (at most two if no genuine 016). To see this, nonzero neutral differences of norm at most 18 are signed-unit and have squared lengths in {14,16,18}. Entries ±2 or larger would shift to a charge-one field below the minimum 21; parity and the neutral minimum exclude other lengths. For three distinct fields, write their three squared distances. Two distinct Fano axes have absolute product at most four, by the [physical intersection and product table](../2026-12-29-fano-018-026-supply/). Two distinct true 016 axes have product at most four by the [all-rank 016 angle theorem](../2026-12-28-all-rank-016-product-three-excluded/). The [mixed Fano–016–018 exclusion](../2026-12-24-fano-mixed-class-excluded/) prohibits product 6 between 14 and 16; the [018 triangle exclusion](../2026-12-24-018-A2-twelve-edge-excluded/) prohibits product 9 between two 18 axes. The product 11 of two 18 axes is impossible as well: the cheaper oriented difference would have norm14, and two 18 axes of product 11 are excluded by the complete [accepted 018 pair-support table](../2026-12-25-all-rank-018-slot-and-support/). No two incident sides can represent the same axis since then the third squared length would be zero or at least 56.

Specifically a 14,14 pair would have product ≥5, and a 16,16 pair product ≥7. The 14,16,18 triangle contains a forbidden mixed product 6, and 14,18,18 contains the forbidden product 11. An all-18 triangle is forbidden. Thus every triple has precisely one 16 edge and two 18 edges. This is impossible if either 16 or 18 is unavailable. If there are at least three fields the 16 edges form a matching (two cannot share a point) and every triple meets this matching, so there are at most four fields. At four, the 16 edges form a perfect matching. These are capacities, not existence claims.

**A second inverse across *all* I of the specified t.** An actual pair with same I supplies its unoriented difference axis f₀=±(W−W′) and M₀. The last identity yields, without choosing an orientation,
```
 J=(A+2 Id)M₀/2 +(8−t)·1 = σ+σ′+1_I.
```
Then I consists **exactly** of those sites with f₀=0 and J=1: at an unaltered site outside I the sum σ+σ′ is even, and every I is unaltered. We can now recover σ,σ′ from their sum and their signed difference, up to swap. Thus (M₀,unoriented f₀) is a global inverse for the unordered field pair, independent of how many square presentations exist.

Put d₀=D−r/2 (using the actual D, not the discounted value). The odd support B of M₀ has even neighborhood at every station since (A+2)M₀ is even. If d₀=0, M₀=−1_B and |B|=100−13t: the unmarked pair (B,f₀) therefore pays **at most one source globally**, in a fixed t layer. In particular this applies to each D=7 Fano repetition. If d₀=1, M₀=−1_B+2ε e_x, with a single exception x, sign ε determined by |B|=100−13t+2ε. Assume f₀ is signed-unit; this is automatic at squared lengths 14,16,18,20. Let S be its unsigned support. On S, J is odd since σ−σ′=±1 and I is absent. Consequently a price (B,unoriented f₀) determines **all of N(x)∩S**: it is exactly the subset of S where (8−t)·1−(A+2)1_B/2 is even. If this subset is nonempty it has at least two points (A1_S is even, from Af₀=−4f₀), giving at most two x, and at most one if it has size at least three. If empty, x must be blind to S.

For a signed-unit neutral axis with s sites per shore and e internal edges *per shore* (equal by summing Af₀ over each shore), e(S)=4s+4e. Set h=A1_S/2. All h are nonnegative integers, sum h=14s, sum h²=4s−2e+2s² from A². Since the indicator of h=0 is at most (h−1)(h−2)/2, there are at most 99−19s+s²−e blind sites. Thus a defect-one price (B,f₀) has at most **15,11,9,9** sources when r=14,16,18,20 respectively; retain the −e saving for the empty footprint. For both defect banks the charge of W and all true binary words are physical, not a promise that an arbitrarily generated pair is realized. Receipts for arbitrary d₀ are not covered by these last two unmarked caps.

Run `python3 -IB verify.py` from this directory to check the pointwise quadratic identity and rebates, the exact tiny colored-clique enumeration, and all four unsigned-axis blind bounds.
