# The unique extra 123: 62 real neighborhood types, whole-stock prices, and no fourfold high footprint

Zhang, Yongxian

Assume the selected rank-42 determinant-49 face {026,228,230}, its [actual raw absences](https://github.com/mxym/math/commit/6ad3a9280a5985dbae804b68117bade9b9cf786c), no Fano, G335=G444=0, and the N=G333=412 endpoint **(M,S)=(0,1)**. There is no 22-coclique and only one extra charge-one cost-23 field s besides the 99 station fields d_i=(3I−A)e_i. This note does not treat the other endpoint or exclude the existence of a graph. Relative to s, “high” and “low” have the definitions below, not the Hoffman meanings on the M=1 endpoint.

**Results.** There are at most 189 high equitable 33-sets; if the integral [quarter-center](https://github.com/mxym/math/commit/b29f4968fe8b5b0ba306cac46c7bf71d8d316ba2) has minimum possible square 39, there are at most 122. Each high is disjoint from six positive sites and takes exactly thirteen of seventeen negative ones. **No four high marks can take the same thirteen.** The proof uses all 62 possible induced sign-graphs (up to relabeling), an exact projection calculation over 147,560 formal footprints and then a graph contradiction, not an assumption that these 62 types or footprints are realized.

## The sign neighborhood of s

The only way an extra 123 has a +2 is through a Fano (subtract its station field); a −2 gives a 22-coclique by adding the station field. An entry of absolute value at least three is either the +3 of an original station or violates the charge/norm floor. The coordinate sum is −11, so s has six +1s P, seventeen −1s Q and 76 zeros O. The [true unit-123 matching theorem](../2026-12-22-rank-free-true-unit123-matchings.md) makes P independent: its positive-edge case comes in distinct pairs of unit 123s, whereas there is only one. Then Q has a single edge yz. The adjacency equation As=−4s−2 says that each positive sees six negatives, each endpoint of yz sees three positives, and each of the fifteen other negatives sees two.

Label P by 0,…,5. The two endpoint triples of positive neighbors meet in 0 or 1 points since yz is an edge. Normalize them to 012,345 or 012,234. The other fifteen negative sites are an unordered multiset of positive pairs; a pair ij has multiplicity at most two minus its number of appearances in the endpoint triples (common-neighbor rule). Its required total valence at i is six minus the number of endpoint triples containing i. Enumerate these bounded multiplicities and quotient by all permutations of P preserving the **unordered** pair of special triples. Equal pair labels may be freely permuted. This covers exactly 14 formal types for disjoint triples and 48 for the one-point intersection. More graph conditions may remove types.

Write h(o)=|N(o)∩P|. An outside o sees h(o)+2 points of Q. Each such neighbor sees at least two positives; the sum of the common-neighbor budgets of o with the six positives is 12−h(o). Thus 2h(o)+4≤12−h(o), and **h(o)≤2**. The number of exterior positive incidences is 48. Of the 30 witnesses for pairs of positive vertices, 15+2·3=21 occur at Q. Consequently the exterior height-0/1/2 counts are exactly **37/30/9**. The number of height-two sites of given label ij is exactly the unused common-neighbor budget for that pair.

## Three possible 333 rows and the switch

For t=−1_T let j=(s·t−6)/7. This is integral since s has zero seven-residue (the norm circle is isotropic only at zero). Write x=|T∩P| and y=|T∩Q|. Then y−x=6+7j is between −6 and 17. The low, middle, high cases are j=−1,0,1; write L,H for the numbers of low, high sets.
* Low: y=x−1, 1≤x≤6.
* Middle: y=x+6, 0≤x≤3. Every selected positive needs at least four of its six Q neighbors outside T. Those 11−x outside negatives altogether see at most 2(11−x)+2 selected positives. Hence x≤4. If x=4, both edge endpoints would have all three of their positive neighbors among the four; their triples would overlap in at least two, impossible.
* High: y=x+13. A selected positive would need at least four outside Q neighbors but only 4−x remain; thus x=0, y=13.

For a reflection T↔T' across a contained triangle F, the [actual identity](../2026-12-24-rank42-333-triangle-reflection) is 1_T+1_T'=1+D_F, D_F=Σ_{v∈F}d_v. Since s·D_F=7Σ_F s+6, we obtain j(T)+j(T')=−1−Σ_F s. Thus Σ_F s=−2,−1,0,1 gives, respectively: middle/high; low/high or middle/middle; low/middle; low/low. In particular every high triangle contains Q; only the triangle of the unique negative edge can support a high/middle switch. The [per-triangle cap](../2026-12-24-rank42-333-triangle-reflection) gives at most 13 such switch pairs over the **whole graph**.

## Two genuine whole-stock prices

For any actual charge-a cost-b field g let L(a,b,i) count those with i=(s·g−2a)/7. All integers below count full physical fields. The two exact identities are
```
151H+5L+30L(0,22,−1)+38L(0,28,−1)+2L(1,29,−2)+2L(2,28,−1)
    +42L(2,36,−2)+2L(2,36,0)+24L(4,46,−1)+2L(4,50,−2)=28652,
39H+17L+20L(0,22,−1)+12L(0,28,−1)+8L(2,36,−2)
    +24L(3,39,−2)+8L(3,41,−2)+4L(4,50,−2)=9124.
```
The marked scalar has the same stationary norm as d_i, but it is **not** a site coordinate. Its 123 bins at i=−1,0,1,3 have sizes 17,76,6,1. Its only 333 bins are the three just proved and its 222 bins are empty. The checker reduces both identities over the rationals (137 columns, 128 independent equations) from the ordinary and polarized native rows of the [pinned source archive](https://github.com/mxym/math/tree/2b6a274df0a988b4701d0367b72dd661968ee9f5/research/conway-99/progress/2026-12-22-rank42-one-fano-rich). It includes the integer least norm on the three fixed sign pools and all short translations g↦g+k s+c·1. Nonnegativity gives H≤189 and 39H+17L≤9124.

For f=34·1−Σ_T 1_T/4, q=f·s=244+7(H−L)/4. Since q is an integer, q≡6 modulo 7. If ||f||²=39, the charge-four f+s has square 62+2q≥44, and the charge-two f−s has square 62−2q≥22. Equality at 22 would give a 22-coclique, absent here. Thus q∈{−8,−1,6,13} and L−H∈{144,140,136,132}. The second price then gives H≤119,120,121,122 respectively. No lower bound H>0 is inferred.

## The 23-site projection

For one of the 62 graphs let A₀ be its true 23×23 induced adjacency, and define W=27I−9A₀+J. The centered station vectors d_i+(1/9)·1 have Gram (7/9)W. The verifier proves positive definiteness and checks each integer inverse numerator identity. Let V be the four omitted Q sites of a high mark, and R=Q minus V. On the 23 sites the vector z has value 1 on P∪V and −2 on R. The products of the centered equitable mark t+(1/3)·1 with the centered stations are (7/3)z. Consequently its residual after real orthogonal projection off those stations has squared norm
```
  ρ = 22 − 7 zᵀ W^{-1} z.
```
Marks with the same V have the **same** projection onto the station span. Every formal choice in the 62×binom(17,4) possibilities satisfies ρ≤31/3; some attain the rational value 31/3. A negative ρ is simply impossible. No floating calculation is used.

Suppose four distinct marks share a footprint. Write J for the sum of their six pair intersections. The squared norm of the sum of their residuals is 16ρ−2(198−J). By the [actual distance spectrum](../2026-12-24-rank42-333-distance-stock), in cyclic order about the eight signed sectors the maximal intersections at separations 0,1,2,3,4 are 19,20,18,16,17. Below a maximum the next possible intersection in that angle is at least seven smaller. Checking the 330 multisets of four sectors, nonnegative squared norm and ρ≤31/3 require **J=117 or 118**. In particular ρ≥10. The exact 23-site calculation retains only 598 formal V across the 14 disjoint-triple types and 1,459 across the other 48 (0–60 on any one graph). Every such V contains exactly one endpoint z of the Q edge. The numbers of neighbors in V on the six positive sites are exactly three 1s and three 2s.

## Closing every fourfold exception

The thirteen selected negatives R are therefore independent. Let
```
 g = t₁+t₂+t₃+t₄ + 2s + Σ_{i∈R}d_i + 3·1.
```
This is a genuine neutral integral field. Its squared norm is 2J−212: use t_i²=33, Σ_{i<j}t_i·t_j=J, s²=23, each t_i·s=13, each t_i·D_R=−13, s·D_R=−65, and D_R²=21·13+2·13². Thus J=118 would give an absent raw 024. At J=117 the neutral 022 is necessarily a signed unit field: an entry of magnitude at least 2 would, after orienting and subtracting its station, produce charge −1 with square at most 17, absent. There are eleven plus and eleven minus sites.

The coordinates of g on P equal deg_V(p)−1. On R all are zero, and on V they are +1 except at the omitted edge endpoint z, where the field is zero. Thus among the 23 known sites the positive set U consists of three degree-two positives of s (call them D) and three ordinary omitted negatives; all eleven negative sites of g lie in O. Put k=|N(z)∩D|. The induced edge count of U is e=6−k≥3: the D sites have six incidences in V, of which k end at z; their remaining incidences land at the three ordinary U sites.

Every positive site of a neutral unit field sees four more negative than positive sites. Summing over U gives at least 24+2e incidences with the eleven negative sites. If e≥4, distributing 32 incidences over eleven sites already consumes at least 31 unordered pair witnesses inside U, but **all** such pairs have just 2·binom(6,2)−e=30−e≤26 witnesses. If e=3, at least 30 incidences already consume all 27 witnesses, while z (not a negative site of g) is adjacent to all three D and contributes three more. Both are impossible. This excludes every fourfold fiber, including all 2,057 cases not excluded by the continuous radius bound.

## Replay

* `python3 -I -B verify.py` (Python 3.10+, standard library): all 62 graph types, every 23-site exact inverse, all 147,560 footprints, 4-sector patterns and the two true-field contradictions.
* `python3 -I -B stock.py rank42-one-fano-rich.tar.gz` (with NumPy and SymPy; obtain the pinned archive linked above): the separate two exact whole-stock identities and their implications for the quarter-center.

A high need not exist; threefold fillings and the overall 412 endpoint are not excluded here.

