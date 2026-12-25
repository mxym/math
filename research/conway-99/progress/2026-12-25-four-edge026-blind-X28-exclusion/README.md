# All matching-e4 blind axes have X at most 27, with an exact defect budget

Author: Zhang, Yongxian.

In any Conway (99,14,1,2) graph suppose a true signed-unit 026 whose two shores are each four disjoint edges and five singletons has a blind point H (a zero of the axis that sees neither shore). Let E be its 16 matched endpoints, X its number of edges between opposite endpoint sets, and g=(3I-A)1_E+2. No rank, opposite-cap condition or root count is assumed.

**Conclusion.** A blind axis has X<=27. Thus the entire blind branch at X=28 is excluded, even for axes with three or more eligible roots. The [two-root X=28 exclusion](https://github.com/mxym/math/commit/397ef0e0e5fce9941dbfda0d4a220ed6e2514c43) has different hypotheses: the high exceptional point at X=28 with at least three roots is not excluded here.

## Physical deficit, with no relaxation

For an integer y let y^+=max(y,0) and y^-=max(-y,0), and define C=sum_v |g_v|(|g_v|-1)/2. From A²=12I-A+2J and degree 14,
the field satisfies Ag=-4g+4, sum g=22 and sum g²=428-14X. In detail (3I-A)²=21I-7A+2J, the set E induces 8+X edges; expanding the square gives the claimed norm since sum (3I-A)1_E=-176.

Total negative mass is M=(sum g²-2C-sum g)/2=203-7X-C. The ten signed singletons have t opposite endpoint neighbors and g=2-t. On either side sum t=40-X, so their combined sum g=2X-60. In the blind case all t>=2 by the [rank-free height equations](https://github.com/mxym/math/commit/8237b3a738ab4ffaad865b50aaa2fd0c44b5f790); hence their exact negative mass is 60-2X.

H has g_H=2, and all 14 vertices in N(H) are zeros. Since (Ag)_H=-4, the negative mass on N(H) is exactly four plus its positive mass. Partition the full negative mass over the ten singletons, E, N(H), and the other zeros. If Z is the full zero set, this gives the exact budget
```
 C + sum_E g^- + sum_{N(H)} g^+ + sum_{Z minus N(H)} g^- = 139 - 5X .
```
All terms are nonnegative integers and C already includes the positive double at H. This proves X<=27. At X=27 the right side is 4; hence only three units of combined cost remain after charging H. In particular C<=4. If there are three negative doubles, H is the unique positive double and all other entries off those four sites have absolute value at most one. No complete exclusion of X=27 follows.

## What a blind neighborhood actually is

The open neighborhood of H is seven disjoint matched pairs since lambda=1. Any two stations in distinct pairs share H and precisely one other vertex; that vertex is outside the closed neighborhood of H. Conversely each of the 84 vertices outside this closed neighborhood shares exactly two stations with H; these cannot be mates. This is a bijection with C(14,2)-7=84 nonmatching station pairs.

Under the bijection each shore of the signed axis is a simple graph of 13 edges on the same 14 stations. The two graphs have disjoint edge sets and neither uses a matching pair. Exactly two stations have h=1, the other twelve have h=2 by the [height theorem](https://github.com/mxym/math/commit/8237b3a738ab4ffaad865b50aaa2fd0c44b5f790). Thus on each shore the two degree-one stations are the endpoints of one path; all remaining components are cycles. Both shores' path endpoints are the *same two stations*. This normalization is necessary, not a claim that all pairs of path-and-cycle diagrams can be realized.

A further local identity retaining the station positions: write m(v) for the mate of v in N(H). For every station v the 12 remaining neighbors are the outer vertices whose labels contain v. Thus their total endpoint-field weight is exactly 2-4g_v-g_{m(v)}, from Ag=-4g+4 at v after subtracting H's contribution 2. This gives fourteen weighted incidence equations beyond the total budget.

Run `python3 -B verify.py` for exact arithmetic checks and the elementary station-pair counts; the argument identifying the physical structures is given above.
