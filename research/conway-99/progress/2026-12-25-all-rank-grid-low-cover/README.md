# Low-grid triangles cover every point except an all-full pencil

Zhang, Yongxian

In any SRG(99,14,1,2), a point which does not lie on a triangle with at most three grids must lie on **seven** six-grid triangles. There are at most three such exceptional points. The total number of grids is at most **146** (at most 143 without any six-grid triangle). This is a graph-wide necessary bound, not an existence decision.

Use [the seven-direction zero-sum theorem](https://github.com/mxym/math/commit/0608f1f82c71f79a09fbc94185e4e52c56e083f8). We close its last possible nontrivial zero-deficit pencil: three full directions and four four-grid ones. The latter form a four-cycle of missing direction pairs as shown there. Denote the three full labels by a,b,c. The four nonzero true integral fields q_e=7P1_Xe at the cycle edges alternate q and −q. All four corresponding opposite-corner cells have the same internal edge count e<4, since each field has square 14(4−e).

## Exact support and the three small residual squares

All q vanish at the centre and its neighbours. On an edge's own four-point cell the value of its field at a vertex of internal degree d is 2−d. The next cycle edge shares a direction and has opposite field, so d≤2; the edge two steps away has disjoint labels and the same field, so d≥1. Consequently e=2 or 3. On each missing cell q is either nonnegative or nonpositive throughout, taking ±1 exactly 8−2e times and zero elsewhere.

As in the six-cycle proof, q vanishes on every covered cell B_ij with a cycle label i: evaluate the field of a missing pair (i,k) there, using that R_j∪B_ij is an entire prism component around C_i, disjoint and unconnected to B_ik. Thus outside the four missing cells only B_ab,B_ac,B_bc can contribute. Each of those is itself the opposite four-point square of a genuine grid. Its values sum to zero because q is a neutral −4 field while the indicator of a true grid is orthogonal to that space, and all five near sites in the grid have q=0. Also |q|≤1 on these three squares: evaluating any missing-edge field gives one minus the number of neighbours in its four corners; both q and −q are represented by edges disjoint from the full directions. Between two different residual squares there are no graph edges, since they share a full direction but belong to different prisms about its triangle. Their total squared values are
```
14(4−e)−4(8−2e)=6(4−e).
```

### e=2: all twelve residual values are nonzero

Here q has square 28. It is ±1 throughout each missing cell, with the two positive and two negative cells alternating. All three residual squares have two +1 and two −1 entries apiece. If a residual site has value +1, on each positive missing cell it has zero neighbours (1−degree=+1), and on each negative missing cell it has two neighbours (1−degree=−1). The sum of its neighbours' q-values outside its own residual square is therefore −4. The analogous sum at a negative site is +4. Since Aq=−4q, its two neighbours inside the four-point square must have sum zero. This forces a stripe: the two + entries are adjacent, as are the two − entries. On one of its two direction labels the sums at the two root endpoints are therefore nonzero, opposite numbers ±2; on the other label both sums are zero.

### e=3: the seven-point shore forces adjacency

Here q is a unit field of square 14 with positive and negative shores of size seven. Both shores are independent and any two sites of one shore have exactly two common neighbours in the other. Indeed each negative site has at least four positive neighbours by Aq=−4q. Therefore the total common-witness count over positive pairs and negative witnesses is at least 7·C(4,2)=42, exactly the upper bound 2·C(7,2). Equality gives four neighbours at every site of the opposite shore, independence, and exhaustion of every common-neighbour budget. The same calculation applies with signs reversed. Thus each positive pair has exactly one common **nonneighbour** among the seven negatives as well (7−4−4+2).

The missing cells contain four positives and four negatives, leaving three of either sign on the three residual squares. No two positives may share a near root endpoint as a neighbour, since it has zero q and their two common witnesses are already negative. Each of the three residual positives has two full near endpoints as neighbours, for six incidences in total. With no repetitions, all six full endpoints are touched once. Hence there is exactly one positive in each residual square: the three pair multiplicities k_ab,k_ac,k_bc have sum two at each full direction, forcing them all to be one. The same holds for the negatives. A residual negative is adjacent to at most one of the three residual positives (only the one in its own square). If it had none it would already exhaust the common-nonneighbour witness of every positive pair in the residual triple, while a second residual negative necessarily misses at least two of the three positives. This is impossible. Hence in each square its unique + and − sites are adjacent. They have nonzero opposite near-root sums ±1 on exactly one of its direction labels, and zero sums on the other.

In either case orient each of the three pairs ab,bc,ca towards its unique direction with nonzero endpoint sums. At each full root endpoint Aq=0: the incident contributions to this equation can only come from its two residual squares. Its direction must therefore receive zero or two nonzero contributions, not one. The sum of these three even indegrees cannot be three. This contradiction closes the four-cycle pencil in every rank.

## Global charge

Write n≤21 for the number of full triangles and D for the total of 4−g(F) over ordinary triangles. At every nonexceptional point its incident ordinary deficit is even and positive, so ≥2. Distinct exceptional points each require seven full triangles, with at most one common triangle for any pair. Four exceptional points would use at least 28−6=22 distinct full triangles, impossible. Two would require at least 13. Thus if n≤12, 3D≥2·98, so D≥66; otherwise the [full-neighbourhood price](https://github.com/mxym/math/commit/2ed26f06aa13e0aee412297ae442d2d998ee7f66) still gives D≥6n. If n≤10 then 6G=924+2n−D≤878. If n≥11 the bound 6G≤924−4n≤880 applies. This gives G≤146. At n=0 the previously proved 143 bound remains valid.

Replay `python3 -I -B verify.py` using the standard library. The local proof uses all possible 014/028 support types forced here, not an assumption that a selected native inventory or a Fano field exists.
