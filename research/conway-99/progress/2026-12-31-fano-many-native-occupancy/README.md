# Multiple original-native Hoffman sets limit Fano multiplicity through actual 99-vertex neighborhoods

Zhang, Yongxian

In a hypothetical SRG(99,14,1,2) of station rank 38, let J count original-native 22-cocliques and F count unoriented Fano axes. No marker is prohibited. For any J at least the indicated threshold, F is at most the number beneath it:

~~~
J ≥   2    4   5   6   7   8   9   10   11   12   13   14   15
F ≤  36   35  32  29  26  25  24   23   22   21   20   17   16
~~~

If two of the native sets meet in one point then **F≤35**. The result is hereditary: select exactly the indicated number of native labels and exactly one more than the claimed maximum of the Fano axes. The case J≥16 already forces F≤2 (the independent three-Fano theorem). These are necessary bounds, not evidence that the remaining parameter pairs exist.

**Physical data.** For each selected Fano let S be its fourteen signed root sites (forget signs) and W its fifteen blind sites. At vertex x let t count occurrences in S and w occurrences in W; let f denote the number of selected axes. Then 0≤t≤7 by the [seven-per-station theorem](../2026-12-31-fano-station-seven-cap/), 0≤w≤f−t. If J≥1, each selected native C meets every S in exactly two vertices and avoids every W, by the [pair-endpoint table](https://github.com/mxym/math/commit/e38a0bf6d864048a60842f65cbd75b606688b659) as here f≥2. Every vertex outside C has four neighbors in C; every vertex in C has none. For adjacency A,
~~~
sum t=14f,    sum w=15f,    At=2f+2t−2w,    Aw=3(f−t−w).
~~~
Indeed a root has four neighboring roots and no blind neighbor, a blind vertex has no neighbor in S or W, and each other vertex has two root and three blind neighbors. Let a,b,c,d be the unordered pairs in the four rows of the same endpoint table: absolute product one, two, four/disjoint blinds, four/five common blinds. Direct multiplication on the vertices gives
~~~
a+b+c+d=binom(f,2);
sum t²=14f+2a+4b+8c+8d; sum tw=6a+4b+4d; sum w²=15f+6a+4b+10d.
~~~

**Two actual labels.** The native pair has intersection k=1 or 8. Form its four Venn cells of sizes 55+k,22−k,22−k,k. At a vertex in cell i enumerate the 14 neighbors' cell-count vector z. A neighbor mask is disjoint from i; each native label absent at the center occurs at four neighbors. Local populations cannot exceed availability. The 14 neighbors induce seven independent edges; enforce that the 14 membership masks admit a pairing with disjoint masks on each edge. Recursive pairing tests *existence* and imposes no graph symmetry. There are 8 distinct center/neighbor-count stars for k=8, and 5 for k=1. In each actual star one may decompose its (t,w) fractionally into the corners t=0 or 7, w=0 or f−t (w=0 off the empty native mask), since the edge and station equations in this step are affine in that pair.

Write n_i for the Venn cell sizes. Equations on these corner columns count the centers in every cell, balance directed edge counts between cells, and implement At and Aw summed against each cell. In addition, the SRG identity A²+A=12I+2U, U the ones matrix, gives for every pair of cells i,h
~~~
sum_x ( z_i(x) z_h(x) + [center=i] z_h(x) ) = 2 n_i n_h +12 [i=h] n_i .
~~~
These counts depend on the actual star, not on a fictitious graph on the four classes. The global t,w sums and sum_C t=2f are included. For k=1 introduce separate nonnegative populations of each integer (cell,t,w), equate their cell totals and t,w marginals to the corner-population marginals, and add the three pair moment identities above. The corner values need not be the actual t,w: only the second population is evaluated quadratically. The two exact prices exclude (k,f)=(8,37),(1,36). No light-pair count bound is used in either price.

**Many labels with actual neighbor marginals.** Select j original-native sets. Let m(x) be the number containing x. Then sum m=22j, sum mt=2fj, and sum binom(m,2)≤8 binom(j,2) since distinct native pairs meet in one or eight. If m>0 then w=0. On a directed edge joining multiplicities m,i we have i≤j−m. At the m,t,w center one may record 14 neighbor counts z_i with sum i z_i=4(j−m). These are statements at *each* vertex. The checker even permits real nonnegative counts: the extremes of the simplex slice are supported at a single i, or at two i,b straddling 4(j−m)/14. The prescribed sum determines their weights. This includes the cases j=m and exact integral mean. Aggregate the directed m-to-i and i-to-m counts symmetrically; the two totals are equal by reversing each edge. Summing t or w times the number of neighbors of multiplicity i gives the corresponding At or Aw summed over centers of multiplicity i. Retain the three moment identities and total Fano pairs. Finally use, for the selected labels, the [common endpoint projection](https://github.com/mxym/math/commit/62953293a50c39fffe846791ce505d2693982dbe):
~~~
a+2b+4c ≤ floor(3f+(8−j)f²/(9+2j)).
~~~
The singleton-intersection graph has 2I−A positive definite for f≥3, and the corresponding s≥j/2; alternatively the theorem for the full family is stronger than its restriction. No rank is assumed of any fabricated incidence matrix.

The prices in many-prices.json attach signed integers to the equalities just described and nonnegative integers to the two upper bounds. For a physical center, its priced contribution is the constant value from its own state plus a linear functional of the neighbor counts; verify.py checks that sum at **every** extreme after multiplication by the positive denominator. It checks all four unordered-pair columns separately. Dotting each price with the prescribed right side gives a strictly negative integer, impossible with nonnegative column multiplicities. The optional named zero coefficients are not used assumptions. No step assumes J equals the number of selected labels.

**Replay.** Run `python3 -IB verify.py` (Python standard library). The two labeled prices test 26 and 314 columns. The remaining twelve thresholds regenerate every state/extreme and have minimum strict gap 42. No optimizer is needed.
