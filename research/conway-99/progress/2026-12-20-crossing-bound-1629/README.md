# No two-corner uncovered roots; at least 1629 crossing triangle pairs

Research progress, 2026-12-20. Zhang, Yongxian.

In a hypothetical SRG(99,14,1,2), let n count unordered pairs of disjoint triangles joined by exactly two edges, g count 3×3 rook grids, U count uncovered squares, and V count nongrid squares covered twice by prisms. No point on exactly two U squares has zero V squares. Combining this with an improved axis charge gives **n≥1629**, at most **843** triangular prisms, and at least **210915** induced hexagons. This is independent of rank and symmetry and does not decide existence.

## No low roots

A low root x has zero incident V and exactly two incident U. The [low-root local lemma](../2026-12-20-endpoint-extra8/README.md) puts those U on a shared heavy side at x, with their other incident sides xa, xb in the triangle xab. Both sides xa and xb have exactly one U, and no side of xab has a V. Indeed a V on ab would switch at a and b to these two U, which share an entire edge instead of meeting at at most one point. For a physical triangle side write q_e=d_e+v_e, the number of U and V using it. Thus at triangle xab, q_xa=q_xb=1. This is impossible by the [moving-wing thin-cut lemma](https://github.com/mxym/math/commit/8d8ecc0c): q_e is congruent to 12 minus the prism-partner count modulo two, and when that count is odd, at most one side has q_e=1. The two uses of U and V here are on actual graph edges, with no wedge-side or multiplicity convention change.

## Axis charge

Use the red/blue marking of the [1626 argument](../2026-12-20-crossing-bound-1626.md). At a vertex with positive V degree, each V is a blue edge between its two axes. A red cell contributes at least two unmatched U corners; blue and red cells are disjoint. A marked axis is a blue-active axis on at least one red cell. With s marked axes and b the maximum matching size of the complement of the blue graph on its active axes, at least s−min(floor(s/2),b) red cells are needed: assigning each mark to one incident red cell, the doubly assigned cells form a matching in that complement. This uses an actual matching bound, not merely a bound on the number of complement edges. Let D_x=u_x−v_x be the number of unmatched U corners. For the potential vector indexed by degree,
    P=(0,168,112,91,84,76,48),
the attached integer checker proves
    sum P(degree)−112s ≥ 336(1−D_x/4)
for every possible seven-axis blue graph. Isolated axes can be discarded. The script enumerates the labeled graphs on 2 to 7 nonisolated vertices and retains maximum complement matching size for each of the 341 degree profiles. Maximum matching is implemented by splitting on whether a vertex is matched and, if so, to which complement neighbor.

On a line, write v_i,m_i for the V and U side multiplicities opposite corner i, k=sum v, M=sum m and d_i=k−v_i. The mark count s_T is the number of i for which d_i>0 and M−m_i>d_i; it counts exactly the blue-active corner axes with an unmatched red use. The previous lower bounds m_i≥max(v_j,v_l), common parity of m_i+v_i, singleton m_1+m_2≥4 after sorting v=(1,0,0), and the new prohibition on two unit q sides apply simultaneously. For each ordered-by-size v triple with k>0 and largest pair sum≤6, the script checks minimal m choices at each common parity. If after the singleton rule two or more q are one, all but at most one must increase by at least two; branch on which one can be left unchanged. There is no missed singleton choice because the two zero-V sides are interchangeable. Larger m components only increase the right side, via s_T. The exact line certificate is
    sum P(d_i) ≤ 112(s_T+k).
Each marked active axis appears in both sums exactly once, and sum k=4V. Thus w−D_V/4≤4V/3, where w counts the V-support sites and D_V sums D_x over them. With no low roots every U-support site outside V has at least four unmatched corners. Since their total is 4δ−D_V, for δ=U−V=n+9g−2079 we obtain
    y≤δ+floor(4V/3),
where y is the U-support size (which includes V support).

## Short hand proof of the same axis charge

One can alternatively avoid both finite axis tables. Retain only a mark on an axis of blue degree **one** that supports any unmatched U, and write s_1 for their number at a root. Pay p(d)=1/(d+1) on a positive-degree axis. If there are a≥3 active axes, each pays at least 1/a and every degree-one axis pays 1/2. Hence the total is at least 1+s_1(1/2−1/a). Each red cell covers at most two marks and supplies at least two unmatched U corners, so D_x≥s_1. Consequently
    sum p(d) − s_1/3 ≥ 1−D_x/4+s_1/12.
If a=2, the two active axes already form a blue edge, so no red cell covers both; D_x≥2s_1, and the same inequality still holds.

For a line use the same v_i,m_i,k,d_i as above, and now count only its degree-one marked corners. Then sum p(d_i)≤(k+s_1)/3, where zero-degree corners pay zero. For k=1 the two active corners have degree one, and both are marked: an unmarked one would give m_0+m_j≤1 for the nonzero-V side 0 and the other zero-V side j. Since m_j≥1, this yields q_0=q_j=1, already forbidden. For k=2, the doubled-side shape gives two degree-two corners, and in the split shape both degree-one corners are marked since all m_i≥1. For k=3 the only sum exceeding 1 occurs for v=(2,1,0), with charges 1/2+1/3+1/4; its degree-one corner is marked by m_j≥max(v_i,v_l). For k≥4, if a degree-one corner exists the other two degrees are at least k−1, so the total is at most 1/2+2/k≤1; otherwise every active corner pays at most 1/3. These cover all possibilities. Summation cancels the marks. In fact it gives w−D_V/4≤4V/3−(sum s_1)/12; the main endpoint arithmetic uses only the weaker bound without the last term.

## Endpoint arithmetic

Apply the [one ledger inequality](../2026-12-20-crossing-bound-1623.md) and the [covered-site mark bounds](../2026-12-20-joint-packing-1623.md):
    H_cov+12V+2U ≤ 9(2n−2772−8g);
    H_cov ≥ 13X−6T−5I,  X=99−y;
    0≤I≤T≤X, 3T+I≤2g, 3I−2 floor(I/2)≤g.
Checking the full nonnegative outer domain gives zero rows at n=1626, and just two necessary arithmetic tuples at n=1629. These are not graph constructions:

| g | V | y | X | T | I | H_cov minimum | H_cov cap |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 57 | 6 | 71 | 28 | 28 | 28 | 56 | 60 |
| 58 | 0 | 72 | 27 | 27 | 27 | 54 | 54 |

Use `python3 check.py` in this directory. The replay uses no solver or nonstandard packages. Since n+3P_prism=4158 and n is a multiple of three, exclusion of 1626 proves the lower bound 1629 and P_prism≤843. The [induced hexagon identity](../2026-12-20-crossing-bound/README.md) is 209286+n.

## A direct vertex bound and the equality profile

A blue-degree-one axis at x must have an unmatched U use. Otherwise the V corner and its opposite matched U occupy the two signs of that axis exactly once, so the two physical sides through x both have q_e=1, which is forbidden. If v_x=1, its two blue axes must therefore both receive unmatched U; one red cell cannot cover both because their common cell is blue. Thus D_x≥4. If v_x=2, every two-edge simple blue graph has a blue-degree-one axis, so D_x≥2. It follows that 1−D_x/4≤v_x/3 at every vertex of positive v_x: the inequalities for v_x=1 and v_x=2 are strict, and for v_x≥3 the left side is at most one. Equality is possible only for v_x=3 with D_x=0 and a blue triangle (the only three-edge simple blue graph whose positive degrees are all at least two). Summing gives the same charge w−D_V/4≤4V/3 without any root–line comparison. In particular the g=57,V=6 equality row would require eight V sites, each of this triangle type.

The [covered-root transfer argument](../2026-12-20-crossing-bound-1632/README.md) subsequently excludes both n=1629 rows.
