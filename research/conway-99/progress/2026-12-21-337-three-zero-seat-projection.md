# Three near-zero seat rows determine a 337 within its closed-star seed

Zhang, Yongxian

Work on the last no121 six-type face: no true018, 024, 026, 121, 228 or 230. No rank or common-extension hypothesis is used beyond these physical absences. Fix one closed-star seed (p,O) of true337s, and any three seats in its four-set O. For each field retain its values at all far vertices with at least one of the three selected seats as a parent. **This projection is injective within the seed.** It does not claim injectivity between different seeds.

## Common negatives from agreeing rows

Each far vertex has exactly two parent seats in N(p): p is nonadjacent to it and μ=2. A nonadjacent parent pair has exactly one such far label, because its other common neighbor is p itself. The four O seats lie on distinct matched axes of N(p) (absence of 026), and each O seat sees six far negatives and no far positives: the eigenfield row is −6, with p and its negative matched mate canceling. Therefore agreeing on m selected O rows gives at least
```
                  6m−C(m,2)
```
common far negatives. There are also ten common near negatives. Consequently the pair product is at least this total plus the number of common positives minus the number of cross-positive/negative contacts. If the difference is unit, there are no such cross terms; the angle threshold from m agreeing rows is therefore 11+6m−C(m,2) for distinct second roots, and 12+6m−C(m,2) in a common-positive pair.

Now suppose two distinct fields agree on three O rows. Even with both possible cross terms their product is at least 24 (fifteen common far negatives and ten common near negatives), so the neutral difference has norm at most26. A raw026 would either be true026 or produce true121, both absent; hence product24 is impossible. A neutral signed difference of norm at most24 is necessarily unit. Thus there are no cross terms and the product q is at least26. Product28 would give 018, and q≥31 is below the neutral minimum14. It remains only q=26,27,29,30.

## The short three-seat lift

Write the now unit difference F=b−b′=1_S−1_R with k=|S|=|R|=37−q. Set δ=1 for different second roots and δ=0 for a shared positive pair, and e=e(S)=e(R) in the graph. Put h=A1_R−3·1_S−1 and g=b−h−d_p, where d_x=3e_x−1_{N(x)} is the station. Then h has charge 9−k and norm 2k²−25k+99−14e, by A²=12I−A+2J and the signed cross-edge count 4k+2e. Since b(S)=δ, b(R)=−k+δ, b·h=33−2k−7δ. Also h_p=−1 and g_p=−1. For the three agreeing seats T, their F-height is zero and g is +2 at each. Subtract their independent station sum D_T. The result is charge k−10 and norm 2k²−37k+170+14δ−14e and has its p-coordinate +2. For k=11,10,8,7 respectively, the largest possible norms (δ=1,e=0) are 19,14,16,23. The first is below the charge-one floor21; the second is neutral and incompatible with a double in norm14; the third is below the absolute charge-two floor22; the fourth is below the absolute charge-three floor33. This proves the injectivity.

## Extra structure at the two-row threshold

Fix just two O rows. If two fields of distinct second roots have unit difference and angle22, or two with a shared positive pair have angle23, their eleven common far negatives are exactly the negatives from the two retained rows. In particular the label of the two selected parents is a common negative. At either of the other two O seats s, at most two of its old six far negatives belong to these retained rows (one pair-label to each fixed parent). In each field the remaining at least four negative labels at s lie in its ten unretained far labels. The two fields' unretained subsets there are disjoint. Thus there can be no triple of fields in one fixed two-row projection with all three pair angles at this equality threshold and the indicated one-/two-root type: it would require three disjoint subsets of at least four out of ten labels.

In these same equality cases both remaining O heights lie in {4,5}. The lower bound four follows from the common negatives. For a unit balanced difference of shore size k, an exterior height is at most ⌊2k/5⌋: at height h, the A² neighbor sum is 2k−h, and its h neighbors in the negative shore contribute at least 4h positive-shore incidences. For k=14 this already gives at most five. For k=15, if s had height6, the six opposite-shore signed neighbors would use all 24 incidences, so every outside-support neighbor of s, including its matched mate a in N(p), would have height zero. Then the row of a agrees as well. It cannot be a parent of either old second positive since they are distinct and F is unit. As a near negative with positive p and zero mate s, it has exactly three far negatives, all common, but it can see at most two of the eleven common far labels (one paired label with each selected parent). This contradiction excludes height6.

## Physical edge counts in a fixed two-row projection

In a fixed two-row projection let c be its number of fixed far negatives, necessarily 11 or 12. For any m fields in the fiber, let a_v denote how many times vertex v is a second positive root, and let n_e count how many of these fields mark the far label e negative. Only unretained labels e are used here. Let Q be the sum of the pair inner products. Then
```
 Q = (11+c) C(m,2) + Σ_v C(a_v,2) + Σ_e C(n_e,2) − Σ_v a_v n_v.
```
The positive-positive bonus counts repeated second roots, the third term counts additional negatives, and the last term counts the directed cross-positive/negative contacts without a self-field correction (a positive and negative cannot coincide in the same field). At each second-root label v, C(n_v,2)−a_v n_v≥−C(a_v+1,2); the negative allowance cancels the repeated-positive bonus and leaves just −m.

The two remaining O rows are each of size ten after deleting the retained projection and intersect in exactly one label. They contain at least four negative labels per field in each row, and none of their labels can be a second positive root. If x of the m fields are negative at the shared label, each row contributes at least B(9,4m−x) on its exclusive labels, where B(n,s) is the minimum sum of C(n_i,2) for n nonnegative integers with sum s, achieved as equally as possible. Thus
```
        Q ≥ (11+c) C(m,2)+L_m−m,
        L_m=min_{0≤x≤m} [C(x,2)+2 B(9,4m−x)].
```
For m=3,4,5,6 the lower bounds L_m are respectively 3,11,19,32. In particular any physical clique having **all** pair angles equal to 23 in the fixed two-row projection has at most three fields: for four fields the right side requires L_4≤(12−c)·6+4≤10. This is not a bound of three on the entire physical projection fiber.

## A common extension and common positive pair

For this paragraph work at rank 38 and require all the fields to be eligible in one fixed maximal extension H. Also require that they share the other positive root, in addition to the fixed common star root and fixed two-row projection. In the [anisotropic quotient H⊥/H](https://github.com/mxym/math/blob/main/research/conway-99/maximal-marked-lattice/README.md), the centered field b+(1/3)·1 has norm 26≡5 and the centered pair product is q−11 modulo seven. Common-positive pairs in the fiber have q≥23. Apart from missing shells and the excluded angle-30, angle29 is the known r=8 common-positive case forcing 230. Angle26 is impossible in one H: the norm-5 two-vector Gram determinant with off-diagonal 26−11≡1 is 3 mod7, whose negative is a square, whereas a nondegenerate anisotropic binary form cannot have that determinant.

Therefore the physical products are only 23 and 27. The former gives identical residual vectors (their difference has norm zero), and the latter opposite residual vectors (their sum has norm zero). Each equal-residual class has at most two fields, by the same-positive two-row equality triangle exclusion above. If both residual classes had two fields, the vector obtained by summing one class and subtracting the other would have neutral norm 4·37+4·23−8·27=24. This is the forbidden true024 shell. Thus this fixed-H, fixed-positive-pair fiber has at most three fields. If the shared two-parent label is nonnegative, c=12 and even angle23 is impossible, leaving at most two. One cannot sum these caps over unspecified maximal extensions without additional bookkeeping.
