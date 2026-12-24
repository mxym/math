# The complete 77-station lattice and the missing high-root dimension

Zhang, Yongxian

Let C be a true 22-point Hoffman coclique in a rank-42, no-Fano SRG(99,14,1,2), and put k=dim ker_F3(Bᵀ)≤2 for its 22-by-77 exterior cut. For the actual native cocliques meeting C in eight points, their high roots **cannot span twenty-two dimensions if there are at least 31 such hosts**. If in addition 018 is absent, they **never** span twenty-two dimensions, independently of their number. Thus for each of the four original hosts on the specified [four-high face](2026-12-24-M48-Y4-K4-eight-high-clique.md) there is a nonzero integral −4 field zero on C and orthogonal to all of its at least 32 (respectively 35) high hosts. These are restrictions on the high roots, not on the span of all 77 physical stations or an exclusion of the face.

## Determinant from actual point evaluations

All lattices have Gram determinants, not covolumes, as determinants. In the 99-dimensional real coordinate space use the Euclidean inner product. Put N=ker(A+4Id)∩Z^99 and W={v in N : v restricted to C is zero}. The real ranks are 44 and 22 respectively. P=(3Id−A+J/9)/7 is the orthogonal projection to the −4 space. Orthogonal projection of an ambient unimodular lattice onto a primitive subspace gives the dual of its integral intersection (an integral homomorphism on a primitive sublattice extends to the ambient free module). This argument also holds over each local integer ring.

We have det N=9·7^42. Indeed P is integral at every prime except 3 and 7. At 7, 7N*⊂N and the discriminant is elementary: the map z↦7Pz modulo 7 in the primitive N has image naturally isomorphic to N*/N. Its dimension is the rank of the Seidel matrix J−Id−2A, since 2·7P reduces to that matrix mod 7. At 3, first split off the +3 eigenspace by its integral projector (A−14Id)(A+4Id)/((3−14)(3+4)). Its orthogonal complement is unimodular and is the rational sum of constants with the −4 space. The primitive vector 1 therein has squared norm 99. In a unimodular lattice the orthogonal complement of a primitive vector has determinant valuation equal to the valuation of its norm, so the 3-valuation is two.

Let Γ be the image of N→Z^22 on restriction to C. At p≠3 the neutral station differences (3Id−A)(e_i−e_j) for i,j in C give 3(e_i−e_j) on C, spanning the sum-zero part locally. The difference with one exterior station has coordinate sum ±7, so Γ is the entire lattice if p≠3,7. At 7 these same vectors give at least the subgroup of vectors with sum in 7Z_7. To see it is exact, the radical quotient of N mod 7 is the [anisotropic residual plane at rank 42](../2026-12-22-rank42-integer-middle/README.md). Equivalently this is the original seven-residue form for actual evaluation fields. The centered field c=9·1_C−2·1 has norm 1386=198·7, so it is in the radical. Thus c·v=9Σ_C v is divisible by 7 for every v in N. The argument applies to every actual Hoffman coclique, and to actual rank-42 graphs, not to an arbitrary abstract block design.

At 3, Af=−4f gives B f_out=−4 f_C, so the reduction of Γ is contained in im B. Conversely, station differences with one exterior vertex give minus each block column modulo three. The 3-multiples of the sum-zero part are in Γ and the station difference sum ±7 is a 3-unit, so the quotient is killed by three. Hence [Z^22:Γ]=7·3^k.

The C principal Gram of P is 3Id/7+J/63, of determinant 3^19/7^20 (eigenvalues 3/7 repeated 21 times and 7/9 once). The determinant of the orthogonal kernel of a full-rank coordinate restriction is det W=(det N) det(P_CC)/[Z^22:Γ]². For example, prove the formula by choosing an integral basis of W, extending via lifts of a basis of Γ, and taking the Schur complement: the Gram of those lift components orthogonal to W is Γ_basisᵀ(P_CC)⁻¹Γ_basis. It follows that

    det W = 3^(21−2k) · 7^20.

## The station lattice

On the exterior let K be the induced adjacency and P_W the Euclidean projection onto W over the reals. The station vectors u_x=√21 P_W e_x generate precisely U=√21 W*, since W is primitive in the exterior 77-space. They all have norm squared six. In fact

    (u_x·u_y) = 21 P_W = 9Id−3K−BᵀB+J.

This follows by separating the constants, the 21-dimensional nonconstant B row space (K eigenvalue −1) and ker B (K eigenvalues 3,−4), using BBᵀ=12Id+2J. The right side vanishes off W and acts there by 21. Thus U is integral and even, has rank 22 and

    det U = 21^22 / det W = 49 · 3^(1+2k).

It satisfies 21U*⊂U, so its 7-primary discriminant is elementary of dimension two. In particular the nondegenerate quotient of U mod 7 has dimension 20. For every high or low partner D the [actual rooted vector](2026-12-24-M48-Y4-K4-22-local-root-code.md) is r_D=w_D/√21 with w_D=3P_W 1_{D outside C}; it belongs to U. Indeed, for all v∈W, w_D·v=3Σ_D v∈21Z by the same anisotropic-plane property applied at D. For every station, r_D·u_x=w_D(x). This realizes the rooted lattice inside the full physical U; it does not assume that the roots span U.

Modulo three the station Gram equals the negative Gram of the exterior block columns b_x−1_C. These span (ker Bᵀ)ᵖᵉʳᵖ∩1_Cᵖᵉʳᵖ: the b_x span Vᵖᵉʳᵖ where V=ker Bᵀ and contain 1_C since the row sum is 14; subtracting 1_C from b_x is the projection onto 1_Cᵖᵉʳᵖ as 4≡22≡1. V is totally isotropic by the [two-weight classification](2026-12-24-M48-Y4-K4-22-ternary-rank20.md). The resulting nondegenerate ambient dimension is d=21−2k.

## The full-rank high-host obstruction

Let H be the integral span of the high r_D. It is a positive even root lattice (norms two, integral products); its components have standard ADE types. Write R for the high-root Gram. As the listed roots generate H integrally, the rank of R mod any prime equals the Gram rank of H mod that prime. In each irreducible component choose positive roots containing our entire acute family: its sum pairs positively with every listed root and can be perturbed to a regular linear functional. If H contains an A₂ component, exactly two acute high roots r,s generate it, with r·s=1. The vector ρ=r+s lies in the radical of the high Gram mod three but has nonzero image in the nondegenerate ambient quotient. Indeed if its image there were zero then Bᵀ(y_r+y_s)=0 mod 3 under the [ternary contact map](2026-12-24-M48-Y4-K4-equal-root-sums.md), where y_r=1_{C∩D}+1_C. All 77 integer coordinates w_r+w_s would be divisible by three. Their sum divided by three extends by zero on C to a neutral integral field of squared norm 21·6/9=14, forbidden by no-Fano. A subspace with nonzero radical in a nondegenerate d-space has Gram rank at most d−2. Hence rank_F3 R≤21−2k−2 if A₂ occurs; without A₂ use 21−2k.

Suppose now H has rank 22. Then its determinant is det U times the **square of an integer**. Standard ADE determinants are n+1 for A_n, 4 for D_n and 3,2,1 for E₆,E₇,E₈. Their Gram defects modulo three are one exactly for A_n with 3|(n+1) and for E₆, zero otherwise. Direct [integer enumeration](2026-12-24-M48-Y4-K4-station-lattice.py) of all 5,713 unordered rank-22 decompositions leaves the following list. Each line for k=0 has two A₆ factors **in addition** to the displayed remainder.

| k | remaining components outside 2A₆ | upper bound on genuine high partners |
|---:|---|---:|
|0|5A₁+A₅|25|
|0|4A₁+3A₂|24|
|0|4A₁+E₆|29|
|0|A₁+2A₂+A₅|25|
|0|A₁+D₄+A₅|26|
|0|5A₂|24|
|0|3A₂+D₄|25|
|0|2A₂+E₆|29|
|0|D₄+E₆|30|
|1|5A₂|30|
|2|none|—|

For k=0, two different pairs of chosen roots cannot have equal sums. To verify the component bounds the checker forms all 15/21/12/36 positive roots of A₅/A₆/D₄/E₆ from simple roots by reflections increasing height, then exhausts subsets whose pairwise products are nonnegative and whose unordered pair sums are all distinct. It finds no family of size 7/8/6/12 respectively (130/1,419/31/4,683 visited nodes in deterministic order). The simple-root construction is the usual height induction: any nonsimple positive root has a positive product with a suitable simple root, which can be subtracted to lower height. The complementary bounds for A₁ and A₂ are 1 and 2.

For k=1, roots of A₆ have the form e_i−e_j on seven coordinate labels. No index can occur as both a head and a tail in the acute family. The selected directed edges therefore form a bipartite graph. Choose a linear functional on F3^22 mapping a generator of V to one, and label each edge by its value on the corresponding U_D. Every four-cycle has nonzero alternating label sum: the opposite edge-root pairs have equal real sum and distinct U-pair sums modulo three, with difference in V. Thus any two sources have at most three common targets (the two-row label differences there must all differ). An orientation reversal is allowed. For side sizes 3+4, even eleven edges leave two sources sharing all four targets, so at most ten; 2+5 has at most eight edges; all other side sizes are immediate. Each A₆ therefore gives at most ten selected roots. This proves the 31-host obstruction, regardless of presence of 018.

## Sharper on the selected face with no 018

Under the additional physical absence of 018, the full rank is impossible **even for fewer high partners**. A neutral integral field of norm 18 is an 018 by the [short-support characterization](../../norm18-extremal-stars/README.md). If an A₆ component occurs, use its standard integral root coordinates and the vector σ=(1,1,1,1,1,1,−6) of squared norm 42. Its products with every A₆ root are divisible by seven and it is orthogonal to every other component, so σ lies in the radical of H mod seven. If it mapped to zero in the nondegenerate quotient of U mod seven, all station products σ·u_x would be divisible by seven (the stations actually generate U). Then (√21 σ)/7, represented on the 77 exterior sites and extended by zero to C, would be a genuine integral neutral norm-18 field: 21·42/49=18. This is impossible here. As before, the nonzero radical in the 20-dimensional nondegenerate quotient implies rank_F7 R≤18.

At rank 22 we always need at least two seven-defective components just from the 20-dimensional ambient quotient; the only possibilities in ranks ≤22 are A₆,A₁₃,A₂₀, each with defect one. Without A₆ two such components cost at least 26 dimensions. With A₆ the strengthened 18 bound requires at least four seven-defective components, costing at least 24. Both are impossible.

**Remaining issue.** A physical orthogonal direction exists for each old C, but it can vary with C and need not be orthogonal to the low partners. No contradiction for all eight hosts, all M48, or rank 42 has yet been deduced. Replay: `python3 -I 2026-12-24-M48-Y4-K4-station-lattice.py`.