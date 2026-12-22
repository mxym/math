# Eight-edge physical grids of the pure K4,4 relation

Zhang, Yongxian

Scope: a real pure three-plus-three K4,4 binary Hoffman relation,
with the derived genuine 123 marking having either zero or one
positive edge. The old-coclique reduction and geometry of W are
those of c479b72b, b5a0cc74b, and aedad873. This calculation is
only about the sixteen cross-label stations W having eight
induced edges. The other grid sizes and M52 are not treated.
All 139 signed cases are excluded. A partial replay is not a whole eight-edge verification.

## All underlying grid graphs and signs

The other two-label sets are six five-station classes VA for
the within-A pairs and six classes VB for the within-B pairs.
Each W grid cell is one actual station. Any W edge joins
unequal rows and unequal columns, all W degrees are even, and
each row and column has degree sum four. Thus a W cell has
degree at most four. Two degree-four cells would leave at most
four other active cells: if adjacent their neighbors there have
intersection at least two, and if nonadjacent at least four.
Either contradicts the strongly regular codegree. With no
degree-four cell, the eight nonzero cells form the support of a
2-regular bipartite row-column graph, C8 or two C4. These names
refer only to occupied-cell incidence, not to the actual W
edges. With one degree-four cell its other six active cells
are the 3-by-3 grid with a permutation deleted, disjoint in
rows and columns from that cell.

For these three supports the standard-library graph program
enumerates every simple graph with the correct degrees and
old-label admissible edges. It requires only the necessary
physical codegree bound within W (one for an adjacent pair,
two otherwise). Quotienting by the row and column label
permutations, and optionally exchanging the parts, gives 30,
18, and 6 representatives respectively. The positive-edge
signed census is symmetric between its two parts and uses
these 54. The independent-positive signed census fixes the
ordinary same-side negative on A, so it instead restores
21, 7, and 3 genuinely new transposed types. Thus exactly 85
independent-positive and 54 positive-edge profile tests are
necessary for the claimed scope. Both parts' label orders are
arbitrary mathematical names; no physical automorphism is
assumed.

## Necessary local profiles

A vertex's profile records all its neighbors in the 28 exterior
(two-label) classes. It also records p, its number of adjacent
old pure positives when this is variable. Fixed old negative
counts, and the positive-contact histograms, are the physical
core calculations in c479b72b/b5a0cc74b. For all eight cocliques
the number of adjacent members is zero if the vertex belongs
to it and four otherwise. Subtract the known old positive
contribution before distributing residual neighbors among the
compatible exterior label classes. For each center, choose all
possible W subset masks with the correct even size, then solve
each part's residual labeled degree equations by enumerating
all nonnegative within-part pair multiplicities. A W root's
W-neighbors are fixed by the underlying grid graph.

All degrees into W are even because its support is the binary
sum of the four A-cocliques and belongs to the adjacency
kernel modulo two. On VA and VB the total d_W is 176; on the
17 old negatives of h it is 32; within W it is 16. No positive
of h meets W. The pair witness budget is 240-8=232. Subtract
(5/2)d_W-4 at the 60 within-part two-label sites and d_W/2 at
negative and W sites from their binomial d_W witness counts.
The exact nonnegative surplus is eight: a VA/VB site of
W-degree 0 or 6, a negative of W-degree 4, or a W site with
W-degree 4 uses four units; higher permitted-even-degree
anomalies would cost at least twelve, and cannot occur. There
are exactly two of these counted exceptions. In addition an
ordinary same-side negative has d_W<=2 (for both epsilon
values). It needs six common-neighbor incidences with the
three opposite positives, at most one supplied by the old
positive edge, so at least three within-part V neighbors with
at most two contacts each; its same-part label quota is eight.

A physical link is a matching because every edge of the
strongly regular graph has exactly one cap. A chosen mask of
W neighbors cannot itself have a vertex incident to two edges,
nor contain a W pair with its entire common-neighbor budget
already exhausted within W. In the link at an exterior root,
first match any known W-W edges among its neighbors; the
remaining abstract labels must admit a perfect matching with
disjoint labels on each edge. An old pure positive neighbor
bears all four labels of its part, an old negative neighbor
bears none. This criterion gives only a necessary condition,
not a claim to have realized the remainder of the link.

## Moment normalizations

For two distinct exterior classes J,L of sizes n_J,n_L the
*doubled* common-neighbor row is

    2 sum_x d_J(x)d_L(x) + 2 E(J,L) = 4 n_J n_L.

Each adjacent endpoint contributes its one copy toward the
2E term. In particular W-V has RHS **20** and V-V has RHS
**100**. Repeated within-part V classes are independent, so
sum d_J(d_J-1) is **40**, namely 4 binom(5,2). The replay
checks these constants individually and jointly (3840 on W-V,
7080 on V-V including repeated classes). W-W moments use a
*different, undoubled* normalization: subtract the known W
witnesses and the known adjacency indicator from 2 in each
W pair, and use just its external common-neighbor count as the
left side. Keep the full W-V and VA-VB adjacency balances.
Each W station sees two old negatives. Each W station is
nonadjacent to all six old positives, so the neighbors of a
W station supply exactly six common-neighbor incidences with
each old positive triple.

For each of the 36 true neutral028 half-fields its exterior
height is at most five; a support station's same-shore degree
is at most two (the short proof and original height cap are
in the earlier pure-grid package). The local angular cost is
binom(height-1,2) at a zero and binom(same-shore degree,2) on
its support. Its total is 29-5e, with e its positive-shore
edge count, and the cap e<=5 is separately imposed. Count
positive-shore edges exactly once: a VA-VB edge at VA, and a
W-W edge at the smaller grid-class endpoint. Write positive
slack for the cap, never as a signed free variable.

The exact profile certificate is needed only to disprove an
actual allocation of nonnegative columns. There is no
assertion that a feasible relaxation would be realizable.

## Standard-library replay

Run `python rank42-K44-e8-W-graphs.py` to regenerate and
verify the underlying grid orbits, and `python verify.py` to
replay the exact rays. A strict run requires all 139 signed
outputs. For a deliberately partial audit, pass `--partial`
and optionally `--one i,e`. Every replay recomputes all
columns and checks nonnegativity of the given linear
combination using integer arithmetic, with strictly negative
value on the prescribed right side. No optimizer is used in
verification.

## Download and replay

Download [replay.tar.gz](replay.tar.gz) (352,048 bytes; SHA-256 `bb5e5563dcde5e062d9d30266127df3ebbe218e3cdf947175c583585f4177201`). From its directory:

```sh
tar -xzf replay.tar.gz
cd rank42-K44-e8-grid-exact
python3 rank42-K44-e8-W-graphs.py
python3 verify.py
```

An independent regeneration matched the grid list byte-for-byte. Exact replay of four disjoint ranges verified 44 + 44 + 32 + 19 = 139 signed cases.
