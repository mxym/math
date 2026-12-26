# Unpaired row and far-cap prices in the 180-edge budget: at most 109 physical grids

**Scope reconciliation (2026-12-26):** The pre-existing rank-independent [63-grid theorem](https://github.com/mxym/math/blob/main/research/theory-2026-12-13/conway-99/grid-bound-63/README.md) is stronger numerically. This note is retained for its alternative argument and any distinct structural statements, not as a new numerical grid bound. See [reconciliation](../2026-12-26-reconciliation-grid-bounds.md).

Zhang, Yongxian

Every hypothetical SRG(99,14,1,2) has at most **109** physical induced nine-point rook grids, at every rank. This bound counts actual grids; it is not a proof of nonexistence or of attainability. The proof charges explicit failures of the 180-edge budget even away from equality.

## What a single grid cannot spend

For each grid Q, 180 actual exterior edges have their two Q anchors adjacent. If N₁(Q), L(Q) count other grids meeting it once and along a line, the [aligned-edge theorem](https://github.com/mxym/math/commit/851de4e4bdeb212ee51e3821bff546ce80e46d09) used at least 2N₁+6L of these distinct edges. An edge claimed by a one-point grid has its cap's anchor nonadjacent to both endpoint anchors; an edge claimed by a line-sharing grid has its cap's anchor at their third collinear Q point. In the latter case the exterior triangle is literally a parallel of that shared Q line in the line-sharing grid. Define
```
δ_Q=180−2N₁(Q)−6L(Q)=198−2Σ_{x∈Q}q(x) .
```
This is **at least** the number of edges that cannot receive either type of charge: if a singleton intersection actually supplies four, the two extra edges only increase the slack over the base bookkeeping. Summing, Δ=Σ_Qδ_Q=198G−2Σ_x q(x)². We will never debit an exterior edge twice at the same Q.

## A graph triangle supplies two sorts of unspendable edges

For any triangle T write g=g(T) for its grid count, t=t(T) for the number of disjoint triangles perfectly matched to it, u=t−2g. Each grid on T gives two distinct matched triangles; different such grids intersect in just T. Thus u≥0 and counts the matched triangles not completed to a grid in which they and T are parallel. The 36 external neighbours of T have unique T anchors, 12 per centre site. A site in this set has exactly one neighbour of each of the three anchor colours within it: its own-colour neighbour caps its edge to its anchor, and the two common-neighbour quotas with the other centres each leave exactly one neighbour of that colour. This gives 36 cross-colour edges (12 for each unordered pair of colours). Each exterior site far from T has exactly two common neighbours with each vertex of T. These facts use only the SRG parameters.

* For each of the u unpaired matched triangles U and each of the g grids Q on T, U is disjoint from Q. If any site of U were in Q, and any other were exterior, that exterior site's unique Q neighbour would have to be both the site in U and its T anchor, impossible; a whole U inside Q would be one of the paired rows. Each of U's three edges has its Q anchors on T, with its cap anchor the third point of T. The only possible charge would be a shared-line grid in which T and U are parallels; that is exactly what is missing. This supplies **3gu** unspendable rooted edges.

* Exactly 3t of the 36 cross-colour edges have their actual cap among the 36. In that case the cap must have the third colour: equality of its colour with one endpoint would give that edge a second cap at their common centre. Such triangles are exactly the triangles matched to T. The other **36−3t** cross-colour edges xy have their cap r far from T: it cannot be a T-site adjacent to both x,y, which have different T anchors a,b. Such x,y also lie outside each grid Q on T. Indeed the six other sites of such a Q already have all three of their near-set neighbours within their six-site triangular prism, and every cross-colour edge of that prism has its cap there. Hence in each Q the anchors of x,y are a,b; the remote r has a unique Q anchor z in the Q prism off T. If z's own T anchor is a or b, then among the three Q anchors a,b,z there are **exactly two edges**, a path. The cap anchor z is adjacent to just one of a,b. Such xy is impossible to charge to either a singleton or a line-sharing grid. The only escape is that z's T anchor is c, the third T point. Since r and c are nonadjacent, r has only **two** neighbours anchored at c altogether; the g Q prisms are distinct and disjoint. Thus at least max(0,g−2) of the g grids give an unspendable aligned edge xy, per remote cap edge.

These charges are disjoint at fixed (Q, actual edge): its two adjacent Q anchors determine the unique line T. For that T, the first charge has its triangle cap anchored on T, whereas the second cap is far from T; and each physical named edge and actual cap is counted just once. In particular, if two of the same exterior triangle's three edges are unspendable, it is legitimate to count both as different edges but not the same one twice. We obtain
```
Δ ≥ Σ_T [3g(t−2g)+(36−3t)max(0,g−2)] .
```
The same argument immediately rules out equality at 121: at such equality all t=2g on occupied lines, and all Q budgets have no unspendable edges. Any residual g=3 or 4 gives a positive term, contradicting the necessary [absence of full lines and mean g>3](https://github.com/mxym/math/commit/851de4e4bdeb212ee51e3821bff546ce80e46d09). We now keep the full price.

## Small integer bound, including the full-line exception

For g=0,1,2,3,4,6 the per-line price is respectively
```
0, 3u, 6u, 18+6u, 24+6u, 0  (at g=6 necessarily t=12,u=0).
```
Five-grids-on-one-line is impossible by the [actual six-prism geometry](https://github.com/mxym/math/commit/bd10cd46f3ff327d945d3d133a7e6ed134d1304c). Each price is at least 12(g−2)−48·[g=6]; summing over the 231 triangles, where Σg=6G and there are n fulls, gives
```
198G−2Σ_x q(x)² ≥ 12(6G−462−4n).
```
For completeness the 99 exact integer counts q have sum 9G. Write 9G=99a+b, 0≤b<99. Their squared sum is at least (99−b)a²+b(a+1)². For the upper bound on n, if a triple-full grid exists all fulls lie on that one grid ([third-row obstruction](https://github.com/mxym/math/commit/3f4a08ce989154709c100b093d7be3548aa4659b) and [fulls meet it](https://github.com/mxym/math/commit/79510ea3bed8a2ed47446c205d0e804de5d5cce4)); even n≤6 suffices here. Otherwise full matching components are singletons and pairs, and the established [ordinary deficit tariffs](https://github.com/mxym/math/commit/70c979a44e78e027fc7c8e37e9149a707b7a3173) yield D=924+2n−6G≥41u₀+64v≥32n with u₀+2v=n. Thus 30n≤924−6G on that branch. There is no identification of these two branches.

Since G≤121 already, one need check only G=110,…,121. If G=110, the squared-sum bound gives Δ≤1,980 while the price needs 2,376−48n, forcing n≥9, but either branch gives n≤8. For every G=111,…,121 the same elementary inequalities are inconsistent as well (the upper slack decreases while the line lower bill increases with G, and the upper n does not increase). This proves **G≤109**. No floating-point test, graph search, or new numerical LP certificate is required.

Run `python3 -I -B verify.py` for an independent reconstruction of all prices over every 2g≤t≤12 and every 110≤G≤121, including the integer-square extrema.