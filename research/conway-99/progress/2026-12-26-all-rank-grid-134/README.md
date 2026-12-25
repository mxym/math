# The last no-full four-three-direction root is impossible; all grids ≤134

Zhang, Yongxian

No vertex of an SRG(99,14,1,2) can have the following missing-direction graph: seven nonisolated directions forming a K₄ with the three edges of one triangle subdivided once. In particular the graph has **at most 134 induced 3×3 rook grids**. There is still no nonexistence result for the graph itself. Neither the local nor the global theorem assumes a rank, full automorphism, marked palette, or extremality.

The global deduction is the [six-inventory obstruction](https://github.com/mxym/math/commit/d483bfb3f3b95d5d682bce517ec743840377992c): at the previous 135 endpoint at least four actual vertices would have exactly this one form. Separately, the [complete no-full deficit-four shape theorem](https://github.com/mxym/math/commit/0f1a1f99dda1ef6f46730413066c0b875082aa31) leaves only its *other* shape 01 03 04 05 12 16 23 24 56 (one four-valent, two three-valent and four two-valent directions). A site on no full triangle attaining the minimum deficit four therefore sees **exactly one two-grid triangle, two three-grid triangles, and four four-grid triangles**.

## All matrices and all rooted tile fields

Use the actual root construction in the preceding shape theorem. Label the missing edges
```
01 02 03 14 15 24 26 35 36.
```
Its unsigned vertex-edge incidence kernel gives on these edges, in terms of actual free tile fields H₁,H₂,H₃, the coefficient vectors
```
(1,1,0), (-1,0,1), (0,-1,-1), (-1,0,0), (0,-1,0),
(1,0,0), (0,0,-1), (0,1,0), (0,0,1).
```
Write w_t for this coefficient or zero on a covered tile. Reconstruct G, the Gram of H divided by seven. It is integral, positive semidefinite (singular Grams allowed); each wᵀGw on a missing tile is 2,4,6,8; products on incident pairs are nonpositive and on disjoint pairs at most four. All diagonal/Cauchy possibilities give 499 labelled Grams. Every automorphism of this small *labelled template* is tried on its complete list of coefficient rows; record the Gram on the images of the three chosen unit basis rows. Taking the least full matrix leaves 124 orbits. No symmetry of the sought graph, its exterior, or its site values is assumed.

The root and its fourteen neighbours have zero field. All remaining 84 vertices belong to 21 tiles B_t of four. Reconstruct their unordered integer triples z, exactly as in the shape theorem, subject to the true four-corner existence and individual labelled near-endpoint checks. For a site z in source t its required degree to target tile p is
```
t=p:               2−w_p·z
different t,p:    [t and p disjoint]−w_p·z .
```
The four z in t sum to Gw_t; their global second moment is Σzzᵀ=7G. Every tested integer combination f with fᵀGf=2 is a true square-14 field and has seven sites of each sign, entries 0,±1, same-sign shores independent. On either shore there are exactly four neighbours on the other shore. A zero site sees zero on each or one on each, and each near-root endpoint sees one of each sign. The [short-field proof](https://github.com/mxym/math/commit/7a9dc59ec237cf6134cdeff11cf51e45901d09ff) applies. Checking the combinations with coefficients in a finite box is only a necessary condition, not a supposition that no others exist.

## Restoring the actual two- or three-direction stars

Fix direction i (its missing degree d is two or three). Its d incident missing tiles give 4d vertices partitioned by tile, bit b on i, and bit on the other near direction of the tile. Every one has exactly **one neighbour in this union with its own i-bit, and one with the opposite bit**. Indeed for the adjacent near i-endpoint the unique common neighbour is in the same-bit tiles. For the opposite endpoint (a nonedge), the adjacent i-endpoint already supplies one of the two common witnesses; the second comes from the opposite-bit tiles. Covered tiles through i cannot be used: they lie in isolated six-site prism components of the near neighbourhood of the i-triangle. Equivalently on a covered target sharing i the tile degree is zero. No other near vertex supplies a missing witness in these counts. Thus the induced star consists of a perfect matching within each of the two 2d-site bit classes and a bijection between the classes.

Generate every ordered choice of these three matchings. Check upper common-neighbour budgets on the named sites: a pair sharing a near anchor has one spent witness; for a tile site the opposite endpoint of its other direction already has one near witness, so at most one internal neighbour takes that opposite bit. These necessary filters need not detect every illegal star. For each retained star store its d-by-d Gram and the four-entry multisets of its projections on all d incident fields in each tile: these are 2 minus degree on its own tile and minus degree to each other tile. This produces 4 Gram keys / 5 projected tuples at d=2 and 52 / 522 at d=3. We retain all, projecting away the bit ordering only as a relaxation. At each full Gram enforce compatibility of all seven such stars with the *same* tile multisets, exact Σzzᵀ, and two sites of each sign at the two near endpoints together for every tested square-14 field. All completed arrays are emitted, not just a random sample or a satisfying representative. There are **171,795** tile boards in 29 Gram orbits.

## All 99 true sites

Within each board, index the 21 tiles, the seven two-point near pairs and the root. Population/degree of every type is fixed; in particular a near vertex has two neighbours in each tile containing its direction, while a tile site has precisely one neighbour in each of its two near groups. A near vertex also has the root and its own near partner. A fixed source site in any specified tile has its exact number of neighbours in every other tile. Choose that many different target slots, excluding itself, disallowing reverse zero-degree and counting every possible sum. Across all tiles impose the −4 eigen-equation on each of the three coordinates; for each short field separately also impose its two signed-neighbour totals (or both possibilities at a zero). Different target tiles or different short fields are allowed independent witnesses, so no valid graph is removed. All arithmetic in the C++ enumerator is small-integer: a source has at most 12 far neighbours, each coordinate magnitude at most four. The true-site screen leaves **4,250** boards.

## Integer edge propagation, then one named common-neighbour row

Partition the 99 sites by (parent tile/near pair/root, full triple z). For each pair of groups i,j use the integer number of their undirected edges. At distinct groups its upper bound is the minimum of n_i n_j, n_i d_i(parent j), n_j d_j(parent i). Within one group use min(binomial(n_i,2),floor(n_i d_i(parent i)/2)). A diagonal column counts twice in its endpoint equations. Disallow zero reverse degree and any edge in an independent signed shore. Include all parent degree, three eigen-equation and every tested short-field signed-neighbour row at every group. A zero far or root group has at most n_i neighbours of either sign summed across its n_i sites; use separate nonnegative integer slacks. Near groups have exactly n_i. These are necessary integer equations on the graph itself, not on a selected representative source.

The exact C++ search stores variable intervals [L,H]. In a row the attained sum must lie in the interval generated by the separate variable intervals and agree with its minimum modulo the gcd of the coefficients of the nonfixed variables. Reapply tight row bounds until stable. If needed split the deterministically chosen interval at its midpoint, and call it impossible only when both children are impossible. A feasible assignment or a node-budget stop is returned as UNRESOLVED (never pruned). Two passes at 256 and 8192 nodes leave 98 and one board, respectively. They take 177,220 visited nodes together. No floating solver, floating rejection, or trusted enumeration file is used in the replay.

On the one residual board (Gram orbit 100, board 34550), distinguish corner 3 of tile 8, in zero-based sorted tile/corner order. Form all possible twelve far neighbours S of this actual site s. Classify choices by the multiset of z-values in each tile, not by independent edge witnesses: choose the required number of distinct slots, respect reverse degree, forbidden signed pairs, eigen sum and all tested signed-neighbour budgets. This leaves exactly two choices up to permutation of the identical z-values inside a tile. This reduction is only a relabelling of otherwise unnamed equally coloured slots, not a graph automorphism; when the tile is that of s, the source slot itself is held fixed. The source also has one endpoint in each of its two near directions, represented by splitting those two near pairs 1+1. Every other site is partitioned by (parent, z, is source, is adjacent to source). For every refined class use the actual common-neighbour row
```
sum over neighbours y of x of [y adjacent to s]
      = 2 + 12 [x=s] - [x adjacent to s].
```
It follows directly from the SRG equation and is summed over the class. Every true edge belongs to exactly one column of the resulting ledger, with total 693. The two supplied integer row prices have minimum column cost −2, while their required sides are −9,863 and −7,190; both are strictly less than −1,386. Thus both possibilities are impossible. The compressed file contains only these two integer prices, not the domain or a solver verdict.

**Cold replay:** in this directory run `python3 -I -B verify.py` (Python standard library and a C++17 compiler with the GCC-style standard header). To inspect only the geometric mother and site screen, run `python3 -I -B verify.py all --domain`. No downloads or external packages are required. The proof eliminates this actual rooted shape and the entire 135-grid endpoint; it neither eliminates 134 grids nor solves Conway 99.
