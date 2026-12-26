# Six true −4 modes including a station difference on 36 vertices: a unique outside-neighbor pattern and only two edge/triangle pairs

Zhang, Yongxian

This is an all-rank theorem on SRG(99,14,1,2), without symmetry or a palette. Suppose a 36-vertex set S supports a real six-dimensional space of true −4 eigenvectors that contains d_p−d_q for two different vertices p,q, where d_i=(3I−A)e_i. Then p,q are nonadjacent and have exactly **two** common neighbors outside S. Moreover, if e,T count the edges and triangles of S,
```
(e,T)=(112,10)  or  (113,11).
```
Inside the 26-point station-difference support there are exactly ten triangles, five at each anchor, so at most one other internal triangle exists. If R denotes the ten remaining sites in S, each has two neighbors in the p-exclusive set P, two in the q-exclusive set Q, and no neighbor among the two outside common neighbors. R induces respectively 16 or 17 edges. This theorem constrains, but does not itself contradict, a 36-site native defect or solve the Conway problem.

## Complete both-shore domain

Repeat the [true native-pair support theorem](https://github.com/mxym/math/commit/0b8776526dbc2dcd99cb02db0c7647b98f14d489) at n=36,k=6. The 26 points p,q and the two sets of 12 exclusive neighbors belong to S; (A+4I)(e_p−e_q) is an additional genuine +3 mode on this same set. Let ℓ be the number of common neighbors outside S and a=A_pq. Then 0≤ℓ≤2−a and each anchor has degree 14−ℓ in S. Use the exact published two-shore Perron, moment, marked-neighborhood and centred walk algorithms, retaining ALL surviving tuples (e,T,M,c,r). The preliminary (e,M) domain has 2,615 rows, the marked triangle prefixes 4,414, the coupled two-shore fourth-moment rows 13,356, the prior two-outer-neighbor wedge 3,680 and the coupled walks 122. At ℓ=0,1,2 this last count is 0,28,94. Nothing is assumed about the missing adjacency parameter at this stage.

## The generalized remote wedge

Let C be the 2−a common neighbors, h=|C∩S|=2−a−ℓ. Define H=S∩({p,q}∪P∪Q∪C) and R=S\H, of size r=10−h. When a=0 the two common neighbors cannot be adjacent (they already share p and q). In the matching on N(p), each common neighbor is paired to a distinct P member, leaving five P-edges, and likewise five Q-edges. Each P member has two common neighbors with q; summing over P gives 22 P–Q edges after deducting the two incidences with C. Thus the 26 forced points make 56 edges and 10 triangles. Any triangle there contains an internal P-edge or Q-edge whose unique ambient common neighbor is already its anchor; so there are no others. Each common neighbor added to H contributes exactly four edges (both anchors, one P and one Q) and at least two **new** triangles.

When a=1 the sole common neighbor is matched to q in N(p) and to p in N(q), so it misses P and Q. Each exclusive set is internally a six-edge matching; each P member already shares p with q so has exactly one Q neighbor, giving a perfect matching between P and Q. The base therefore makes 49 edges and 12 triangles. The common neighbor if added has two edges and closes the anchor triangle. In summary H has edge count E_H=56+4h or 49+2h respectively, and at least T_H=10+2h or 12+h triangles.

For R count J_i and J_o incidences with C∩S and C\S. Every R point is nonadjacent to both anchors. Its two common neighbors with p lie in P or C; its two with q lie in Q or C. Therefore both the R–P and the R–Q edge counts equal b=2r−J_i−J_o, and R has v=e−E_H−2b−J_i internal edges. For T(n,s) the balanced-integer lower bound for sum binom(d,2) at degree sum s, common-neighbor incidence on unordered R pairs gives
```
T(r,2v)+2T(12,b)+T(h,J_i) ≤ r(r−1)−2v + 3(T−T_H).
```
The left counts intermediate vertices of R, P, Q and C∩S. Each R nonedge gives at most two common neighbors; each R edge counted in S belongs to a triangle other than the forced T_H and each such triangle contributes at most three edge witnesses. Upper bounds J_i≤rh, J_o≤rℓ and nonnegativity cover all actual choices. The checker retains every integer choice, not just extremizers.

The remaining 28 tuples at ℓ=1 admit no choice for either a=0 or 1. Only ℓ=2,a=0 remains, and each of its 94 numerical tuples requires exactly J_i=J_o=0, b=20, v=e−96. Consequently every one of the ten remote points sees two neighbors **on each** exclusive side. The edge/triangle pairs are precisely the stated two possibilities as necessary conditions, not constructions.

Run `python3 -I -B verify.py PATH_TO_NATIVE_PAIR` against the previously published native-pair verifier. Standard-library exact arithmetic throughout.

Independent cold replay reproduced 2,615 / 4,414 / 13,356 / 3,680 / 122 and all 94 remaining cases, with exactly the two stated edge/triangle pairs.
