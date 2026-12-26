# Six real −4 directions including a native station difference require at least 37 supporting vertices

Zhang, Yongxian

In any SRG(99,14,1,2), let W be a real subspace of the −4 eigenspace of dimension at least six that contains (3I−A)(e_p−e_q) for distinct p,q. Any vertex set S supporting W has **at least 37** vertices. This is independent of modular rank, symmetry, palette, or integrality of the other directions.

Suppose there is a support of size ≤36 and enlarge it to exactly 36. The earlier [36-site two-shore theorem](https://github.com/mxym/math/commit/0f3a4f5ac3f7859334e0a04aed6ffa8c560a2824) gives p,q nonadjacent with both common neighbors outside S, and (e,T)=(112,10) or (113,11) for the edges and triangles in S. The remaining argument is purely combinatorial.

Besides p,q, S contains all 24 exclusive neighbors, twelve in P_x at p and twelve in Q_x at q. Let R be the other ten sites. None of R is adjacent to p or q. There are exactly ten triangles in S through either anchor: in each anchor's 14-neighbor matching, the two common vertices outside S are not adjacent to each other (they already share p,q), leaving five independent edges within each exclusive shore. The two exclusive shores have 22 cross edges: a vertex of P_x needs two common neighbors with q and, over the twelve vertices, exactly two of those incidences use the outside common neighbors. Thus exactly 56 edges in S are disjoint from R, namely 24 anchor edges, 10 same-shore edges and 22 cross-shore edges.

Let J be the number of adjacencies from R to the two outside common neighbors. Each R site has two common neighbors with each anchor, so the number of R edges to each exclusive shore is 20−J. Therefore R induces e−96+2J edges and
```
Σ_{r in R} deg_S(r) = (40−2J)+2(e−96+2J) ≥2e−152.
```
We do not require the stronger prior endpoint condition J=0.

At each r the 14 neighbors form a matching of seven edges. If deg_S(r)=d and T_r is the number of all-S triangles through r, at most one neighbor per matched edge plus one per doublet can belong to S, so d≤7+T_r. None of the ten anchor triangles meets R. Thus
```
2e−152 ≤ Σ_{r in R} deg_S(r) ≤ 70+3(T−10).
```
For (112,10) this says 72≤70, and for (113,11) it says 74≤73. Both contradictions finish the proof. The very small standard-library checker replays these terminal comparisons; the cited previous result is the independently reproducible spectral parent, not a new exhaustive search.

**Selected N412 consequence.** At E=212=C, the whole 34-positive-site/two-s sector is impossible: the repeated s gives K(e_p−e_q)=−7(3I−A)(e_p−e_q); all E212 defects have rank at least six. Its 36 exceptional sites cannot contain such a range. Thus 34 positive sites can occur only on 35 exceptional sites with one s and seven real modes (the smaller sizes and the six-mode 35-site case were already excluded). The remaining 35-positive-site configurations, and the full E212 and N412 cases, are not excluded here.

Independent cold replay reproduced both final strict terminal incidence gaps, two and one respectively.
