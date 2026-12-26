# A marked ordinary seven subtype cannot fill the boundary: at least 44 other physical rays

Zhang, Yongxian

Fix an edgeless-shore native 028 w in the fourth rank-38 entry on the exact-eight +230 face. Write H_i for the number of its 71 zero sites with exactly i neighbors in each 14-point shore. Use the strict lower bound of [218 ordinary crossing rays](https://github.com/mxym/math/commit/b54f698ae386557a9a7189f62068782e0bd5301a), with both signs of w combined. Orient the mark separately at each crossing so its nonzero principal endpoint P lies in the positive shore S, and write p for the zero principal endpoint. The unique ordinary field with f.w=7 has three parameters: k=number of f-positives in S, r=number of f-positives in the negative shore T, s=number of f-negatives in S. The subtype (k,r,s)=(3,0,2) accounts for at most
[
 174-6H_0-2H_4-12H_5
]
of these physical rays. Thus at least 44+6H_0+2H_4+12H_5 ordinary crossings belong to other subtypes. This is not a lower bound on s=2, and is not a branch exclusion.

Indeed f has just two positives outside S in this subtype, namely p and an isolated x, both in the zero region Z since r=0. The two adverse negatives a,b in S themselves have precisely two f-positive neighbors. They cannot touch an f-positive in S since S is independent. Thus they both see p and x. They are nonadjacent, and p,x exhaust their two common neighbors. In particular a,b have **no common neighbor in T**. The actual square is p–a–x–b–p, with p principal and x isolated on the positive f diagonal.

Fix the orientation S, the principal site p (of height h), and the unordered pair {a,b} of its S-neighbors. This determines the other common neighbor x. There are at most h−2 choices for P amongst its h S-neighbors after removing a,b. Each such P can give at most one actual f: at the principal edge pP the two orientations of one ray use complementary signed darks (f+f'=d_p+d_P vanishes at x), and distinct rays on that same edge have disjoint dark six-cycles. A candidate with no actual preimage still contributes zero. Write omega_S(p) for the count of pairs of S-neighbors of p with no common T neighbor. The bound for this fixed orientation is therefore at most sum_p max(h−2,0) omega_S(p).

For each of the h S-neighbors of p there are four outgoing edges into T (the 028 shores are independent). At most h of their total 4h incidences land among the h T-neighbors of p because its neighborhood induces a matching. On the 14−h other T sites there are hence at least 3h incidences, and at most two on each since it is nonadjacent to p. There must be at least max(0,4h−14) doubly contacted T sites outside N(p). Each eliminates a different S-neighbor pair from omega_S(p), since the two S-neighbors already share p and cannot have two additional common points. Consequently
[
 \omega_S(p) \le {h\choose2}-\max(0,4h-14).
]
The only paying h are 3,4,5 (the global height bound is five). Each contributes respectively at most 3,8,12 to (h−2)omega_S. The same bound applies to the other signed orientation T of the fixed unoriented w. By the [height moments](https://github.com/mxym/math/commit/ec73639874a46cd8e8ea2ced66f1f0082f42f8af), sum h=140 and sum choose(h,2)=98 over 71 zeros. Summing (h−1)(h−2)/2 yields
[
 H_0+H_3+3H_4+6H_5=29.
]
Thus 2(3H_3+8H_4+12H_5)=174−6H_0−2H_4−12H_5, as claimed. All pairs and inverse tips are physical; no transitivity or native symmetry of the two shores was assumed. In particular the same subtype upper bound applies more generally whenever the same true 121 principal-ray geometry and edgeless 028 geometry are available.