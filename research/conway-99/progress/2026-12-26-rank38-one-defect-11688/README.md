# The one-defect spread and a further original rank-38 integer price

Zhang, Yongxian

At J=4,U=0,δ=1 the genuine native 123 population satisfies **S≤98** (no absences of ordinary marks required). Combining with the separate [actual spread surplus proof](https://github.com/mxym/math/commit/d99076e006afd5612055a130213622736e20a537) and exact original 221-column prices yields
~~~
M=G026/2+G337 ≥ 11,688 whenever D=G016/2=L24=G024/2=0.
~~~
S≤98 is not a uniform bound on all native 123s in rank 38; M≥11,688 is a no016/no024 covering statement, not a complete graph exclusion.

## Why the one defect is manageable

For J=4,U=0 all four blocks meet pairwise once. Nonconcurrent triples sharing a block cannot give the same native 339. If no triple is concurrent all four would spend distinct δ, impossible with δ=1. Thus there is an actual four-spread at p. Since there are no other blocks, a=0. The spread deficit inequality Σ_Y(1−Y(p))≤δ shows either all genuine native 123s take +1 at p (then their 9-pairs are regular and the [63-field argument](https://github.com/mxym/math/commit/4f22206903a4f4e1ec3a904985fc66398de78f14) already applies), or a unique Z takes zero and all S−1 others are +1. We treat the latter. Call them good fields.

Their possible mutual products are −5,2,9; the value −12 would give a native Hoffman block equal to their sum, which is 2 at p. For a 9-pair the neutral difference is nonunit (U=0), and a positive double u of one orientation gives A−B=d_u+T, with T genuine, T(u)=−1. The argument is the norm-23 station inversion; a literal would give wrong cost. If T is good then u∈N(p) and this is a regular comparison. If no such good pivot is available, the source is Z, and the edge is oriented A→B with A·Z=9, B·Z=−5. These follow from B+Z=A−d_u of square 36, and A−B=d_u+Z. Different exceptional edges with the same A cannot occur. Indeed the norm-28 A−Z is not unit and has no negative double: if there were a negative double at v, then Z−A=d_v+T' for a genuine T', and T'(p)=−1−d_v(p). This cannot be a good field. The sole possible bad outcome is T'=Z with v adjacent p, which would give A=−d_v, impossible. Since two doubles in a norm-28 direction are opposite, A−Z has exactly one positive double, and this recovers u and then its only possible B=A−Z−d_u.

## Size of the good groups

Let C be the good fields with no positive neighbor at p; let A_q be those positive at q∈N(p). The positive shore is a matching so these are disjoint and exhaustive. Within C no regular comparison occurs. Within A_q also none occurs, and product −5 is impossible because A+B−d_p would be a native 339 with value +3 at q. (In this ordinary-sign convention a +3 would translate by −d_q to a charge-four norm below 44; the precise norm is 39+23−2(21−6)=32.) So every 9 edge within either group is one of the exceptional edges above. The source vertices A satisfy A·Z=9 and form a subfamily with all mutual products ≤2 within the relevant group: their comparisons cannot be exceptional since the product difference against Z is zero, nor regular. Write a_G for their count in a group, and e_G for the number of its 9 edges. Thus e_G≤a_G; each edge has a different source. No source can also be a target since target product with Z is −5.

For the C subfamily of sources, projecting onto the constant, p and then Z bounds its mean squared norm below by 3+256/87. Indeed the p-only projected good mean (1+2d_p)/7 has product 1 with Z. The squared norm of Z projected to the constant and p is 5/4 (it has sum11 and Z(p)=0), so its residual norm is 87/4. If a_C>0, the mean upper 2+21/a_C now gives a_C≤5. If m=|C|, the mean physical projection implies 3m²≤2m²+21m+14e_C≤2m²+21m+70, hence m≤23.

For any fixed q, z=Z(q) belongs to {−1,0,1}. On the constant/p/q plane the good mean at p,q both +1 has projected square 31/5 and projected product (3+14z)/5 with Z; its representative is (1+2d_p+2d_q)/5. The projected square of Z is 5/4+(7z−1)²/20 using the q conditional variance 20/49 and predicted q coordinate 1/7 from constant and Z(p)=0. Cauchy for the remaining Z component therefore gives, for any group of positive size a_q consisting of sources in A_q,
~~~
2+21/a_q ≥ 31/5 + (9−(3+14z)/5)^2 / (23−5/4−(7z−1)^2/20).
~~~
The resulting three integer caps are a_q≤1,2,3 for z=−1,0,1 respectively. For r=|A_q|, all distinct group products are 2 or 9, so (31/5)r²≤2r²+21r+14e_q. In particular r≤6, and r=6 requires e_q≥2.

In fact six members require **at least three edges**. If there were precisely two, let K be their simple graph (six vertices). The residual Gram matrix after subtracting the constant/p/q projection from each field is
~~~
7(3I + adj(K) − (3/5)J_all).
~~~
If the two edges share an endpoint, place weights 3 at the common endpoint, 6 at the other two endpoints, and 7 at the three isolated vertices. Their sum is 36 and (3I+adj(K))x=21·1, contradicting positive semidefiniteness as 21−(3/5)36<0. If the edges are disjoint, put weights 3 on their four endpoints and 4 on the other two. Their sum is 20 and (3I+adj(K))x=12·1. The residual is zero. Thus the actual weighted field sum is 4(1+2d_p+2d_q). At each of the twelve neighbors t of p other than q and their triangle cap, the right side equals −4 and no field in A_q is positive there. Only one of the two weight-four isolated fields can give the −4; each such field has exactly three negative neighbors of p as it has one positive neighbor there. They cover at most six of the twelve t, contradiction.

Every size-six group must therefore have a_q≥3, forcing Z(q)=+1. The unique bad field has at most four positive neighbors at its zero site p: if k is its negative-neighbor count, its positive-neighbor count is k+2 and k≤2 by the [rank-38 native123 zero-height theorem](https://github.com/mxym/math/commit/dbd587d305ba2a3fb245cabb9432258ac5cd97d2). Hence the fourteen positive-neighbor groups have total size at most 5·14+4=74. Adding m≤23 and the single Z gives S≤98.

## Exact integer coverage on D=L24=0

Use the previously verified J≤3 (11700) and J=4,U=δ=0 (12907) bounds from the [first station split](https://github.com/mxym/math/commit/4f22206903a4f4e1ec3a904985fc66398de78f14). The other eight original chart certificates are:
~~~
J≥6                                        M≥11689    (106 rows)
J=5,U+δ≥4                                  M≥11688    (118)
J=5,U+δ=3                                  M≥12183    (117; S≤63)
J=4,U=1,δ=0                                M≥12398    (117; S≤77)
J=4,U≥2                                    M≥11688    (113)
J=4,U≥1,δ≥1                                M≥11688    (117)
J=4,U=0,δ=1                                M≥11706    (117; S≤98)
J=4,U=0,δ≥2                                M≥11689    (111).
~~~
The globally proved U+δ≥3J−12 excludes smaller J=5 sums. The bounds S≤77 and S≤63 in their indicated rows are from the actual spread-surplus argument. The 221 prices only borrow these integer caps on the appropriate physical subcase, never as unrestricted assumptions. No single-site harmonic or floating-point feasibility result is used to prove the claims here. The checker verifies the original hash-pinned source and every signed/nonnegative rational multiplier. Run python verify.py source.zip base.py receipt.json.gz with the two raw inputs used in the first station split.



Decode the supplied receipt with `base64 -d receipt.json.gz.b64 > receipt.json.gz` and use the pinned source ZIP and base verifier described in the [first spread-price reproduction](../2026-12-26-rank38-spread-price-11683/README.md). Independent cold replay passed all eight original-coordinate identities and the physical group arithmetic.
