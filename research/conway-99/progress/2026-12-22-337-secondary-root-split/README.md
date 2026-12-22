# Disjoint secondary-root accounting: 60,162 short rooted pairs of two precisely specified types

Zhang, Yongxian

Use the no-026 profile, the one-coordinate flipping partitions with 27,720 pools, and physical Euclidean half-square r of the previous one-flip five-field theorem (8f14646c0de345d71436afb2f955a0500701f37c). In each pool mark a pair as valuable when either (i) its fields have DIFFERENT secondary positives and r≤19, or (ii) they have the SAME secondary positive and r≤18. The two stocks are disjoint. We show that **each pool contains at most five fields with no valuable pair**, and obtain
```
 # rooted distinct-secondary pairs of r≤19
        + # rooted equal-secondary pairs of r≤18 ≥ 2B − 138,600.
```
This is 60,162 at B=99,381. Every flag is required to have equal or appropriately one-flipped zero decks at its marked positive p. A physical pair in (i) has only the one common positive p and cannot be double-rooted. A pair in (ii) can be flagged twice; this is not an all-mixed demand.

**Repeated secondary positives impose an additional charge defect.** In any valuable-free set every pair has r≥19, and pairs with different second positives have r≥20. For five members with second-root multiplicities m_v write s=Σ binom(m_v,2). Thus Σr≥200−s. Use h=6d_p+2D_O+D_A−Σ b_i of charge 3 in the majority-deck notation of the previous theorem. Any outer site q used as the second positive by m fields is outside the root star, the station base there is nonpositive, and the other 5−m fields contribute at worst −1 each to their sum. Hence h(q)≤5−2m. The earlier cost bound can be strengthened by 6 at m=4, by 20 at m=5, in addition to all the old star terms. Equivalently the corresponding upper bound on Σr decreases by 3 or 10 because its coefficient in the cost is −2.

A 5+0 pool subset is impossible: it has Σr≤187<190. Neither can a 4+1 subset be valuable-free. Its Σr≤194 implies s≥6, so its second-root multiplicity partition is 4+1 or 5, since 3+2 gives only four same-root pairs. In the former case Σr≤191 using the extra deficit, contradicting the lower 194. In the latter case Σr≤184, contradicting 190. More generally **any five pooled members all with the same second root are impossible** in a valuable-free set: the weakest upper bound in the base cases is 199 (for a 3+2 split), and the extra defect 20 reduces it to 189 <190. Thus a valuable-free pool of size six must split exactly 3+3 in its seed orientations.

**The 3+3 six-set.** There are 84 vertices outside the closed root star. They correspond one-to-one to non-mate pairs ij of the 14 seats: each outside vertex shares precisely two seats with p, and every such nonedge pair has one outside common neighbor besides p. A field b has exterior vector v on these labels, with squared norm 26 (one positive and 25 negatives). Its signed row sum at each seat is −6 on O, −3 on its four mates A, −2 on the residual six seats B0. This follows from (A_G b)(s)=−4b(s)−6 and subtracting b(p)=+1 and the unique mate's value. Give the costs c_s=3/8,1/8,0 to these three classes, and let t_ij=−c_i−c_j. Its row sums agree with v: a zero seat for instance sees three others of its own type, three nonmate A and six B0; analogous for A,B0. Since v−t has zero row sums, it is orthogonal to every pair-additive vector and in particular to t. Summing t² on the 84 positions gives 21/2. Hence each v−t has squared norm 31/2.

Use the corresponding center t′ for the other orientation. If the seeds differ by flipping paired seats, c changes by ±1/4 at these two seats, so ||t−t′||²=(24)(1/4)²=3/2 in the exterior. Differing seeds have two differing link values, adding 2 to the squared physical distance. Consequently the real centered half-square between any two vectors v−t is r for equal orientations, and r−7/4 for differing orientations; orthogonality to pair-additive vectors removes mixed cross terms. A 3+3 six-set has nine cross-orientation pairs.

Let R be the sum of the six centered exterior vectors. On the twelve exterior pair positions made from either flipped seat and any of the six seats B0, the sum of its six target entries is a half-integer (flipped seat contributes −3(1/8+3/8)=−3/2). The six pair positions within the three retained O or within the three retained A are also half-integral (−6·6/8 or −6·2/8). In addition, the twelve flipped-seat × retained-seat positions and the 36 retained-seat × B0 positions have target a quarter-integer at distance 1/4 from the integers. Thus ||R||²≥18/4+48/16=15/2. The standard sum-of-squared-distances identity gives
```
 Σ_all_15 r ≤ (36·31/2 −15/2)/2 +9·7/4 = 291.
```
The valuable-free lower bound is 300−Σ_v binom(m_v,2). Thus the latter binomial sum is at least nine. If every secondary multiplicity is at most four among six, the sum is at most binom(4,2)+binom(2,2)=7. So at least five members would have a common second positive, already excluded above. This proves the claimed five-member cap.

Finally, deleting one endpoint per valuable edge leaves a valuable-free set, so each pool with n members has at least n−5 valuable edges. Summing 2B memberships over 27,720 pools proves the statement. No further disjointness from previously published nonnative co-positive r≤20 estimates, and no graph exclusion, is asserted.
**Separate weighted statement.** Give a different-secondary pair weight (20−r)_+ and a common-secondary pair weight (19−r)_+. In a five-set its total is at least 200−Σr−s; in a six-set it is at least 300−Σr−s, where s is the number of common-secondary pairs in that subset. In a pure five-set the bound is at least 9: for maximum second-root multiplicity at most 3 use s≤4 and Σr≤187; when that multiplicity is 4 or 5, use the additional defect above before subtracting s=6 or 10. In the same way the 4+1 bound is at least 2. A 3+3 six-set has weight at least 3: if every secondary multiplicity is at most 3 then s≤6 and Σr≤291. If some outer secondary site q has multiplicity m≥4, its actual coordinate sum is ≥2m−6, while the corresponding target sum is nonpositive. The rounding penalty in the preceding estimate increases by at least (2m−6)²−1/4 (subtracting up to 1/4 already counted at that coordinate). For m=4,5,6 this yields integer radius-sum bounds 289,283,273 and s≤7,10,15, respectively.

Let L,R,M be the total integer weights within the two pools of x and y orientations and across them. For each feasible k+h=5 or 6, the average weight of a k+h subset is
```
 k(k−1)/(x(x−1)) L + h(h−1)/(y(y−1)) R + kh/(xy) M.
```
A missing pair class contributes zero. Impose the five-set and balanced six-set bounds above, plus L+R+M≥x+y−5. Exact finite enumeration gives the following relaxed minimum for x+y from 0 through 10:
```
 0 0 0 0 0 0 2 4 6 11 16
```
In particular the weight is ≥2(x+y)−10. For larger n, averaging over the ten-sets gives ≥16·C(n,2)/C(10,2), which also implies ≥2n−10. Sum over the designated partition to obtain **at least 4B−277,200 weighted units**, or **120,324** at B=99,381. This is a different statement from the unweighted 60,162 rooted pair incidences, not an extra disjoint count. Run `python3 verify.py` for the exact finite arithmetic.
