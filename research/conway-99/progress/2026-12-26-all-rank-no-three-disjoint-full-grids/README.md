# At most two pairwise disjoint grids carrying a parallel triple of full triangles

Zhang, Yongxian

An SRG(99,14,1,2) cannot have even **three** vertex-disjoint nine-point rook grids each carrying a full parallel class. A full triangle is one on six grids. This strengthens the [four-grid exclusion](https://github.com/mxym/math/commit/8640ea60cf54839ec0f2435c0abe2b45a6a15d1f). No hypothesis on rank or extremality is needed. This statement alone does not exclude two such disjoint grids or the 135-grid endpoint.

## Complete mother geometry

Use the [affine matching and Hamming obstruction](https://github.com/mxym/math/commit/a6eb60733ca4a46fab7235870cdb5864c64cceac). In each grid mark one class of three full parallels as its rows. Fix the coordinate plane of the first grid, and identify the other two via their actual inter-grid matching. In these coordinates the remaining matching must be an affine plane bijection. Transport each other grid's two designated (row,column) directions, with the same two exclusions as in the four-grid proof: no full-to-full matching and no simultaneous exchange of the two rook directions. Try all eight possible direction-pair types for each of the two other grids, in nondecreasing order, and every one of the 432 affine maps. Test all pairwise common-neighbour upper budgets on the 27 sites, and all necessary triangle-signature sums there. This leaves 1,507 labelled possibilities before changing base.

For each actual site its F₃³ signature has one coordinate per grid, the marked-row label of the site or of its unique neighbour in that grid. The three signatures of every actual graph triangle sum to zero, by the three-row proof in the four-grid paper. For comparison under exact relabelling, try every base choice, both orders of the other grids, and all base affine coordinate changes that restore the distinguished row and column directions. Identify the other coordinates with that base via their actual bijections. The whole reserialized structure (including the remaining affine map, not only its linear part) is minimized. There are 75 full-geometry orbits. No graph automorphism is assumed.

## True populations on the 72 outside sites

Let U be the union of the three grids. Enumerate all 9³ ordered anchor triples a=(a₀,a₁,a₂) of a possible outside site, one true named neighbour per grid. These triples are unique to a site: two sites cannot have three common neighbours. Thus their unknown populations are zero or one. As in the four-grid proof retain all triples whose three cross-grid pairs have positive unspent common-neighbour capacity, whose known neighbours respect the budget with every u∈U, and whose signature completes each anchored actual core edge.

A first exact integer-dual screen eliminates 43 whole geometries. It uses precisely the named cross-grid pair incidence equations, lifted signature-pair equations if needed, and optional n_a≤1 (with an explicit nonnegative complementary slack). All retained columns and their right-hand sides are recomputed; the result is not accepted from an external optimizer.

## True triangle and spread geometry

A marked grid yields a spread of 33 actual triangles: its three full rows and their thirty matched ordinary prism rows outside the grid. Each of the 90 outside sites has a unique anchor and belongs to exactly one such row. Indeed it lies in the near set of its anchor's marked row, whose six prisms have twelve rows, two of which are the other grid rows. A triangle belongs to this spread precisely if its three anchors are distinct and in a single marked row, counting an actual grid site as its own anchor. This characterization covers its three original rows, and a triangle intersecting the grid once has three equal anchors. Spreads for different triple-full components are disjoint: a triangle matched to one component's marked row outside its grid is far from its two siblings. Membership in another component's spread would contradict disjoint remote stocks, or would put a matched full in the same component. In particular every actual site must lie on three distinct marked spread triangles, one of each kind.

Initially use all 27 named sites plus all surviving anchor triples as possible actual vertex types, each of size at most one. Their precise set S_x of neighbours in U is known (the actual core adjacency for core x and its three anchors otherwise). Construct a superset of possible graph edges. Any edge touching U is fixed. For an outside pair x,y, they cannot be adjacent if |S_x∩S_y|>1. With one known common witness, it must complete the signature sum. Also a neighbour y of x can contribute a witness to every pair x,h with h∈S_y, and so must not exceed the corresponding residual capacity after the known core; apply in both directions.

Enumerate every possible three-site clique over these edges. Require its signature sum to vanish. For each edge of the triangle there must be no other common U-site than its named cap if that belongs to U. It cannot represent two different marked spreads. This is an overestimate of the actual triangles, not a supposition that all other cliques are real. Apply safe simultaneous pruning: for each candidate x, the retained triangles through it must offer every required core neighbour, at least fourteen possible neighbours, and a triangle in each of the three marked spreads. For each h∈U there must be enough possible outside neighbours of x that could each contribute a witness to x,h. Removing a disqualified outside site and its triangles keeps every genuine graph. A disqualified mandatory core site is impossible. Thirteen further geometries are excluded by these support tests alone.

## Joint all-site triangle ledger on the last nineteen

For each retained site introduce a nonnegative multiplicity n_x, setting n_x=1 for x∈U. For every retained distinct triple T introduce its nonnegative actual graph-triangle count q_T. The ledger imposes at **every** site x (not just a representative):
- Σ_(T containing x) q_T=7 n_x;
- for each of the three true spreads, the sum restricted to its triangles is n_x;
- for each h∈S_x, the sum over triangles containing both x and h is n_x (one cap per edge);
- at every h∈U, sum over T containing x one contribution for each other exterior vertex y∈T whose anchors include h. The entire right side is
```
   (12[x=h]+2−[h∈S_x]−|S_x∩S_h|) n_x .
```
The last row is exactly the SRG square relation after subtracting named core witnesses. It works also for a core diagonal. At each genuine site its other two points on each incident triangle partition its fourteen neighbours, proving the equation. Thus any true graph would solve the joint ledger with nonnegative columns. No arbitrary state of a graph automorphism or a symmetry of the unknown exterior is imposed.

For discovery only, linear programs can sum equivalent rows and deduplicate columns. **The verifier does not rely on this symmetry reduction.** Its prices are stored on all named physical rows. It reconstructs each surviving n_x column and q_T column, checks the integer price on each individually, and checks that the right-side price (the sum of the core population row prices) is strictly negative. Even if the discovery quotient were incomplete, these direct checks alone imply the contradictions.

Run `python3 -I -B verify.py` (Python 3.10+ standard library, integer arithmetic). The 75 geometries, every tuple and its allowable triangles are regenerated. The two text data files are base64/LZMA JSON sparse or dense integer row prices, not solver verdicts. A replay typically takes a few minutes. The theorem bounds mutually disjoint triple-full grids, not the total number of full triangles in components that may meet at vertices.
