# A two-dimensional physical projection gives at most 41 genuine 016 lines in the no-026 rank-42 case

Zhang, Yongxian

At rank 42, if there is no true signed-unit 026 field, **there are at most 41 genuine unoriented 016 lines**. There is no other marking-absence hypothesis, and the proof does not require the exclusion of ordinary 016 angle six. In particular it applies with or without Fanos, 018 or 121. It does not exclude rank 42 with 026 present or assert that 41 axes exist.

**The physical Gram matrix.** In the [rank-42 four-bucket theorem](https://github.com/mxym/math/commit/e181b4bab055d7160b80498b51fbc72d7491c0c5), the four norm-two residue directions are (1,0),(0,1),(2,2),(2,−2) for the form diag(2,2) modulo seven. Each coherently oriented bucket of 016 fields has internal off-diagonal 2 and size at most 31. The two perpendicular bucket pairs have ordinary product zero, and each such pair has total at most 41 ([included residual certificate](residual/README.md)). The four cross cells can ordinarily attain −3 or 4 up to their determined signs. But absolute 3 forces a [genuine 026 short difference](../2026-12-22-angle-three-theorem-121-targets-and-orbit42.md), hence the cross values are exactly 4,4,4,−4 in those orientations.

Pick exactly 42 axes if available. Let m=(a,b,c,d) be bucket sizes and C have diagonal 2 and the within-/cross-pair products just described elsewhere. With U the indicator columns of the nonempty buckets, the full ordinary field Gram is 14I+UCUᵀ. On the within-bucket contrast spaces this acts by 14. On bucket constants it acts by B=14I+C diag(m), similar by positive diagonal scaling to a symmetric matrix. Test all principal minors; rank of a positive semidefinite matrix is the largest order of a positive principal minor. Sorting within pairs and swapping both pairs is harmless: each permuted cross sign chart is restored by row/column flips, since the four signs multiply to −1. Of 1,731 unordered profiles, exactly 23 give a positive semidefinite Gram of rank ≤44. These are (1,1,c,40−c), 9≤c≤20, or (0,1,c,41−c), 10≤c≤20. Write P=(3I−A+J/9)/7 for the 44-dimensional orthogonal projector onto the −4 eigenspace.

**Two singleton buckets: a rank-free projection lemma.** Select the two orthogonal fields u,v and any 37 of the fields in the opposite two buckets. Subtract from each selected opposite field its projection (±u±v)/4. These 37 residual columns have squared norm 14 and are pairwise orthogonal: in a single bucket the inner product 2 is exactly cancelled, while across two buckets the two sign pairs are perpendicular. The 39 columns span dimension 39. Let X=126 times the orthogonal projector onto their five-dimensional complement in P. At least 67 graph stations lie outside the two signed supports of size 16. For any two of these stations the corresponding entry of X is 2 modulo 9, since both singleton entries vanish and the 37 residual fields have integer entries there. The diagonal is 56−9h, where h counts the nonzero entries of the selected fields. All diagonals are nonnegative. If every outside diagonal were at least 11, their sum would exceed tr X=630. There is thus an outside station i of diagonal 2. But its row has sum of squares (X²)_ii=252 and already the 67 outside entries contribute at least 268. This rules out the two-singleton case, and in fact proves that two occupied perpendicular buckets on one side permit at most 36 axes in the other perpendicular pair.

**One singleton.** Call it u. Orient all fields in one of the other two buckets coherently and flip the entire other bucket as needed so that, after removing the u projection, the 41 columns f take the form w=f−εu/4 with Gram 14I+J. Indeed w·w=15, within each large bucket the off-diagonal is 2−1=1, and across the two large buckets the singleton signs are opposite and the product is 0+1=1. The unprojected fields have ordinary product ±4 with u. For an aligned pair at product 4, their norm-24 difference cannot have a double (a station translation would give charge-one norm ≤19, whereas 21 is minimal), so their common support consists of four sign-agreeing sites. These are two per sign.

For clarity, the bank split follows directly from the physical unsigned support: on each individual genuine 016 the positive and negative banks are independent. For three coincident positive sites, the charge-three translate v=f+g−K1_U has squared norm 37 and all three marked coordinates equal −1. Its ordinary sum is +33; the identity Σ v_i(v_i−1)=37−33=4 leaves room for at most two coordinates equal −1, not three. Negating both original fields covers three coincident negative sites. This proves the required two-plus/two-minus split.

There are exactly 83 stations outside u. At each, let h be the number of nonzero f and s their signed sum. The genuine split implies Σh=41·12=492 and Σs=0 over those stations. Let X=126·55 times the rank-two projector orthogonal to u and these 41 columns inside P. Since (14I+J)⁻¹=(I−J/55)/14, the dark diagonal and off-diagonal conditions are
     
    X_ii=55(56−9h_i)+9s_i²,
    X_ij ≡ 110+9s_i s_j (mod 495).

The congruence holds also on the diagonal. The 83 dark diagonals are nonnegative and sum to at most 252·55, so some anchor has 83 X_ii≤252·55. Checking 0≤h≤41, |s|≤h and equal parity, using global sign reversal, gives (h,s,X_ii)=(6,0,110),(6,2,146),(7,7,56).

**Square discriminant check.** Let L=ker_Z(A+4I). Primitivity gives L* = P Z^99 (extend an integral linear functional on L and project the resulting integer vector). Away from 3,7 the projector is locally integral. At 3 all projected e_i−e_j are integral locally and P e_i has exact order nine; at 7 the denominators divide seven and rank_F7(7P)=42. Thus det L=9·7^42 is square. The rational determinant of the 42-space is 16·14^40·55, so the two-dimensional residual space has determinant class 55. For a dark row j, w=X_jj, z=X_ij, a=X_ii, the number 55(aw−z²) must be an integer square: if the two residual vectors form a basis the determinant differs from the plane discriminant by a rational square, and if dependent it is zero. The positive scaling used for X does not change the class of a 2×2 determinant.

Enumerating each anchor's possible dark rows using these exact constraints leaves respectively 1, 7, 14 source types. For the three anchors the following respectively holds at every possible dark row:

    h−6 ≥ 0
    7w−17402+2655h+225s ≥ 0
    2w−4900+747h−63s ≥ 0.

Summing over the 83 dark stations using their h,s totals and their trace cap yields upper bounds −6, −41086 and −11456. No anchor survives.

Run the earlier orthogonal-pair subcertificate with `python3 -IBu residual/verify.py`, then `python3 -IBu verify.py` (all integer, standard library).
