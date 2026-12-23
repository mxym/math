# Short charge-one fields: an explicit integral spectral certificate for long negative paths

Zhang, Yongxian.

Use the rank-free and palette-free true129 negative-forest/caterpillar theorem and its true-short-charge-one generalization. For a unit charge-one field with p positive, p+11 negative, let e denote the positive-shore edge count. Then e_N=e+2p−11 and every negative vertex has d_P=d_N+2.

For A of SRG(99,14,1,2), Q=27I−9A+J=63E_{−4} is 63 times an orthogonal projector (check A²=12I−A+2J). The vector F=9f+1 satisfies AF=−4F, since Af=−4f−2·1, and ||F||²=18(9p+44). Hence M=||F||² Q−63FFᵀ is positive semidefinite by Cauchy-Schwarz on the −4 eigenspace. This is independent of any rank modulo seven.

Choose m consecutive vertices of a negative path (m≥3); they induce a path since the whole negative shore is a forest. Put integer weight L>0 at every positive vertex, weight 1 at both ends and weight 2 at the other m−2 path vertices, zero elsewhere. The sums of the path weights, their squares and adjacent products are respectively 2m−2, 4m−6, 4m−8. The weighted number of edges to P is at least 8m−10: each end sees ≥3 positives and each interior sees ≥4, since d_P=d_N+2. The endpoints of a chosen subpath need not be leaves: additional negative and thus positive contacts only improve the inequality. The existence of the path gives e_N≥m−1, hence e≥m−2p+10.

The vector v so constructed obeys
 vᵀQv ≤ B=27(L²p+4m−6)+(Lp+2m−2)²−18[L²e+L(8m−10)+4m−8],
 and vᵀF=10Lp−8(2m−2).
The following rows plug the smallest e indicated into B, so apply for every larger e by monotonicity:
|p|m|e lower|L|B|vᵀF|upper bound vᵀMv|
|---:|---:|---:|---:|---:|---:|---:|
|9|9|1|1|40|−38|−972|
|8|7|1|1|4|−16|−7776|
|9|8|3|2|106|68|−52812|
|7|5|2|2|178|76|−21060|

Thus the path components of a true129 have at most eight vertices and any eight-point path forces e≤2. The components with degree three were already shown to be only K1,3 or the five-point star with one edge subdivided once. For a true127 the paths have at most six vertices (and the only branching component is K1,3). A five-point negative path in a true125 necessarily has e≤1, and e_N≥4 then gives e≥1, hence e=1 exactly. These are bounds, not realizability claims.

Independent integer arithmetic reproduced each displayed bound exactly. The forest and branching proof is in [the preceding rank-free short-field note](2026-12-23-true129-negative-forest.md).
