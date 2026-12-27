# Every single-opposition angular-one 016 pair pays a distinct loose 125

Zhang, Yongxian

On the two rank-38 fourth supports without genuine 230, let K₁ count **all** unoriented ordinary 016 pairs of acute product one with exactly one opposed site. Equivalently, they have precisely three common sites, one opposition and two agreements. In the notation of the [opposite-nonedge ledger](README.md),
```
K₁ ≤ #{Y genuine 125 : B(Y)≥3} ≤ Σ (B(Y)−2).
```
This is now the whole single-opposition angle, without prescribing signs or adjacency at the agreement sites. The proof concerns the original key count B, not the Fano-refunded count B′. The angle-one two-opposition class has a separate actual 228 bank; do not add incompatible tariffs. Neither entire support is excluded by this bound.

The physical receiver and one-to-one inversion are as in [the rooted 125 theorem](https://github.com/mxym/math/commit/fecd9c2012b34e482be9dc886303b9e4451e8b48). It remains to eliminate every possible tight receiver. Write f+g=d_w−Y with w the unique positive double and let N,H,P,W be the six named negative neighbors, twelve remote negatives, six remaining positives, and eight unnamed zero neighbors of w. In this normalization the two acute agreement stations p,q are cancelling sites of f+g, both outside the 25-site Y support and outside N(w). There are exactly three situations: p,q of different f signs and nonadjacent (already excluded), of different f signs and adjacent, or of equal f sign (necessarily nonadjacent). All use the same complete set of 371 tight support types, freshly regenerated from the pinned blob in the preceding proof.

## Opposite signs and adjacent p,q

Here f(p)=1,g(p)=−1 and f(q)=−1,g(q)=1. The two 016s partition H into 6+6, P into 3+3, W into 4+4 as before. Because p now sees q, p sees exactly three Hg, no Hf or Pg, and |N(p)∩Pf|=1+|N(p)∩N|, allowing 1,2,3 Pf; interchange f/g for q. Actual p,q have one common graph neighbor, not two. The four-column C8 test includes their edge. A short speed-up does not discard genuine solutions: all three Pf vertices, being f-negative, must have exactly four neighbors in its entire positive shore w,Hf,p. Hence the bits by which p sees Pf are forced by their degrees to w,Hf. Compute g symmetrically. Enforce exterior height ≤2 and height-two independence at named Y sites not in that 016. As before the true root-W total and the two eigen equations impose all named Wf and Wg counts on the 25+2 vertices, now using the p~q adjacency. The same unordered source swap is the only split symmetry.

At that stage 51 possibilities survive. To construct either actual 016 one must still choose the four distinct wing neighbors belonging to it. Enumerate the full 27-bit neighborhood column of each putative wing vertex v. Its restriction to Y is a zero-site word (negative incidence equals positive incidence plus two); it touches w and must respect the remaining physical common-neighbor capacities after p,q are installed. At a member v of Wf all four neighbors on the *full* f-positive side are known, and no named f-negative is a neighbor. On the g-deck it is exterior. Its counts g-positive minus **named** g-negative neighbors must be 1−|N(v)∩N|: the link of w is a perfect matching; the one link mate is either in N or is in Wg (never Wf by the independent f-negative shore). If its g-height is two, it cannot touch an earlier exterior g-height-two vertex. Vertices forbidden or forced by the named Wf counts are also imposed. Use the symmetric rules for Wg.

Finally choose any four eligible distinct columns on one side. Duplicate full columns would give at least four common f-positive neighbors, so cannot represent two vertices. Require the exact previously derived counts at all 27 named sites, all old pair quotas, mutual codegree ≤2, and an isomorphism of the resulting full 8-by-8 bipartite adjacency to the ordinary 016 deck (both orientations admitted). This side test does not require any supposed joint unknown-wing completion. Indeed it is already decisive: of all 51 labelled cases **none** have any full f-side choice and only seven four-column choices occur on the g sides. Thus none can occur.

| Independent splits | Survive both side footprint filters | Footprint pairs surviving C8 | Survive wing degrees | Full f/g candidate columns in aggregate | Full four-column choices f/g |
|---:|---:|---:|---:|---:|---:|
|4,011,840|347|923|51|2,495 / 2,470|0 / 7|

## Same-sign agreements

After choosing which of f,g to call f, both p,q are f-positive and g-negative (so nonadjacent). Now H splits as 5 f-positive and 7 g-positive; P splits as 4 f-negative and 2 g-negative; W still splits as 4+4. The 8-site g-positive shore w,Hg is completely known immediately. Each Pg site must see exactly four of it. With p,q as yet undetermined, every Pf site must see 2,3, or 4 members of w,Hf; afterwards it must see exactly four among w,Hf,p,q. The named g-exterior already obeys the height bound and independence of the height-two vertices; the same applies initially to any exterior of f already reaching height two on w,Hf.

Each of the distinct sites p,q sees exactly four members of Hg, misses Hf and Pg, and because it is a zero of Y it sees |N∩N(p)|+2 members of Pf. These permit at most two N-neighbors. Enumerate both complete signed 25-site footprints, without ordering p,q; impose the two actual nonneighbors' remaining common-neighbor capacity, the now complete positive-shore degree of Pf, the now exact height bound and height-two independence at the old f-exterior. This alone empties the branch. All classes of like-signed agreement are covered since swapping the two summands interchanges positive with negative at p,q while leaving their + at w.

| Independent H/P splits | Survive the two partial-shore tests | Pairs surviving joint footprints and exact old 016 heights |
|---:|---:|---:|
|3,986,816|2,863|**0**|

Standard Node reproducibility: run `node verify-adjacent.cjs` and `node verify-same.cjs` in addition to the nonedge verifier. Each accepts the same optional path to the original 371-source generator. The first two columns of the tables are split counts, not counts of full graphs. No floating-point certificate, fitting or sufficiency assumption is used.