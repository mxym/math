# No four vertex-disjoint triple-full grids; universal grid upper bound 135

Zhang, Yongxian

A hypothetical SRG(99,14,1,2) cannot contain **four pairwise vertex-disjoint nine-point rook grids each having a parallel class of three full triangles**. Here a full triangle is on six grids. This theorem requires neither a rank restriction nor an assumption on the total number of grids. By the [characterization of the only 136 endpoint](https://github.com/mxym/math/commit/a6eb60733ca4a46fab7235870cdb5864c64cceac), the total number of nine-point grids in the whole graph is at most **135**. This is not nonexistence of the whole graph, or exclusion of three such disjoint grids.

## Exact labelled mother domain on 36 sites

Suppose four such grids exist, indexed 0,1,2,3. Each outside vertex sees exactly one vertex of each grid; the nine cross edges between two disjoint grids therefore give a bijection. By the cited theorem every such matching is an affine isomorphism between the two planes F₃² of true sites. A marked full-row direction cannot be sent to the other full-row direction, since matched fulls must be members of the very same three-line component. Nor can both rook directions be exchanged while the two underlying direction pairs agree: the resulting actual H(3,3) is impossible. These are the only inter-grid direction exclusions used at generation.

Fix grid 0 coordinates, full rows horizontal, ordinary (not necessarily non-full) columns vertical, and name the points of each other grid by its matching to 0. Thus the three matchings from 0 are identities. Each transported grid has an ordered pair of different directions chosen from the four affine directions, giving eight possibilities after the preceding two exclusions. These transportations need not preserve the original rook coordinates; carrying along both directions and their designations precisely accounts for this. Relabel the three other grids in nondecreasing direction-pair type (ties retain all possibilities). For every remaining pair enumerate every affine isomorphism: 9 translations, 8 choices for a nonzero first basis image and 6 choices for an independent second one, 432 before the two direction tests. A free global translation of all four coordinate spaces and a common sign preserve all directional labels; use the minimum conjugate of the matching on 1,2 under that group. No automorphism of the hypothetical graph is postulated.

A marked grid defines a true three-label function: its points have their marked-row level in F₃, and an outside point takes its unique grid-neighbour's level. **Every graph triangle has its three labels summing to zero.** For a triangle entirely within the grid this holds for rows and columns. A triangle intersecting it once has all three anchors at that same grid site. For a triangle disjoint from it, the three anchors are distinct (otherwise two adjacent sites have two caps); no marked row can receive exactly two of them, since a full triangle admits no two-edge contacts. The three row labels must be equal or all different. Apply this to all marked grids at once to obtain a signature p in F₃⁴ for each true graph site.

For each origin-containing triple of grids, test the already known common-neighbour capacity 2−adjacency on the triple, and the zero signature sums on actual core triangles using the corresponding three coordinates. For each triple of remaining inter-grid affine maps compatible with these tests, rebuild the full 36-site core U: all within-grid edges are rook edges and all inter-grid edges are precisely the given perfect matchings. Reject if a core pair has more than 2−adjacency common core neighbours or if a core triangle fails a signature sum. Distinct sites in the same grid already have their exact rook budget; it suffices to check cross-grid pairs. After the origin-triple and conjugation filters there are 3,235,492 labelled cases; 6,963 pass the 36-site tests.

## All sixty-three exterior sites and the necessary equations

An outside site has one specific anchor in each grid. Enumerate every one of the 9⁴ tuples a=(a₀,a₁,a₂,a₃), with a_j an actual site of grid j, not merely its row label. Put
```
r(x,y)=2−[xy is an edge]−|N_U(x)∩N_U(y)|
```
for the 486 pairs x,y in different grids. A tuple may only use pairs with r>0. For each named core site x require |N_U(x)∩a|≤2−[x∈a], by the common-neighbour budget with the proposed exterior site. Its signature is forced: coordinate j is the row level of a_j. If a contains a core edge xy, that exterior site must be its cap, and p(x)+p(y)+p(a)=0. Enumerate the entire permitted tuple list under these conditions.

Every core pair with positive r must occur in some allowed tuple. In addition, at every core x the neighbour signatures are paired by s↔−p(x)−s, since its fourteen neighbours form seven triangle pairs. Any presently underrepresented complementary signature must be supplied by a possible outside neighbour; total outstanding imbalances cannot exceed seven (the degree 14 less the seven core neighbours). This latter test does not reduce the count in this run. There are exactly 966 remaining labelled cores.

For exact isomorphism reduction, enumerate every choice of a base grid, every permutation of the remaining three and all affine base coordinate changes taking the base's designated directions to horizontal/vertical. Re-identify every other grid with that base using its **actual** matching. Transform the entire locations, designated directions and inter-grid bijections consistently; keep the lexicographically least reserialized tuple with the remaining direction types nondecreasing. Equality of these encodings furnishes an explicit relabelling of the complete coloured 36-site configuration, not equality of a partial invariant or numeric hash. The 966 cases yield 68 orbits.

For each representative rebuild all its admissible outside tuples independently. Let n_a≥0 count actual vertices of each tuple. For every cross-grid pair,
```
Σ_(a containing x,y) n_a = r(x,y).
```
The sum over all 81 pairs of a fixed grid pair already counts the 63 exterior sites. For two of the 68 cases also use every true neighbour symmetry row at each core x, with c_x(s) the number of its named core neighbours of signature s. For a signature s and its distinct partner t=−p(x)−s, require
```
Σ_(a containing x) ([p(a)=s]−[p(a)=t]) n_a = c_x(t)−c_x(s).
```
Fixed signatures require no row. Every constraint is necessary even if counts are only real nonnegative; no assumption of independence, no reconstruction by representative root-sites, and no integrality shortcut is used. The supplied sparse integer duals yield nonnegative prices on **every** admissible tuple and strictly negative price on the required right-hand side for every one of the 68 complete geometries. Sixty-six contradictions use only the pair inventories; two require the signature rows. Hence no such four-grid arrangement exists.

Run `python3 -I -B verify.py` with Python 3.10+ and a C++17 compiler (optionally set CXX). It compiles the full integer enumeration in a temporary directory, re-enumerates every geometry and reconstructs all tuple columns and dual products. prices.txt is lossless base64/LZMA JSON containing integer coefficients, not a trusted solver verdict. There is no network dependency or numerical solver in the checker.
