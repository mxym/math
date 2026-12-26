# Whole-graph integral grid excess and the exclusion of 124 grids

**Scope reconciliation (2026-12-26):** The pre-existing rank-independent [63-grid theorem](https://github.com/mxym/math/blob/main/research/theory-2026-12-13/conway-99/grid-bound-63/README.md) is stronger numerically. This note is retained for its alternative argument and any distinct structural statements, not as a new numerical grid bound. See [reconciliation](../2026-12-26-reconciliation-grid-bounds.md).

Zhang, Yongxian

Every SRG(99,14,1,2) has **at most 123** induced nine-site rook grids, at every rank. This does not settle existence. The proof uses an integral field on the 99 sites, not a larger local search. It also shows (without any grid-count hypothesis) that **every full triangle must meet each triple-full component grid**.

## A small field, including its parity

Let A be adjacency, G the number of grids, n the number of full lines (triangles lying on six grids). For a site x write f(x) for the number of its seven directions that are full and d(x) for the sum of 4−g over its ordinary directions, where g is the number of grids at that direction. Then the number of grids through x is half the sum of the seven g values, namely 14+f(x)−d(x)/2. In particular d is even. Put
```
s(x) = [d(x)−6+2f(x)]/2 .
```
By the [true pointwise deficits](https://github.com/mxym/math/commit/9fc62e68e6f20a692c5e65906b454f9e655f739b) we have f=0,1,2, with d≥6,4,6 respectively. Thus s is a nonnegative integer and s≥2 at any double-full point. Each actual grid Y is equitable, A1_Y=3·1_Y+1, because it has four internal neighbours per point and one neighbour from each of the 90 exterior points. Summing these exact fields gives
```
sum_Y 1_Y = 11·1 + 2f − s,
(A−3I)s = (121−G)·1 + 2(A−3I)f,
sum_x s(x) = 1089+6n−9G.
```

Use the [all-rank upper bound G≤124 and the ordinary component tariffs 41,64,90](https://github.com/mxym/math/commit/70c979a44e78e027fc7c8e37e9149a707b7a3173). For G=124 the only (isolated,paired,triple) full-matching component counts are (0,0,2), (0,1,1), (0,3,0), (1,2,0), (2,0,1), (3,1,0). This small enumeration uses n=u+2v+3w, D=924+2n−6G, 3D≥594−6n and D≥41u+64v+90w. Hence n=5 or 6 and the total s weight is respectively 3 or 9.

The odd support S of s satisfies (A+I)1_S=1 mod 2. Its closed neighbourhoods must cover the 99 points with odd multiplicity, so |S|≥7 (each neighbourhood has 15 sites). This excludes n=5. For n=6, |S| must be odd and at most 9. If it were 7, the 99 positive odd closed-neighbour multiplicities would total 105, hence their squared sum would be at most 98+7²=147 (all six spare units on one site). But (A+I)²=13I+A+2J, so the squared sum is at least 13·7+2·7²=189. Thus |S|=9, and s itself is its indicator. In particular no point is double-full: all six full triangles are vertex-disjoint.

## A full line must meet every triple-full grid

The [triple-full line inventory](https://github.com/mxym/math/commit/70c979a44e78e027fc7c8e37e9149a707b7a3173) supplies, on a component grid Q with three parallel full rows, thirty actual outside row triangles partitioning its exterior, each of which has **only its parent grid**. At a vertex x of such an outside row U, its unique partner direction in that parent grid goes through x's unique Q anchor. If F is any full triangle through x, F≠U and F must form a grid with U: the simple graph on the seven directions through x has one edge for each grid there and F has degree six. Thus F is exactly this partner direction and meets Q. A vertex-disjoint second triple-full component grid is impossible. For the more general statement in the abstract take an arbitrary full line F: if not contained in Q, apply the argument at a point of F outside Q.

At n=6 the only two cases above were two triple components and three pair components. In the two-triple case their core grids must be vertex-disjoint, since all their points lie on full rows and there is no double-full point. This contradicts the preceding fact. Only the three pairs remain.

## The ordinary third rows are themselves a grid

Let Q_i be the core grid of paired component i (i=1,2,3), with full parallel rows F_i,G_i and ordinary parallel row C_i. The [saturated third-row theorem](https://github.com/mxym/math/commit/0b0eaf58fda2dc4cfe842de866f7a82792dc702a) says each C_i is saturated, so no disjoint triangle has exactly two cross edges to it. We initially allow different C_i to overlap or coincide. Write C=Σ_i 1_Ci, with multiplicities. As functions, f=Σ_i 1_Qi−C; the actual original full lines are counted exactly once. The field equation, using the three equitable grids and G=124, yields
```
(A−3I)(1_S+2C) = 3·1 .
```
Write E_i=(A−2I)1_Ci for the indicator of the 36 exterior neighbours of C_i (a site outside cannot see two members of a triangle). Then
```
A1_S = 3·1 + 3·1_S + 2C − 2Σ_i E_i .
```
A site belonging to E_i and E_j must lie in S or the remaining triangle C_k: it is itself outside C_i,C_j, and otherwise the displayed right hand side would be negative. So |E_i∩E_j|≤9+3=12.

In contrast, the actual intersection count obtained from (A−2I)²=16I−5A+2J is
```
|E_i∩E_j|=18+16|C_i∩C_j|−5·1_Ciᵀ A 1_Cj .
```
Equality of the triangles gives 36, a singleton intersection gives 14 (the cross incidence is four, since the unique triangle caps forbid any other edge). For disjoint triangles the possibilities with 0,1,2,3 matched edges give respectively 18,13,8,3. The 12 cap excludes the first four cases in this list of six; the two-edge case is impossible by saturation. Hence every pair of the three ordinary triangles is disjoint and perfectly matched. Three such pairwise matched triangles necessarily make one actual grid Q0: for two fixed triangles, each unmatched pair already has both common neighbours in their union, so a site in the third triangle must match corresponding sites of the first two.

## Two edges cannot account for three

Q_i and Q0 have exactly their common line C_i in common. Indeed the two other rows of Q0 are C_j,C_k, both ordinary, unlike the two full rows in Q_i, so the grids differ. Two different grids on the same line use disjoint six-site components of that line's 36-neighbour graph (the true [triangle-prism correspondence](https://github.com/mxym/math/commit/bd10cd46f3ff327d945d3d133a7e6ed134d1304c)). Each vertex of F_i is outside Q0 and has its unique Q0 neighbour on C_i. In particular F_i has no edges to C_j for j≠i. Also F_i is disjoint from F_j and G_j, since there are no double-full points. Thus F_i is disjoint from Q_j and its three sites together have **three** edges into Q_j, none going to C_j.

But F_i has exactly **one** edge to each of F_j and G_j. Between two disjoint full lines, zero is forbidden by the [no-far-full-pair theorem](https://github.com/mxym/math/commit/bd10cd46f3ff327d945d3d133a7e6ed134d1304c), two by saturation, and three would put them in the same full matching component. These one-plus-one edges cannot account for three. The last G=124 case is impossible, completing the proof.

Run `python3 -I -B verify.py` for the small integer and case inventories. There is no new large computation and no floating-point or group symmetry assumption.
