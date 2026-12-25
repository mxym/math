# A 34-point shadow for genuine two-edge 022 axes and forbidden dense common-center quadruples

Zhang, Yongxian

**Scope clarification.** In this determinant-49 endpoint the existing [anisotropic residual-plane argument](https://github.com/mxym/math/commit/1028e5e7a0436cc2499331d116bc52a230aa6dbe) already makes the absolute-product-nine graph of all 022 axes bipartite: the four unoriented norm-one directions over F7 split as {(1,0),(0,1)} and {(2,2),(2,-2)}. Within a side the inner product is 0 or ±1 mod 7, never ±9=±2. Thus the family calculations for m≥3 have empty hypothesis on this endpoint; they do not exclude additional cases. The 34-site construction and exact two-axis formulas, including the p=12,13,14 budget, are unaffected.

Work in the [selected rank-42, no-Fano, determinant-49 endpoint with 412 genuine 333s and one extra 123](https://github.com/mxym/math/commit/ba3316cdac81b4405acae1c5889dda0530384fac). Write A for the adjacency matrix, so A²=12I−A+2·11ᵀ, A1=14·1. The proof gives an actual 34-point set for each two-edge 022, its exact intersection and edge budgets for pairs, and a strict four-axis prohibition. It does not exclude the entire 4/5 interface, the endpoint, rank 42, or the graph.

## One axis

Let q be a two-edge 022 with positive and negative shores P_q and Q_q of size 11, support Z_q, and unique blank center x. We use a set and its indicator interchangeably; e_x is the unit coordinate vector. Both shores have two matching edges. Write R_q for their eight endpoints and H_q for the 26 exterior sites of height two (height is the number of positive neighbors, also the number of negative neighbors). The other 50 nonblank exterior sites have height one. These facts follow from the [022 center theorem](https://github.com/mxym/math/commit/f3d2e6620de62cde6ff6ed63f27bf8b3c60008ea): alternatively the height sum is 102, over 76 sites of height one or two. Every support site is far (nonadjacent to x); its two common neighbors with x give 44 support-near incidences. Thus among the fourteen near sites exactly eight have height two.

The actual set J_q=R_q∪H_q has size 34; it is unchanged by reversing q. At a support site the number of neighbors in Z_q is 4+2·[v∈R_q] by Aq=−4q. On the exterior it is twice the height and is zero at x. Hence the 99-coordinate identity
```
L_q := J_q−e_x = (A−2I)Z_q/2−1,
(A+3I)L_q = 5·1+3Z_q.
```
The second equality follows by multiplying out and using |Z_q|=22. In particular
```
d_Jq(v) = 5+3[v∈Z_q]+3[v=x]+[v~x]−3[v∈J_q].
```
Within J_q the eight matched endpoints have degree 5, the eight near high sites have degree 3, and the eighteen far high sites degree 2. Therefore J_q spans exactly 50 edges. The 14 support sites outside R_q have degree 8 into J_q, x has degree 8, and the six near low and 44 far low sites have degrees 6 and 5, respectively.

## Two axes, not necessarily co-centered

For another such w with blank center y, put s=|Z_q∩Z_w|, E=Z_qᵀAZ_w (directed incidence; a shared internal edge counts twice). Since (A−2I)²=16I−5A+2·11ᵀ,
```
L_q·L_w = 77+4s−5E/4,        Z_q·L_w = E/2−s−22,
j := |J_q∩J_w| = 77+4s−5E/4 +[x∈J_w]+[y∈J_q]−[x=y],
E(J_q,J_w) = 109+3E/2−3s−3j+3([y∈Z_q]+[x∈Z_w]+[x=y])+[x~y].
```
For the last line multiply the pointwise degree identity for J_w by J_q, and apply the identity for d_Jq(y). For instance E is divisible by four for *any* two such supports, regardless of the centers or the angle.

## Exact budget on the whole remaining 4/5 interface

Suppose q,w share x and |q·w|=9. By orientation arrange q·w=9; the [3/6 and 6/3 exclusion](https://github.com/mxym/math/commit/1485f1a36ae6ace5215da1d5b07dc749c137879c) leaves four common positives and five common negatives, no opposite-sign overlaps, up to simultaneous negation. Let p=P_qᵀAP_w with this orientation. Its value is intrinsic to the unoriented pair: E=4(p+7), because P_qᵀAQ_w=Q_qᵀAP_w=p+16 and Q_qᵀAQ_w=p−4 by Aq=−4q and Aw=−4w. The overlap s is nine. Substitution gives the three exact identities
```
|J_q∩J_w| = 77−5p,     |Z_q∩J_w|=|J_q∩Z_w| = 2p−17,
E(J_q,J_w) = 21p−104.
```

For completeness p is in {12,13,14} on this *whole* interface, with no condition on either common-shore edge count or e_(q−w). The actual station d_i=3e_i−1_N(i) satisfies d_i·g=7g_i+2a for native charge-a g; write D_P for the sum of stations of P. The true neutral field D_Pq−D_Pw−4(q−w) has square 14p−130, using D_Pq·D_Pw=326−7p and D_Pq²=D_Pw²=445. For p≤9 this is negative, for p=10 it is below the positive neutral norm floor 22, and p=11 gives the missing 024. The true charge-two fields h_q=D_Pq−3q+1 and h_w each have square 38 and value 1 at x. Their product is 96−7p, so their sum has square 268−14p and value 2 at x. For p≥16 this contradicts the charge-four norm floor 46, and for p=15 it gives a charge-four square 58 with value 2: subtract d_x to obtain the absent charge-three square 37. The norm floors and missing shells are those of the [previous endpoint certificate](https://github.com/mxym/math/commit/ef5920fdc01ff1e0300caca96a7765bbc1404dfe).

| p | common J sites | J vs opposite support sites | directed J-to-J incidences |
|---|---:|---:|---:|
|12|17|7|148|
|13|12|9|169|
|14|7|11|190|

The table is necessary; none of its rows asserts realization. For p=12, for example, the 17 common J sites are exactly the disjoint contributions from intersections of the two endpoint sets, the two endpoint-vs-high sets, and the two high sets, on the actual graph.

## Any four axes pay two units of deficit

Take m **distinct unoriented** two-edge 022 axes with common center x and all pairwise absolute angles nine. No simultaneous orientation choice for the whole family is required. Let P be the sum of the above invariant p over the unordered pairs. Write j(v) for the number of J sets and z(v) for the number of support sets through v. Both vanish at x; z also vanishes on the 14 near sites. Counting single and ordered double incidences gives, over the 98 sites other than x,
```
sum_near j=8m,     sum_far j=26m,    sum_far z=22m,
sum j²=34m+77m(m−1)−10P,
sum z²=22m+9m(m−1),
sum jz=8m−17m(m−1)+4P.
```
For m=4 choose the integer h(v)=2j(v)−4 on the near sites and 2j(v)−z(v)−1 on the 84 far sites. Summing the nonnegative integer products h(h−1) gives exactly **4636−56P**. Therefore **P≤82**. In particular the graph of p=14 pairs has no K4; even five p=14 pairs plus one p=13 pair on four such axes are impossible. If five pairs achieve 14, the last must be 12. No individual 14 pair is excluded.

The same argument gives general density constraints without assuming any forbidden subgraph. Center both counts independently within the near and far populations. The variance numerators, after multiplying by 21, are X=21·sum j²−265m², Y=21·sum z²−121m² and W=21·sum jz−143m². Thus X,Y≥0 and XY≥W². One may additionally test the integral h(h−1) inequality with h=2j+u near, h=2j−z+v far, choosing the best integer offsets u,v. Among other necessary consequences the following bounds hold (no claim they are attained):
```
m        4   5   6   7   8    9   10   11   12    13    14    15
P max ≤ 82 135 200 278 369  473  589  718  859  1013  1181  1360
```

Reproduction: run `python3 -I -B verify.py` with standard Python 3.10+; no input files, LP solver, or floating-point arithmetic. The proof is conditional on the cited endpoint results, not on extrapolation from sampled supports.
