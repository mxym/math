# Isolated matched rows cost outside the remote inventory: six cases and one local obstruction at 135 grids

Zhang, Yongxian

If an SRG(99,14,1,2) has 135 true nine-point grids, **at least four vertices have exactly the same no-full missing-direction shape**: take K₄ and subdivide each edge of one of its triangles once. Hence excluding this one shape, even without settling the distinct one-full shape, would suffice to lower the universal grid bound. This is a necessary condition only.

Let u,v,w count the isolated, paired, and triple components of the matching graph on full (six-grid) triangles; n=u+2v+3w. Denote ordinary deficit by d(F)=4−g(F), its total by D, and let N₂ count triangles on two grids. Write L=20u+30v+30w for the lower bound on the number of distinct remote-stock triangles (far from at least one full). Every such triangle has d≥1. We use the [true far-stock separation](https://github.com/mxym/math/commit/a6eb60733ca4a46fab7235870cdb5864c64cceac) and the [twelve-row homogeneous footprint bound](https://github.com/mxym/math/commit/2ed26f06aa13e0aee412297ae442d2d998ee7f66): the twelve triangles matched to an isolated full C are all ordinary and have total deficit at least six. Their sets for distinct isolated C are disjoint by the [closed matching-neighbourhood packing](https://github.com/mxym/math/commit/bd10cd46f3ff327d945d3d133a7e6ed134d1304c).

**None** of these twelve rows is remote from any full triangle. To see this let a row F be matched to isolated C and let H be any other full. If H meets C then F has a neighbour at their common point. If H is disjoint it cannot be far from C, cannot have exactly two cross edges, and cannot be matched to isolated C. Thus it has exactly one cross edge to C. In this case the single-crossing prism proof in the cited far-stock separation gives that **no matched row of C is far from H**. Explicitly write a for the single H-site near C. In the C-prism containing a, each row contains or neighbours a. For any other prism, every H-site is outside its nine-point grid and has a distinct anchor there. The anchor of a belongs to C, the other two anchors lie in opposite prism rows: two in one would give exactly two cross edges to full H. Both rows therefore touch H. Of course F is not far from C itself.

Consequently the isolated deficits and the remote-stock deficits can be charged separately:
```
D ≥ L + 6u,                 N₂ ≤ D − L − 3u.
```
For the second inequality assign adjusted fee d−[g=2] to every ordinary triangle. Every genuine remote-stock triangle pays at least one. The twelve-row fee of each isolated component is at least three since 2(d−[d=2])≥d for d=0,…,4. No shared fee is used.

At G=135, D=114+2n≥132, n≥9, by the [previous all-root inventory](https://github.com/mxym/math/commit/0f1a1f99dda1ef6f46730413066c0b875082aa31). In particular N₂≤D−10n≤42. Two triple components cannot have the identical nine-site support: the two parallel classes would make all six lines full, which [forces 45 distinct two-grid lines](https://github.com/mxym/math/commit/f75707a951d2bd81295f49a704276187bb6a20b6). On the w distinct marked supports the disjointness graph is triangle-free by the [strict three-disjoint-grid exclusion](https://github.com/mxym/math/commit/26694188121f4e81305ae35da771e9567884c973). Thus at least b=max(0,binom(w,2)−floor(w²/4)) pairs of supports intersect. Each such pair gives a distinct actual double-full site, since no point lies on more than two fulls. Distinctness here means one can choose one site per pair without collision, not that a pair cannot share a full triangle's support points.

Write h for the actual double-full count, so h≥b. There are 99−3n+h sites with no full line. At most k=(3D−396)/2 of all vertices can have local deficit above four, by evenness and the all-root lower bound. All h double-full sites are among these exceptions. At most 3N₂ sites are on a two-grid triangle. The number of no-full sites of deficit exactly four with no two-grid line is therefore at least
```
99 − 3n + 2b − k − 3(D−L−3u).
```
No zero- or one-grid line occurs at local deficit four. Hence all these sites have exactly four directions with g=3. The local classification cited above forces the specified single K₄-subdivision, not merely either of its two alternatives.

| n | (u,v,w) | N₂ upper | minimum no-full special sites |
|---|---|---:|---:|
|9|(0,3,1)|12|36|
|9|(1,1,2)|19|15|
|10|(0,2,2)|14|24|
|10|(1,0,3)|21|5|
|11|(0,1,3)|16|14|
|12|(0,0,4)|18|4|

These six necessary inventories replace the earlier eleven formal ones at this endpoint. Run `python3 -I -B verify.py` to reconstruct the complete integer table. No claim that any row or the remaining local shape is realizable is made.
