# Two genuine 028 fields on the last selected 35-site levels force one physical intersection board

Zhang, Yongxian

Assume the selected no-Fano rank-42 determinant-49 N333=412, E=C=212, u=34, m=1, rank(K)=7 case. The preceding [joint-kernel spectrum theorem](https://github.com/mxym/math/commit/82cc25a43cdf91f44137d7a85ebfb54aa0a62fe4) forces at least two independent true signed-unit length-28 fields supported in the same physical set S of 35 vertices. Its only two remaining internal edge/triangle levels are (117,0) and (118,1). On either level, **any two independent such transfer-kernel fields have zero inner product, their zero septads intersect in one vertex, and their signed overlap table is unique** up to negating or interchanging the two fields:
```
       -   0   +
-      5   3   6
0      4   1   2
+      5   3   6
```
This rules out the whole b=19 and b=21 layers. Of the 39 previous *necessary* arithmetic spectra, only the nine b=22, two-dimensional transfer kernel with rescaled Gram diag(4,4) remain. In particular, neither edge level is claimed impossible.

## Exact physical proof
Let the nine possible sign classes within S have sizes n_i and append the outside class O of size 64. The preceding theorem gives intersection/dot options (21,7), (22,0), (23,7), (24,0), using independent sign changes to orient positive if needed. The row/column sums are 14,7,14 and the central entry is z=0,1,2,3. Enumerate every integer table: choose the entries (-,0),(0,-),(-,-) in 0..7−z,0..7−z,0..14; the remaining entries are fixed. Keep the prescribed dot product. Quotient by field interchange and simultaneous sign reversal, and also individual sign reversal at dot zero. This yields exactly 24 orbits. No vertex or permutation of the graph is assumed to give any of these symmetries.

At a vertex choose its class r (including O) and record V_i, the numbers of its S-neighbors of each color. Zero-size classes are removed. Each such star is covered by enumerating bounded weak compositions of its degree q into S, forbidding loops. The two signed neighbor sums equal minus four times the center signs. At a signed coordinate x the count d of same-sign neighbors satisfies q≥4+2d. Since the 14 neighbors of a vertex form a perfect matching, any inner vertex has q≤7+t, t the total number of S-triangles, and the sum over S of (q−7)_+ is at most 3t. In particular d≤2. Outside, put L=490−2e, M=Σ_S q². Then Σ_O q²=2870−2e−M by the SRG square identity and M≥1572,1598 at e=117,118 by integer balancing. With 64 outside entries of sum L, testing a single q against the balanced remaining 63 gives q≤9,8 respectively. No lower bounds on q are assumed. The [rank-independent true-028 shore inequality](../2026-12-21-last-six-native28-edge/README.md) bounds the number of edges in every sign shore by 5.

Write R_i for the indicator of center class i. Graphs furnish nonnegative integer multiplicities of the enumerated stars satisfying these equations and inequalities (all sums now over the 99 stars):
* Class totals are n_i (and 64 outside), and oriented class edges agree: ΣR_i V_j=ΣR_j V_i. Edges from the outside are ΣR_O V_i=ΣR_i(14−q).
* For inner i,j, Σ(V_i V_j+R_i V_j)=2n_i n_j+12[i=j]n_i by A²+A=12I+2J. The total inner degree is 2e.
* The preceding triangle excess and four signed shore edge upper bounds are included. No independence across stars is assumed; treating multiplicities as nonnegative reals is only an outward relaxation.

For 45 of the 48 level/orbit pairs, the supplied vector y on the **original, unreduced rows** is nonnegative on the inequality rows and obeys yA≥0 on every allowed star, but yh<0 at the required RHS. A 46th orbit/level has a nonempty class with no possible star. Both of the unexcluded entries are precisely the displayed orbit. The checker verifies 24,647 star columns of strictly separated tables by integer arithmetic; minimum strict integer margin is 3. Prior ternary and quaternary possible minimum-vector Gram determinants are all strictly below 4^r, so cannot have all pair products zero in their full independent short bases; this eliminates them. Similarly the binary determinant 15 is excluded. The nine determinant-16 entries remain *necessary only*; no example is furnished.

Run `OPENBLAS_NUM_THREADS=1 python3 -I -B verify.py` with Python, NumPy and prices.json in the same directory, no solver.