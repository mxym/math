# Whole-rank short-pair pressure for physical 026 and 337, with individual low-axis prices

Zhang, Yongxian

At native rank 38 let M=U026/2+B: one point for each actual signed-unit 026 up to reversal and one per actual positive-charge 337. In contrast to a per-residue bin or a rooted slot, all these points may be compared. For two distinct projective centers define r=26−|x·y|. Write E_r for the number of unordered pairs at r, and E_≤17 for their union up to 17. This convention chooses the closer sign; it need not be the literal difference of the two originally printed positive-charge fields. Define
```
s=1324766675095/3449937615788517,   d=876105082400/71189979897,
T(M)=(s M²−d M)/2.
```
Then at all of rank 38, without any marking absence,
```
E_≤17 ≥ T(M).
E_≤17 + 4E_7 + 3E_8 + 2E_9 + E_10 + E_10^opp + E_14^same ≥ 5 T(M).
```
The last two subsets refer to the corrected F7 *vectors after orienting the real inner product positively*: E_10^opp counts opposite vectors and E_14^same equal vectors. They are not extra pairs. For no018/no337 the [true-026 lower bound](../2026-12-21-rank38-no018-no337-force026/README.md) gives M≥69080, hence at least **491158 different physical 026 line pairs** at r≤17. This does not require a common root and cannot be added to any common-star flag demand. At 69080 the exact rational first lower bound is 1694461714490173948000/3449937615788517. The derivative is positive thereafter. Small M may give a vacuous bound.

## Physical center, signs, and marks

Use the [rank-38 projective norm-26 pool](../2026-12-24-rank38-projective26-pool.md) and its original/native centered dictionary. A neutral line uses center u, and a true 337 b uses x=b+(1/3)1, squared norm 37−11=26. Folding is modulo the constant, always taking representative charge 0 or ±3. A 337 center has all 99 entries congruent to 1/3 modulo one: it is not a neutral line and the opposite of such a center cannot be another positive-charge center. Two centers of that same charge are equal only for identical b. Thus the stated M counts distinct projective objects with no factor two ambiguity. One can also apply exactly the same inequality to the larger pool replacing U026 by raw G026; do not add the two inequalities.

Real pair products are integral, and |x·y|≤19 since any nonzero centered sum or difference has squared norm at least 14. The original corrected six-dimensional F7 quadratic space is isometric to the sum of six squares and all these centers have residue of norm 5. Its dot is reduction of the centered real dot. Nonzero native centers have squared norm at least 28, since native 014 is zero and a charged center of norm 14 would require printed cost 25. Thus at |x·y|=19 the oriented equal-residue relation is impossible (it would produce a native center of norm 14). Use all other cells consistent with the dot residue, even where true fields might impose more conditions.

The actual shorter vector has centered norm 2r. For two 026s, and for two 337s of positive centered product, it is neutral; for mixed 026/337, or for two 337s of negative centered product, its folded charge is ±3 and its printed cost is 2r+11. In particular E7,E8,E9,E10 use respectively genuine 014,016,018,020 **neutral** difference axes: a charged cost would be less than the absolute signed-sum floor 33. These low neutral fields are unit since any double would translate to charge one of cost below 21. For a fixed projective difference axis g at any of these distances, the source pairs form a matching on the M projective lines. For a chosen orientation x, the equality of endpoint norms forces the sign of g by x·g=g²/2, so the only other possible center is x−g. Thus E_r≤floor(M/2) times the actual number of the corresponding unoriented axes, not the oriented population.

In the exceptional E_10^opp cell the *other* sign has squared length 84 and is original/native. In fact E_10^opp≤D84 with no M factor: this is exactly the global unique-representation r=42 case of the cited projective-pool theorem (after normalizing the two endpoint residues to the same sign). For E_14^same the shorter direction is native of centered norm 28, not an ordinary directional upper bound with the native multiplicity discarded. These actual categories can replace parts of the weighted necessity without spending the same pair twice.

## Checkable product kernels

On real 44-space let H_l(a) be the harmonic cosine polynomial at a/26, normalized by H_l(26)=1. The addition formula on the sphere gives a positive semidefinite Gram kernel: it is the appropriately normalized sum of products of an orthonormal basis of the degree-l real spherical harmonics. The checker uses H_0=1,H_1=a/26 and the usual recurrence with denominator l+41 at step l≥2.

Use all **16856** vectors of norm 5 in F7^6. The relation c(x,y) is 0 for equality, 1 for antipodes, and otherwise 2+(x·y mod 7) with residues in {0,…,6}. These are complete orthogonal orbits on ordered pairs: on the independent ordered pairs the isometry of the two spanned planes carrying one pair to another extends by Witt's extension theorem, including when the plane is singular. All nine relations are nonempty. The verifier lists four explicit rational class functions A,B,C,D, and the constant I. Each yields a symmetric matrix K_ij indexed by the entire finite sphere. For every relation it directly enumerates all common intermediate vectors z; it verifies K²=hK with h respectively 172/25,49/4,196/25,98/25,16856, all strictly positive. Therefore the matrices really are PSD (equivalently K=K²/h). This does not require guessing eigenvalues or assuming that the actual finite residue vectors occur with equal multiplicity.

The verifier lists ten nonnegative rational multipliers for the product kernels H_l(a)K(c). The finite parity is (−1)^l, so the products descend to projective centers: changing either real representative and its associated finite sign simultaneously has no effect. Tensoring the real and finite Gram vectors proves positivity on any actual population, including repeated native residues. Let P be their weighted sum plus s. Therefore the full ordered double sum is at least s M². The diagonal P(26,0)=d; enumeration of the 25 permitted off-diagonal cells verifies
```
P ≤ 1_(r≤17);
5P ≤ 1_(r≤17) + 4·1_(r=7) + 3·1_(r=8) + 2·1_(r=9)
     + 1_(r=10) + 1_(r=10,c=1) + 1_(r=14,c=0).
```
Subtract the diagonal and divide by two in each bound. This is an exact rational certificate, independent of the optimization used to find weights.

Run `python3 -I verify.py` (standard library; direct finite-sphere and rational arithmetic). The result is a joint lower bound on available close pairs, not a solution of the graph or of rank 38.
