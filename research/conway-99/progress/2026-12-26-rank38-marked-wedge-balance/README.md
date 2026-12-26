# A signed single-123 inventory price from counting each marked wedge at its center and at its endpoint

**Zhang, Yongxian.** In the rank-38 fourth, no-125 setting, take a true native 123 field Y with independent positive shore, and any subfamily of D' genuine unoriented 016 lines all perpendicular to Y. Count all L ordinary unoriented Fano lines, with L0 perpendicular to Y, and let j∈{0,1} indicate that the unique negative edge of Y has positive triangle cap. Then
```
120000000 D' + 21710532 L + 83289468 L0 + 13414512 j ≤ 46900592004.
```
This is a necessary condition. For example in the fourth no-125 supports with N=4 and D=384, it forces at least 41 different paid (Y,Fano) pairs when L=16. It is not the exclusion of the entire N=4 layer.

## Geometry of the exact price
Use the finite source and physical star domain of c80ed22f26d59c6873e2dae3a09c1e9e505ef9af and 52bd19e980cbc13d8e53f972a8324f7bfa10691c; the checker includes the underlying vertex, source and far-cell constructions, not the old dual. Only the counted subfamily is put in the 016 columns. Short fields of Y are unchanged, the triple and nonedge packings use upper capacities, and the degree deficits use the usage of that subfamily (the cited source inequalities are hereditary). The Fano population is the full actual Fano population. All root and far-cell assignment variables belong to the same physical colored graph and remain unchanged by omitting up to two 016 lines.

At each root p every nonneighbor q has two distinguished common neighbors z,t living on distinct matched pairs in its 14-neighbor link. Write m(pz) for the unique third point of the triangle on edge pz, and c(s)=Y_s. The old far cells list c(p), c(q), and the unordered pair of ordered colors (c(z),c(m(pz))),(c(t),c(m(pt))).

1. Classify ordered paths p-z-q with p,q nonadjacent, by their four colors (c(p),c(z),c(m(pz)),c(q)). Read them at p by rooting the far-cell at p and counting each of the two eligible middle points. Alternatively at z choose an ordered pair of neighbors p,q on different matching edges; the mate of p in this link is exactly m(pz). Thus the counts agree for *each color tuple*, not just after summation.
2. Such p,q,z,t form an induced square. In particular z,t are nonadjacent: if adjacent they would have two common neighbors p,q. Exchange the unordered diagonal color multisets; the two oriented counts of each physical diagonal agree with the two on the other side. This gives the additional per-color equalities in the checker.
3. For completeness the checker also enforces a coarser marked-wedge identity. For p,q positive, count one occurrence each time a common neighbor z and the triangle mate m(pz) are both zero. Viewed at z, this requires height 2 (two positive neighbors), with each of those positives not paired with a negative. Since positives are independent, the number of occurrences at this zero root equals 2 minus the number of its positive/negative link pairs. The two optional indicators that both common neighbors are zero cancel identically across this row. No positive-wedge lower bound is assumed.

The linear expression j is the count of negative/negative matched pairs over positive roots. Exactly the unique negative edge is eligible, and its triangle cap is unique. Nonnegative integer multipliers in verify.py apply to the upper inequalities and signed ones to exact equalities; a maximum per-column deficit, multiplied by actual population limits, controls integer rounding. The four deficits are 0,648,24,0 at scale 120000000, for 016, real stations, ordered far cells, and Fano respectively. There are only 99 stations, each with 84 distinct far cells. The final residual is checked in literal int64 arithmetic with an overflow bound; matrix entries are exact rationals with denominators dividing twelve, including the old triangle normalizations. No numerical optimizer or trusted floating optimality test is needed.

## The four-field implication
From the unique illumination theorem beaeef356f99a4137536b75961f1d0dc33c16527, at most one Y has any nonorthogonal 016 sources, and at most two are removed there; at D≥382 the positive shores are independent by 52854f42a4bfc564e40610c67821a6b4ffd790c0. For each Y let K(d,L) be the integer floor of (46900592004−120000000d−21710532L)/83289468, capped by L (a negative value is impossible). Then the number P of nonorthogonal (Y,Fano) pairs satisfies
```
P ≥ 4L − 3 K(D,L) − K(D−2,L).
```
All denominators are positive; dropping the positive j charge is safe. For D384 and L15/16/17, K(D,L)≤5 and K(D−2,L)≤8, giving P≥37/41/45. The per-Y ceilings matter. In the reference supports these pairs consume distinct nonnative true 123 targets by 3e200604b0ab026742eb9eb491d930e4e3066974 (or the later global injection). Thus at D384,L16 there must be at least 45 true123 in all, including 4 native. If no Y is illuminated use 4K(D,L), a stronger bound. This statement requires no assumption about g or the matched condition for any native 028.

Reproduce: `OPENBLAS_NUM_THREADS=1 python verify.py` (Python, NumPy/SciPy sparse algebra, Node for both finite signed source-domain constructions).
Independent cold replay regenerated both complete finite domains and all exact integral coefficients; the original full system passed. This improves the individual tariff without assuming J=0.
