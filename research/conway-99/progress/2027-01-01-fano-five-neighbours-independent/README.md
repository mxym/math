# Adjacent Fano axes cannot both have five four-neighbours

Zhang, Yongxian

Fix station rank 38, with no palette restrictions. In the graph on any selected set of genuine Fano axes, put an edge for absolute inner product four. The vertices of degree five form an independent set. In particular, writing F for the number of selected axes, h for the number of their edges and s₅ for the number of vertices of degree five, one has **5s₅ ≤ h** and **9h ≤ 20F**. Indeed the maximum degree is five, the edges incident to degree-five vertices are all different, and 2h≤4F+s₅. This does not assert there is no degree-five vertex.

## Two adjacent centres

Suppose f,g are adjacent degree-five vertices. Orient them to have product +4, and the other four neighbours of each to have product +4 with their own centre. There are eight distinct private neighbours: a repeated vertex would form a triangle. A cross-pair of private neighbours is weak, since otherwise it would close a four-cycle through f,g. Likewise all pairs of neighbours at either centre are weak. We use the [two possible signed five-neighbour stars](../2027-01-01-fano-five-neighbours-two-diagrams/) and the [universal triangle](../2026-12-31-fano-four-contact-triangle-free/) and [four-cycle](../2026-12-31-fano-no-four-cycle/) obstructions. In the canonical pack notation of the star result, Bsign[i,j] is the sign on arm i of its unique intersection point with arm j when their product has absolute value one. It is determined by the sign of the sites of the square of i in the square or blind trace of j. The verifier checks the sign is defined whenever required.

### Finite cover of the cross-products

The six-dimensional finite space over F₇ has square determinant and all the axes in question are isotropic. The plane spanned by f,g has Gram off-diagonal 4 and diagonal zero. Its perpendicular complement is nondegenerate of dimension four and determinant class 5, so it can be represented by diag(1,1,1,5). For the left private axes xᵢ write aᵢ=xᵢ·g, and for the right axes yⱼ write bⱼ=yⱼ·f. Subtracting the f,g projections gives, modulo seven,
- xᵢ'·xⱼ' = xᵢ·xⱼ − aᵢ − aⱼ (and likewise for y', with b);
- xᵢ·yⱼ = 4 + aᵢbⱼ/4 + xᵢ'·yⱼ'.

For every role of the shared neighbour in each of the two star types, the four residuals have Gram rank exactly three. They span a nondegenerate three-space: span four would be the whole nondegenerate ambient four-space. Thus one embedding of the left configuration suffices, by extension of isometries; the common null relation is exactly the space of linear relations. The verifier enumerates all right embeddings without quotienting and requires every cross-product to lie in {±1,±2}, which determines its real signed value uniquely. Sorting the two endpoints leaves 55 role pairs with 766 distinct role-labelled cross-product tables in total. For the opposite order transpose the cross table (do not transpose a signed contact direction within a star).

### Physical cover of the two five-square packs

Use the [two-root board generator](../2027-01-01-fano-coedge-four/) on f and g *alone*. The common four vertices are an actual square. On the 24 vertices of their union the generator exhausts 576 possible adjacency graphs. The genuine independent Fano relabellings which agree on the four shared sites, including simultaneous shore reversal, partition them into 37 disjoint orbits. A simultaneous reversal can be accompanied by simultaneous reversal of **all ten signs**; this preserves every supplied signed Gram and every relative contact test. The checker verifies orbit coverage on the actual adjacency matrices.

On each rooted copy separately the 168 shore-preserving GL(3,2) maps already send the canonical five-square pack onto all 21 possible packs. Its stabilizer realizes every one of the four allowed locations for the single blue edge, or two locations for the two-edge blue matching. Check these equalities as sets. Fix the common f,g square: for each endpoint retain the entire pack, its blue edges and which of its five squares is shared. There are 20 charts of the one-blue type and 10 of the two-blue type. We keep one labelling for each identical *pack and its actual blue edge set*. All relabellings preserving those data also preserve the positive-root sign pattern (positive on meeting squares and negative on disjoint squares); cross-product tables are regenerated for the roles in the retained labelling. The 30 choices on each endpoint are independent on every one of the 37 boards. No assumption about which shores of the two original unmarked physical axes are named positive is imposed.

For each private arm, its traces (positive, negative, blind, bright) on its own root are prescribed by its square and the unique blind pair. On the opposite root it is weak: for absolute one it meets the root in one site and has three blind sites on the same shore, prescribed by Bsign. For absolute two it meets in an edge and the blind trace is one point of each shore, with neither adjacent to any support point or each other. Try every such choice and keep agreements on all four common vertices. Within each board, impose only neighbour-count upper bounds and that any visible common neighbour of two same-sign sites is in the opposite support shore. Pairwise, use all actual four-by-four contact counts as upper bounds. For an observed blue pair intersection with points on both shores the two observed vertices must form an edge.

### Integer Gram test

Write P=(27I+J−9A)/63 and Q=I−J/99−P for the two real nonconstant projections. For each private arm use its signed field x and its support and blind indicators S,W. The observable columns on the board are 63x, 63PS=−4+9S+18W and 693QS=594S−54−198W. For two private arms with product j, the full inner products are:
- xᵢ·xⱼ=j (14 when equal);
- PSᵢ·PSⱼ = c/63, with c=70,7,−2 on equal, absolute-one and absolute-two pairs;
- QSᵢ·QSⱼ = |j|−196/99−c/63;
- xᵢ·PSⱼ=0 on equal or blue pairs; on red pairs this equals the sign on arm i of the unique shared point. The reverse entry is that sign times sign(j).

Use 24 coordinates for P and a fixed 22 of them for Q (omit 13 and 23, zero-based). Exact rational elimination verifies positive pivots and checks the scaled inverse by integer multiplication. Subtract each board inner product from the corresponding full Gram. The residual must be positive semidefinite. Conditional on a pair sign, the unary and pair filters can fix or remove candidates; do not force both directions of a red contact to have equal signs when j<0. In a larger assignment try both signs wherever they remain unknown. If more than six pair signs remain free, use just the two diagonal principal blocks and the Q constraint, and keep an unresolved node. This is a relaxation, not an exclusion. A spectral rejection **always** supplies an integer vector with strictly negative quadratic form; floating pivoting merely proposes that vector. Bound the absolute entry of the scaled matrix by 2^54 and the magnitude of each of its at most sixteen witness coordinates by 10^8; the final evaluation uses signed 128-bit arithmetic.

Search by arc consistency and then branch on each remaining row of a smallest domain. A completed assignment or a DFS budget return is an error in verification, not an exclusion. There is no optimization solver and no saved orbit or terminal ledger. Reproduce using Python's standard library and a C++17 compiler:

    python3 -IBu verify.py PATH_TO_FANO_COEDGE_FOUR

The cited five-neighbour and girth theorems are mathematical inputs (their numerical certificates are not reverified by this command).
