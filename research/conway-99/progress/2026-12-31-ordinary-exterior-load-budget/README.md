# A nine-collision budget for the exterior of every ordinary 016

Zhang, Yongxian

This is rank-free and palette-free. It concerns the *same* fixed ordinary 016, not arbitrary groups of physical points. Write F for its sixteen support stations, X for its eight height-two stations, Y for its 64 height-one stations, and B for its eleven blind stations. For each y in Y write d_y=|N(y)∩X|; for b in B write g_b=|N(b)∩B|. Then

    sum d_y = 48, sum g_b = 10,
    sum_Y binom(d_y,2) + sum_B binom(g_b,2) = 9,
    0 <= d_y,g_b <= 3,       #{b:g_b=3} <= 1,
    #{y:d_y=3}+#{b:g_b=3} <= 2,
    sum_Y binom(d_y,2) >= 3.

In particular the combined X-repetitions of the H1 sextuples cannot be zero. The earlier [nine-split verifier](../2026-12-31-ordinary-eight-splits/README.md) already used the relaxed upper bound of nine for the Y collisions. The new restrictions here are the individual row equations, the matching lower bound of three, the two high-load cap, and its rigid double-Y equality pattern. These statements impose no exclusion of an entire spectrum.

**Fixed incidence data.** The [rank-free four-hit analysis](../2026-12-29-018-angle10-four-hit-stars/README.md) gives X independent; every x in X sees four F, six Y and four B, and every F-station is in two X-footprints (the two deficient pairs through it on its own shore). An exterior u has 2h neighbors in F, h=0,1,2. Summing its codegrees with all sixteen F-stations outside F gives 32−10h (the ordinary core is four-regular). It also gives twice the number of Y-neighbors plus four times the number of X-neighbors. Subtracting from the exterior degree 14−2h gives the B-neighbor number: 1+d_y at y, and g_b=|N(b)∩X|−2 at b. Summing from X gives the two linear totals above, in particular exactly five edges in B.

There are 2 binom(8,2)=56 common-neighbor incidences of unordered pairs in X. Sixteen are in F and none in X. Those in B total sum binom(g_b+2,2)=31+sum binom(g_b,2). This gives the nine-collision identity.

**Individual rows.** Sum all eight codegrees with X at a vertex of Y or B. Subtract the known F contribution (four or zero), the known base two at each B neighbor, and the zero at X. The result is

    sum_{y'∈Y,y'~y}d_y' + sum_{b∈B,b~y}g_b = 10−3d_y,
    sum_{y∈Y,y~b}d_y + sum_{b'∈B,b'~b}g_b' = 14−3g_b.

These imply d_y≤3 and, since every neighbor inside B has positive g, 4g_b≤14. Two g=3 vertices each see five of the eight X stations, so share at least two neighbors and cannot be adjacent. But if nonadjacent they consume six distinct B-edges, exceeding five. Thus at most one g=3. With sum g=10 this bounds the blind wedge count by six; the Y collision count is at least three.

**Two high Y stations.** Each d=3 vertex sees four B neighbors, with sum of their g at most one. At least three are isolated in B. Two such y therefore require at least four B-isolates, because any two distinct stations have at most two common neighbors. At most seven B-stations have positive degree, so the blind wedge count is at least 10−7=3. The two Y-triples use six collisions and leave at most three. Equality forces exactly four B-isolates, three degree-two vertices, four degree-one vertices; no Y has degree two and there are exactly two degree-three Y-vertices. Each of these two sees exactly three of the four isolates and a different blind leaf: if either saw all four isolates the two vertices would have at least three common neighbors. The two share exactly two isolates and are nonadjacent, so their three-element X-neighborhoods are disjoint and their F-footprints are disjoint. Their neighbors in Y all have d=0 by the individual row identity. The nonisolated blind graph must be two paths of sizes 1+4 or 2+3 **in edges**, or a triangle and two isolated edges. This proves the joint upper bound, including the case of two B-triples already excluded.

Run `python3 -IB verify.py` for an independent small-integer replay of all degree profiles, the charged pair counts and the equality graph shapes.
