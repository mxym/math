# No full phase in the two common-point orbits

Author: Zhang, Yongxian.

## Conditional result

Use the precise hypotheses of mxym/math 75f20c625e376ff669b10d0a4f9d6fc94b1d636e. Let X be a 118-cap of PG(6,3) of hyperplane maximum ≤46, four-space maximum ≤19, with every 19-pencil of widths 46,43,43,43, and with every solid inside any hyperplane of width ≥45 containing at most eight points. Its ambient Gram is aaᵀ+bbᵀ for two distinct actual cap points. Suppose a 45-section G has Gram bbᵀ, with b its common 18-cut point. Use G as infinity and a as affine origin. The 72 remaining exterior labels project injectively to L in the quotient F₃⁵ by b.

**Then no hyperplane in X has width 46.** More precisely, there is no full phase (no second hyperplane through b whose width becomes 45 in X∖{a}). This does not exclude the two times eleven no46 residue profiles of mxym/math 651c016bef8f82ce820c6bd5ae49490380fa7a41. It gives no new global bound.

Inputs: 651c016b fixes the two orbit representatives of the 45-section, the normalized quotient normals p (first nonzero coordinate one) and the projected residue tables. There are 44 directions with G-cut h=18 having constant counts 24, and 66+11 directions with h=15,9. For each p and i=0,1,2 let nᵢ be the number of y∈L with p·y=i, put mᵢ=(nᵢ−24)/3, and let ρ=−mᵢ modulo three, e=Σ mᵢ²/6. We use the integer triple table and independence of ρ from i in b54c9edf5eb18c0560638f8fa52ccd8624f10833. A full phase has h+nᵢ=45. Every width-46 hyperplane contains a and b by the ambient Gram, and would give a full phase. The two preceding filters 651c016b and 75f20c62 leave exactly 160 and 620 *necessary energy lists* for profiles permitting fullness. Those lists are inputs here, not assertions that the indicated phases can be chosen. The supplied *.json and indexing sources are byte-identical to the preceding package; no regeneration of the earlier classifications is needed for this step.

## Integral inverse and its congruences

For every y in F₃⁵, counting projective normals that annihilate a difference gives

    M(y) = Σ_p m_{p·y}(p) = (40·72 + 81·1_L(y) − 121·24)/3,
    8+M(y) = 27·1_L(y).

A nonzero difference has 40 such projective normals and zero has 121. The uniform directions contribute zero. This identity will be checked at all 243 cells, with either 0 or 27 allowed **even at the origin**.

Let C(0),C(1),C(2)=0,1,−1, d_p=(m₁−m₂)/3 and a_p=m₀ (not the cap point a). The d_p are integers. The odd and even parts obey

    M(y)−M(−y) = 3 Σ d_p C(p·y) ≡ 0 (mod 27),
    M(y)+M(−y)−2M(0) = −3 Σ a_p C(p·y)² ≡ 0 (mod 27).

For every integer z, C(z mod 3)≡z³ modulo nine. Thus the odd condition implies that Σ d_p (Σⱼ C(pⱼ)Yⱼ)³ vanishes modulo nine on Yⱼ=0,1,−1. Reduce Yⱼ³ to Yⱼ. Interpolation works modulo nine because the differences between these three representatives are units. Pure cube coefficients vanish modulo nine, and mixed coefficients have factors 3 or 6. Consequently d modulo three annihilates the 35 evaluations of all reduced monomials of degrees one and three at p. We use these necessary conditions, not their converse. From the even part take just the 15 tests y=eⱼ and y=eⱼ+eₖ for j<k. Write A_{y,p}=C(p·y)², an integer zero or one. Then A a≡0 mod 9.

## Normalization and enumeration

For the actual lists the possibilities for m, up to permutation, are:

    (e,ρ) = (0,0) : (0,0,0)
            (1,1) : (2,−1,−1)
            (1,2) : (−2,1,1)
            (3,0) : (−3,0,3)
            (4,1) : (−4,2,2)
            (9,0) : (−6,3,3)

At e=1,4 there is a unique exceptional coordinate and d modulo three determines it, with d=0 exactly for exception at phase zero. At e=3, d must be nonzero modulo three, and then the three orders are distinguished by a_p/3 modulo three. At e=9, d vanishes modulo three and all three orders remain.

Select greedily five independent normals with e=1 or 4. Such five exist in *every* input, as shown in the INPUT histograms. A **single translation** of L makes their five exceptional positions zero by solving the five independent linear equations for the displacement. No other positions are freely reset. This preserves energy, ρ and the necessary conditions above since they hold for every translate of a set. This is only a normalization of a necessary relaxation: we do **not** impose that the translated origin is absent, that it still represents the point a, or that a full phase previously at zero is still there. If an original set existed, one normalized profile would pass.

Use the kernel over F₃ of the 35 equations on the flexible coordinates (e=1,3,4, excluding the five selected positions). The two halves of a basis are enumerated separately in phase.cpp, then every pair is added. Disjoint bit planes record the trits one and two; sums equal one for (1,0),(0,1),(2,2), and two for (2,0),(0,2),(1,1). There are fewer than 64 flexible coordinates. Discard slopes vanishing at any e=3.

For the even test start with a* equal to m₀ for a centered exception at e=1,4, zero at e=0,3, and three at e=9. Write u_p=1 if d_p is nonzero modulo three, zero otherwise. For e≠3 one has a_p≡a*_p−3ρ_p u_p mod 9, directly by the table. Let Z consist of the columns of A at e=3 and put t_p=a_p/3 there. Hence

    Z t ≡ A(ρ u) − A a*/3    (mod 3),

where ρ u denotes entrywise product. Integrality of A a*/3 is checked. Each left-kernel vector of Z gives a necessary test; the packed implementation uses both sides with reversed signs and counts the trits +1 and −1 on u's support. Each input has an END row checking the number of visits 3^dim and the unique survivors.

## Restoration and output

The replay inverse.py uses ordinary integer arithmetic on every retained slope. It independently rechecks all 35 products, loops over the actual permutations matching each slope, and reconstructs the right side from the m₀ of these permutations away from e=3. In every surviving profile Z has full column rank. Ordinary elimination gives one t, checked against all 15 rows, and exactly one order at each e=3. All possible exceptional phases at e=9 are taken by Cartesian product and checked for coverage. The 15 mod-nine equations are checked again after restoration. The stronger odd conditions at the five coordinate axes are reported (odd9) but do not prune the inverse test.

| Orbit | Tables | Kernel vectors | Nonzero at e=3 | Pass even | Tables with survivors | Whole profiles | Valid inverses |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 6107236932 |160|102,036,672|6,345,216|1,552|56|1,840|0|
| 6912543368 |620|108,833,868|8,188,128|1,408|48|1,536|0|

In the first orbit, 144 slopes have five e=3 columns of rank five and one e=9, and 1,408 have eight of rank eight with no e=9. This gives 144·3+1,408=1,840. In the second the counts are 64 and 1,344, giving 64·3+1,344=1,536. All 3,376 complete profiles fail the integral inverse. For instance, on index 1 of the first orbit (profile 794883, masks 9452191424641 and 25714459957288), t=(2,2,2,2,0) and e=9 exception at zero give 8+M(00000)=−27, not in {0,27}.

Indices count from zero, flattening the retained lists of sync-*.json in order. Each TEST row logs the orbit, index, residue profile identifier, unique mandatory full 15-cut index, energy digits (left-pad to 77), kernel dimension, number of e=3, number of left-kernel checks, and the three visit counts. Each *.out file has KEEP mask pairs followed by END for each table. Each *.inv row is [index, mask1, mask2, choices]; each choice records [t, string of e=9 exceptional positions, odd axis residuals mod 27, first bad [lexicographic cell index, value], SHA-256 of Python repr of the full integer array, surviving array or empty]. No reconstructed vector is dropped on account of the axis residuals.

## Reproduction

Use Python 3.10+ with assertions and GNU C++17 on x86-64 with POPCNT. The two commands regenerate *.out and *.inv; the final hash check includes them.

    sha256sum -c SHA256SUMS
    python3 -B -S phase.py > replay && cmp replay phase.log
    python3 -B -S inverse.py > check && cmp check inverse.log
    python3 -B -S report.py
    sha256sum -c SHA256SUMS
