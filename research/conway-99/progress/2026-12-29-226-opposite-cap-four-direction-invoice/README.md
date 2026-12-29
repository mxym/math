# Opposite caps on the same positive pair: four exact 226 overlap layers and a square invoice

Zhang, Yongxian

The two true fields b,c have charge 2 and norm 26, and the same positive diagonal P={p,q}. Their two physical common neighbors H={h,z} are opposite-sign choices: b(h)=-1,b(z)=0 and c(h)=0,c(z)=-1. This is **not** the same-zero-cap situation. Use the [physical square and T](https://github.com/mxym/math/commit/b9af7fa5126b4bbcf41abf30900354aba349494a): each of the four edge partners is negative in both. In V_p or V_q each field uses five of the ten tips as negatives. In V_h,V_z exactly one field uses four and the other uses none. In the square-blind reservoir T the two fields use five-site sets X,X', respectively, and the remaining outside values vanish. All far negatives of a field are isolated in its negative shore. For v=p,q let a_v be the number of common negative tips in V_v; it is also the number of common zero tips, since each field uses five out of ten. Write r=|X∩X'| and s=||b-c||²/2. Then
~~~
  s+a_p+a_q+r=20,   s>=11.
~~~
Indeed 24-s shared negatives consist of four triangle partners, the a_p+a_q common negative tips and r shared far sites. The minimum eleven is the [same-positive deficit theorem](https://github.com/mxym/math/commit/1be08ee0974dc69427f60c066426701fde5429c6). Every t in X∩X' sees precisely two common zero tips in V_p and two in V_q. The two-tip labels in a zone are distinct as t varies (their two ends already share the corner), so r<=C(a_p,2),C(a_q,2). It follows that r<=3; r=1 gives s<=15, r=2 gives s<=12, and r=3 requires s=11,a_p=a_q=3. All assertions so far and all shell inverses below are rank- and palette-free.

## The corrected fields

Let R=X∩X', D_S=Σ_{x∈S}(3I-Adj)e_x, and Y=b+c-D_P. Then Y has charge two and norm 66-2s, by D_P²=50 and b·D_P=c·D_P=22. Its full coordinate description:
* p,q are -1, h,z are +1; all four square leaves are -1.
* In V_p,V_q the value is 1+b+c, hence +1 at their common zero tips. In V_h,V_z it is b+c and never positive.
* Outside the four square stars the values are -2 on R, -1 on X△X' and 0 elsewhere.

Put U=Y+D_R. It has charge 2+r and norm 66-2s+r+2r²: each t∈R has d_t·Y=7(-2)+4=-10, and R is independent. Its t sites become +1. Each t sees four Y-positive neighbors (its two common zero tips on each positive zone); its remaining ten neighbors are Y-zero, because none can be negative in either original mother and t sees no square corner or leaf. Thus the following statements apply to *genuine fields*, except where an explicitly marked raw negative double is shown.

* r=0: U=Y is a unit charge-two receipt with m=22-s positives. Two are h,z; all others lie in V_p,V_q.
* r=1: U is unit, of charge three, norm 69-2s, m=18-s positives. These are h,z,t and the still untouched common zero tips on the positive-root side. In particular s=15,14,11 on L+226 pay genuine 339,341,347 respectively.
* r=2, say R={t,u}: if s=12, a_p=a_q=3; if s=11, the two values are 3,4. In the three-tip zone the two distinct two-subsets intersect once. In the other zone they intersect at most once. Write d for the total number of shared positive-zone tip neighbors, 1 or 2. The other 2-d common neighbors of t,u are Y-zero. On projecting onto all positive-zone tips, the two sites touch 8-d distinct ones. At s=12 necessarily d=2: U is unit of charge four, norm 52, and has precisely the four independent positives h,z,t,u. At s=11 its norm is 54. For d=2 its positive shore is those four plus the one untouched positive-zone tip, a fifth independent positive; there is no double. For d=1 its positive shore consists of the four, and its only double is -2 at the other common neighbor of t,u. That site meets both t,u and at most one of h,z: it is not a common neighbor of h,z since those are p,q, blind to t,u. Thus the core is an independent four-positive set and one double joined to exactly two or three of the positives.
* r=3: the three two-subset labels on each side exhaust the three edges of a triangle of *labels*, not of physical tip edges. Each of the three common zero tips on that side sees two R sites. Each pair of R sites already shares one tip per side, its entire physical codegree. Consequently no other station sees two sites of R; in particular every Y-zero neighbor outside the common zero tips is hit just once. U is a true charge-five norm-65 field. Its five positives are exactly H∪R, an independent set, and it has sixty negatives. The charge-four field Z=-1-U therefore has norm 99+65-110=54: its five negative doubles are exactly H∪R, with 34 singles and no positives (shape 5.0 in the [454 atlas](https://github.com/mxym/math/commit/1e2247e599e947ffe0c18fabea2c8f782429dd75)). No station sees three of these five doubles. Indeed no other site sees two of the three R sites except the six common zero tips (each avoids H); a common neighbor of h,z would be p or q, avoiding R. This is a further test on the actual 454 receipt, not a claim of absence.

## Whole-graph inverses and the four-direction invoice

For r=0 or 1, at fixed U, choose h,z among its m positives in at most C(m,2) ways. They give p,q by their two common neighbors. For r=1, t is the unique remaining U-positive blind to p,q: the other positives meet one of them. For r=2,s=12 choose H within the four positives (at most 6 ways); the other two are R. At r=2,s=11,d=2 there are at most 10 pairs H among five positives, and the remaining positives blind to p,q give R. For d=1, choose R among the 2 or 3 positive neighbors of the unique negative double, at most 3 choices; H consists of the other two positives. At r=3 choose H among the five negative doubles of Z, at most 10 choices; R is the complementary triple and U=-1-Z. No candidate is counted as a realization.

In every case, the marked receipt recovers b+c=U-D_R+D_P. The private negative sites of the two original fields are partitioned into two disjoint s-sets. In a different unordered splitting an input would have half-distances to the two originals summing to s<=20; one would be at most ten. Distinct true 226s with complete positive pair P have distance at least eleven, so one agrees; the other then agrees by subtraction. Thus these are bounds on actual *global* multiplicity, not just counts on a fixed square. The known s=20 bound, where the output is a two-cap 226, is [already global](https://github.com/mxym/math/commit/42274052bbb80da291431cab142e1a459056cbeb).

On L+226 the same-positive s spectrum is contained in {11,14,15,16,17,20}. Let E_1 denote all unordered opposite-cap same-P pairs with r=1; E_2,E_3 similarly. If g(q,n) counts actual signed-unit fields, and Z_0,Z_1,Z_5 are the three disjoint norm-54 populations specified above (Z_1 includes the two possible cores), then
~~~
 E_1 <= 21 g(3,47) + 6 g(3,41) + 3 g(3,39),
 E_2 <= 10 Z_0 + 3 Z_1,
 E_3 <= 10 Z_5.
~~~
The signed-unit norms are 47,41,39; the charge-three norm-47 label is **347**. No genuine 123 or 125 absence is being assumed. A population may be restricted to the indicated positive geometry; no substitution of a native-only count is justified.

Finally let n1 be the total number of one-cap 226s on L+226. Their orientations on one square are the two diagonals times the two choices of their zero cap. Within an orientation the five-site T-sets are pairwise disjoint by the [common-zero-cap theorem](https://github.com/mxym/math/commit/b157f7f8a6e054651eb0e27f3fa3a31840676f86). At actual square/site slots (square,t∈T) count the multiplicity of all these five-sets. There are at most 19·2079=39501 slots on squares bearing such fields. If F(B,I) denotes min Σ C(x_j,2) over B nonnegative integer entries with sum I (balanced occupancies), counting a pair once per shared site gives
~~~
 F(39501,5 n1) <= E_1+2E_2+3E_3 + (1/2) Σ_(U,e,eligible port) k .
~~~
Indeed intersections across the two zero-cap types on one diagonal give the first three terms. Intersections on opposite diagonals give the final term by the [signed port injection](https://github.com/mxym/math/commit/66d229af20fb925871934cac2430541518a758a9), including its two different reflected receipts per source and the *actual* k=L-8+deg_minus(U,q)+deg_minus(D_e-U,z) at that port. No other kind of pair remains; the same pair of real fields never belongs to two squares. This is a genuine joint price, not a count of mutually disjoint field pairs, and not on its own an exclusion of L+226.

Run python3 -IB verify.py to reproduce all arithmetic and label-intersection coverage.
