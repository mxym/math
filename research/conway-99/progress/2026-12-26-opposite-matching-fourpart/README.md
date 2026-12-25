# Rank 38: no two opposite-matching long fives share four, and a four-part global price

Zhang, Yongxian

Work at rank 38 with genuine opposite-diagonal overlap-25 matches and good 337 endpoints, with no absence hypothesis. On each active square take as vertices the m actual matches and join a pair in the **short** graph if their same-diagonal exchange radius is at most 18. An independent five is a set with all ten pairs long. Set T4(m) to the number of pairs in four balanced parts of m. At each square the number of short edges is at least T4(m), **except if the entire collection is exactly five mutually long matches**, in which case the deficit is just one edge. This differs from the general five-part bound: the exception does not apply to larger collections containing an independent five.

Let B5 count these exceptional squares, S all active squares, E actual opposite matches, N all actual same-positive short pairs in the graph, each counted once. Then

    N ≥ 2 sum_T T4(m_T) − 2B5;
    E² ≤ 2 G226 (N + E + (5/4)B5),      B5 ≤ min(S,3G230).

Use the [five-match geometry](https://github.com/mxym/math/commit/22b0b02ddb88dd510b21ce3487a7962459f0229f) and [ten-nineteen and two true 230s](https://github.com/mxym/math/commit/4a2081c73578ea81c1c27d293061edcfe3b351a0). These provide 2S≤G226, and each physical short edge in a square's matching is counted on two genuine diagonals without reusing either same-positive pair on another square.

## A fifth extension has a real obstruction

Fix an independent five K, hence all its radii are 19. Its residuals z_i in the square-determinant five-space have Gram 19I minus the all-ones matrix and sum zero modulo the native lattice at seven. If two distinct fives shared four matches, their different fifth endpoints would therefore have equal residue. Their physical difference is a nonzero neutral native field, of squared norm 2r divisible by seven and at least 28 by the [native floor](../2026-12-24-rank38-projective26-pool.md). Yet for their six-vertex union all pairs except their mutual pair have radius 19, so W6=r−19≤−9 by the exact block bound. This forces r≤10, incompatible with a positive multiple of seven at least 14. Thus **every outsider to K has at least two short edges into K**: otherwise it would either enlarge to a forbidden long six or complete four vertices to a second long five.

If a square has no independent five, Turán gives the claimed four-part bound. Otherwise delete one independent five. It accounts for at least 2(m−5) short edges to the rest. For m≥6 this is at least T4(m)−T4(m−5); at m=10 it exceeds the difference by three, which absorbs the potential one-edge exception on the remaining five. This proves the claim by induction. For the arithmetic, write m=4q+r; T4(m)=2q(q−1)+rq for 0≤r<4. The difference 2(m−5)−T4(m)+T4(m−5) increases by three on adding four, starting at 0,1,2,2 for m=6,7,8,9. The integer bound on N follows. Using 2T4(m)≥m²/4−m, the only exception contributes 5+5/4=25/4 when m=5 and no short edge is present. Thus N+E+(5/4)B5≥sum m²/4≥E²/(4S), giving the second bound. These prices do not turn a known lower bound on N into an upper bound on E.

## Exact distance sums around one real long five

For an outsider b, write r_i for its distances to the five on the chosen diagonal. Its centered residual z satisfies z·z_i=18−r_i, hence sum r_i is congruent to 90 modulo seven, i.e. to six. The six-block floor gives sum r_i≤86. The actual 230 V_P=sum b_i−D_T−2d+1 from those five satisfies b·V_P=96−sum r_i, hence the integral charge-one field b−V_P has squared norm 2sum r_i−125. Its floor of 21 yields sum r_i≥73. The only totals therefore are **76 or 83**, with actual charge-one squared norms 27 or 41 respectively.

In the five-space the four-dimensional span of the five anchor z_i is nondegenerate. Its determinant is 6 mod 7, from any four columns of their Gram. Its orthogonal complement is a nonsquare line. If a_i=18−r_i, the squared norm of the perpendicular part of z is 18−(1/5)sum a_i² mod 7: the anchor Gram is 5I minus the all-ones matrix modulo seven, and sum a_i=0. This squared norm belongs to {0,3,5,6}. An outsider has at least two short pairs. If their total short weight sum ceil((19−r)/7) over r≤18 is exactly two, its sorted five radii must be one of

    (12,12,19,19,21), (12,12,19,20,20), (12,13,19,19,20),
    (12,14,19,19,19), (13,13,19,19,19).

Thus cost two requires a genuine 024 exchange or two distinct genuine 026 **pairs** (not necessarily two different physical lines claimed here). If both true colors are absent, every outsider contributes at least three short-weight units to the chosen five. These are necessary conditions. There is no claimed construction of an all-nineteen five.

Run `python -I verify.py` for all integer floors, the finite perpendicular norm and every sorted distance five-tuple.
