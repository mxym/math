# Three or four sparse squares sharing the same ten-site fibre

Zhang, Yongxian · 2026-12-20

A sparse square here means an induced four-cycle v0,v1,v2,v3 at which at most one opposite pair of its four edge hats is joined. The two relevant possible edges are h0–h2 and h1–h3; write k for their number. No symmetry or rank hypothesis is used in the following count.

At a vertex x its fourteen neighbours split as seven mate pairs. Select two different pairs a+,a− and b+,b−. For s,t∈{+,−}, the nonadjacent a_s,b_t have, besides x, precisely one more common neighbour y_st. The four y_st are distinct, since any far vertex has precisely two neighbours in N(x) and these cannot be mates. There are thus four rooted, induced squares (x,a_s,y_st,b_t). On these four y vertices call horizontal and vertical links **sides**; diagonals are not included in e, the number of present sides. For each rooted square k equals the number of present sides incident to y_st. For example the hat of a_s–y_st is joined to b_−t (the hat of b_t–x) if and only if it is y_s,−t, the only other possible common neighbour of a_s,b_−t besides x. The other direction is identical.

The rooted cell's core of nine sites has 4+2+8 fixed edges before counting the four y sites internally. A cell with three present sides is impossible: a diagonal would supply a second common neighbour to a side edge already capped by its common parent, so absence of the fourth side would leave exactly seventeen edges. See the [nine-point density gap](2026-12-20-density-nine-seventeen-impossible.md) and its [four-bit cell application](2026-12-20-root-factor-binary-word.md). A four-side cell is exactly a 3×3 rook grid through x, and every such grid through x gives a single two-mate-pair cell. Therefore every cell except an actual grid has at most two sides. Among its four squares at most one has k=2 (exactly when two sides meet). At least three sparse squares occur together. For all four, X_x is the **same ten vertices**, the five mate pairs other than a and b. In any hypothetical graph there are 99·21=2079 rooted cells and 9g full cells, where g is the count of physical grids as vertex sets.

Write N2 for the number of unrooted squares with k=2 and n for the number of two-cross edges between pairs of disjoint triangles in the sense of the [crossing count](2026-12-20-crossing-bound-1629/README.md): more precisely, n counts unordered **pairs of disjoint triangles having exactly two edges between them**, not cross edges themselves. The [universal square lemma](2026-12-20-rank38-universal-four-cycle-shell.md) gives n=Σ_squares(2−k). There are 2079 unrooted squares, each having four rooted appearances. Thus
```
Σ_cells e = ½ Σ_cells Σ_y k(y) = 2 Σ_squares k = 8316−2n.
```
In each nonfull cell the count of y with k=2 is at most e/2. The 9g full cells have e=4 and four such y each, so
```
4(N2−9g) ≤ (8316−2n−36g)/2,
N2 ≤ floor((4158−n+18g)/4).
```
With n≥1629 and the earlier [g≤64 proof](https://github.com/mxym/math/commit/b0aab90e4c405de4cf50f34201ca465a470cd9f8), this gives N2≤920, hence at least 1159 sparse squares and a vertex on at least 47. Using instead the [published g≤63 proof](../../theory-2026-12-13/conway-99/grid-bound-63/README.md), there are at least 1164 sparse squares, a vertex on at least 48, and 2079−9g≥1512 nonfull rooted cells each carrying a shared-ten triple. The multiplicities count actual squares/cells, not isomorphism classes. They do not imply that an individual sparse square has any cyclic symmetry or excludes rank 38.
