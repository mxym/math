# A weighted missing-edge bound for the signed 333 carrier graph

Zhang, Yongxian.

Use the [physical intersection-eleven carrier graph and signed-pair construction](2026-12-22-signed333-r11-phase-price/README.md). Keep the number (m) of disjoint pairs of opposite physical carriers and the unpaired allowances from there. The number of actual edges joining two of the paired vertices is at most twice the balanced five-part Turán number (2t_5(m)) at actual rank 38, improving `binom(m,2)+t_5(m)`. At actual rank 40 the corresponding expression is (2t_3(m)). These bounds do not require terminal-six absences.

Between any two opposite pairs there are at most two actual edges, a matching. Make a multigraph D whose vertices are the opposite pairs; its edge multiplicity between two vertices is two minus the number of actual edges between the corresponding pairs. Suppose there are six vertices inducing maximum weighted degree at most one. In particular every pair-pair has at least one actual edge. The centered-dot requirement 4 determines its unique possible two-edge matching on the two pairs. For each three of the six pairs, if the three possible matchings together would contain triangles, they would contain exactly two disjoint triangles. At most one permitted edge has been removed among these three pair-pairs, since the induced missing multigraph has maximum degree one there. At least one actual carrier triangle would survive, contradicting triangle-freeness.

Consequently on these six pairs every triple of possible matchings is triangle-free. Fix an orientation of the first pair, and orient all others so their possible matching to it is crossed. A possible straight matching elsewhere would then produce triangles in its triple with the first pair. Thus all possible matchings are crossed. The oriented norm-one representatives have Gram diagonal 1 and off-diagonal −4=3; its six-dimensional determinant is nonsquare, impossible in the actual six-dimensional minus space. Therefore every induced submultigraph of D of maximum weighted degree at most one has at most five vertices. At rank 40 repeat on four vertices, using the four-dimensional determinant obstruction, so the maximum is three.

Write k=5 (rank 38) or k=3 (rank 40). Any induced n-vertex submultigraph with n>kq has a vertex of weighted degree at least 2q: if not, choose a q-coloring minimizing the total weight monochromatic. For any vertex at least one color has incident weight at most one by the pigeonhole principle, and at a minimizing coloring its own color has weight at most one. So each color class has size at most k, a contradiction. Delete one such vertex at a time with q=floor((n−1)/k); each missing edge is charged only when its first endpoint is deleted. The total missing multiplicity is at least
```
2 sum_{n=1}^m floor((n−1)/k) = 2 (binom(m,2) − t_k(m)).
```
The actual paired edge stock is therefore at most 2t_k(m).

For rank 38 at complete signed balance, the new upper bounds for T=6,8,10,12,14,16,18,20 are 6,12,20,28,38,50,64,80. In the phase-resolved bound, replace P(m) by 2t₅(m) without changing the unpaired edge allowances. The odd-shell conclusions for m=0,1,2 are unchanged. No extra interval or rank exclusion is claimed.
