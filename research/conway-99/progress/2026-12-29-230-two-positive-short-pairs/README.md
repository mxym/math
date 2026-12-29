# Thousands of short 230 pairs must share two actual positive vertices

Zhang, Yongxian

Fix a physical pair of vertices and consider the positive-charge genuine 230s positive at both. The half squared distance is r(v,w)=30−v·w. Only distinct fields count.

| fixed positive pair | minimum pair distance r | upper bound, every rank | upper bound, rank 38 |
|---|---:|---:|---:|
| edge | 20 | 3 | 3 |
| edge | 17 | 12 | 10 |
| nonedge | 20 | 14 | 12 |

Consequently in the two rank-38 no-127 supports of the first entrance there are **3455/3458 pairwise field-disjoint pairs** differing at r≤19 which share at least two true positive vertices. In the stronger distance split (r≤16 if sharing an edge, r≤19 if sharing a nonedge) there are at least **3050/3053** disjoint pairs. Counts are respectively without/with genuine 228. These are alternative lower bounds on physical pairs, not numbers of distinct difference axes and not additional disjoint families to add to the previous [one-common-positive result](https://github.com/mxym/math/commit/cde65769a6582a86fd5432b42aafa117dc41e280).

## Integer sums, before any finite-rank test

If m fields v_i have common positive pair p,q, put Y=Σv_i. For minimum distance d,
```
Y²=(30−d)m²+dm−2Σ_{i<j}(r_ij−d).
```
For comparison, merely projecting a single v off the constant and the centered station sum of p,q gives common mean-square contribution 44/9+(154/9)²/(D_pq²−44/9); D_pq² is 36 on an edge and 50 on a nonedge, giving 143/10 and 330/29. The following integral bounds are stronger. Let C_n(a) be the least sum of n integer squares with sum a, obtained by taking the two nearest integers to a/n.

On an edge the unique cap is negative and the positive shore is a matching ([all-rank 230 structure](../2026-12-28-230-disjoint-tricolour-bridge/isolated_stock.md)). At each end, the 12 private neighboring sites consist of eight negatives and four zeros: the vertex has nine negative neighbors including the cap. The remaining 72 vertices have total sum −7 per mother. Hence
```
Y² ≥ 3m² + 2 C12(8m) + C72(7m).
```
At d=20 this excludes m=4. At d=17 it excludes m=13 and at m=12 allows only exact distance 17. For m=11,d=17 there are at most seven total excess units Σ(r−17).

At a nonedge the two caps cannot be positive since a positive would touch both endpoints. Put c equal to minus their total value in Y, 0≤c≤2m. Every field has neighborhood sum −8 at each positive (the charge-two field equation). Consequently the 24 private neighbor sites have total −16m+2c, and the 71 remaining sites total −8m−c. Thus
```
Y² ≥ 2m² + min_c [ C2(c)+C24(16m−2c)+C71(8m+c) ].
```
With d=20 this excludes m=15; for m=13 it permits at most five excess distance units. Each upper bound follows by passing to a subset if the family were larger. These are lower bounds for Y², not assumptions that the balanced profiles occur.

## Rank-38 refinement

In the real −4 eigenspace center each field as y=v+(2/9)1; all denominators are units at 7. For completeness take the intersection of the rational eigenspace with the 7-local integer module of coordinate vectors; this saturated lattice has reduction of dimension 44. The columns d_i+(1/9)1 of K/9=(27I+J−9A)/9 belong to it, span a 38-dimensional subspace modulo 7 by the hypothesis, and are perpendicular modulo 7 to its entire reduction because their product with an eigenspace vector z is 7z_i. Quotienting this radical subspace leaves dimension six; no nondegeneracy of a chosen configuration is required. The finite Gram of y_i has diagonal 1 and off-diagonal (1−r_ij) mod 7. This is the charge-two counterpart of the [earlier double-positive rank calculation](../2026-12-21-rank38-no-ten-long-337-exchanges.md).

For 13 common-nonedge fields at minimum 20, delete an endpoint from each pair above 20. At least eight exact-20 fields remain; their matrix has diagonal 1 and off-diagonal 2, of rank at least seven. Thus this family has at most 12 members.

For 11 common-edge fields at minimum 17 there are at most seven excess units. Join the exact-17 pairs. If this graph contains a 6-clique, its finite matrix A has diagonal 1, off-diagonal 5 and rank six. Each other field must spend at least two excess units on its six comparisons to the clique: zero or one excess unit would append a vector of six 5s, or five 5s and one 4; adjoining this row/column with diagonal 1 has rank seven in all seven cases. Five outside fields would therefore spend at least ten. If no 6-clique, the equality case of Turán's theorem applies: an 11-vertex K6-free graph needs at least seven missing edges, with equality only for the complete 5-partite graph of part sizes 3,2,2,2,2. Each missing edge must then have distance exactly 18. The resulting literal eleven-row finite Gram (off-diagonal 4 within a part, 5 between) has rank above six. Both alternatives contradict the rank bound.

## Family-wide matching

Join two actual 230s if they have a common positive pair satisfying the selected distance rule. Remove the endpoints of any maximal matching, leaving U unpaired fields. At every physical pair the remaining families obey the table: otherwise that matching was not maximal. Each remaining field has exactly six unordered positive pairs. In the uniform r≤19 case, 6U≤693·3+4158·12, hence U≤8662. With the split distance rule, 6U≤693·10+4158·12, giving U≤9471. The matching has (G230−U)/2 members; insert the previously [certified 15571/15577 true 230s](https://github.com/mxym/math/commit/dcced22a75ddbec513a01529be9eb605284da6f0) and round up only after division. In particular there is no multiplication of one pair by the number of positive pairs it shares.

Replay all arithmetic and finite Gram ranks: `python3 -IB verify.py` (standard library).
