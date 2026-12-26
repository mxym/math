# Two sparse 016 stations: a rank-free tariff for both distances

Zhang, Yongxian

Write D for the graph's population of genuine unoriented 016 lines and d_p for the count through each point. For any two **different** stations, without assumptions on rank, palette, locking or presence of native fields, we prove

| distance | exact upper bound on D | if both d ≤ 2 |
| --- | --- | --- |
| adjacent | 2887/8 + 393(d_p+d_q)/640 | D ≤ 363 |
| nonadjacent | 11475/32 + 45(d_p+d_q)/64 | D ≤ 361 |

Consequently D≥364 allows at most one station of degree at most 2; D≥366 allows at most one of degree at most 4; D≥376 allows at most one of degree at most 12. The last two follow by inserting respectively 8 and 24 for the degree sum in **both** rows and rounding down. All statements concern 016-populations, not ordinary graph degree 14.

On the rank-38 fourth face without genuine 125, the [published shell phases](../2026-12-26-rank38-global-phase-four-layers/README.md) give D≥366 for N=2 and D≥376 for N=3. The [illumination theorem](https://github.com/mxym/math/commit/27b9ecc9127b093e8b10e6c2860baf81aa4dd832) shows that each lit native 123 Y has either one site p of 016 degree 2, or two adjacent illuminated sites of degree 4; the latter is now impossible. For a one-site Y the unique p determines Y, by the [projection identity](../2026-12-26-unique-illumination/README.md). Thus N=2 forces at least one dark native Y, N=3 forces at least two. The key new layer is all of N=2 (earlier uniqueness required D≥375). Orthogonality does not imply that the positive shore is independent unless the reflection partner is also controlled. No N layer or graph is yet eliminated here.

## Local rows common to both distances

Every genuine 016 has 16 core sites inducing a 4-regular bipartite graph. At its marked site the four neighboring tips are a transversal to the seven actual triangle-mate pairs. No transversal triple occurs in two marked four-blocks, by the [rank-free flag and true-angle-six closure](https://github.com/mxym/math/commit/ceae8f6324428911b5020e01a2813294abbaddca). Use the [star-packing certificate](https://github.com/mxym/math/commit/88626ffb63597556f86ed41f888d4d39b026af92) device: color each tip by its region and its mate's region, enumerate physical star types z and all four-block types by transversal orbit. Block numbers are averages over the whole region, while z is the proportion of its vertices of that star type. Each triple has capacity one. For each fixed pair of nonmate tips, the remaining two tips of every block containing it form a matching on the ten tips on the other spokes. On every allowed odd union of equally colored remaining tips use the internal matching bound floor(size/2). Pair and triple inequalities are summed with exact physical multiplicities. Site totals, tip incidences on the ends of each region-edge and the identity sum |g|d_g=16D agree.

For every physical triangle color multiset we count the same triangles rooted in each represented color g; divide by its multiplicity in the multiset and multiply by |g| to convert rooted averages to actual triangles. No symmetry or equitability of the different block populations is assumed.

## Adjacent p,q

Use p,q, their triangle cap c, three 12-point wings and the 60 far points, exactly the physical seven-region shapes of the linked star-packing paper. **All** four-block types at p,q,c are allowed: no locking constraints and no special two-square row have been used. Only an affine site objective is priced.

## Nonadjacent p,q

Partition into 0=p, 1=q, 2=the two common neighbors, 3 and 4=the 12 private wing neighbors of each center, 5=the other 71 vertices. The two common neighbors are nonadjacent since otherwise both p and q would be common neighbors of an edge. At each root they are therefore mated to distinct private tips. Each common vertex has its tips p and q mated to a private member from the corresponding wings; all its other ten tips are far.

At a private site of group g with opposite wing h, exactly two sites per wing have their own center mated to a common tip; the other ten have the ordinary own-wing mate. The two neighbors this site has in N(opposite center) cannot be mates, since both already share the opposite center and this private site. When its center is paired to its own wing, the remaining star thus has two (h,far) pairs and four (far,far) pairs. When its center is paired to a common tip, it has one (h,far) and five (far,far) pairs.

A far point sees at most one of the two common tips since their common neighbors p,q are already exhausted. Exactly 20 far points see one (each common point has ten far neighbors); 51 see neither. In the latter case its star has 2 tips per private wing, no two from the same wing mated; allow 0,1,2 cross-wing mate pairs. In the former case it sees a common tip and one tip from each wing; the common tip cannot be mated to either private tip since they already share that wing's center and the far site. The two private tips may or may not be mated. These are all the star types used. The pair of distances exhausts all distinct vertices.

## Replay

Run `python -IB adjacent.py` and `python -IB nonadjacent.py`. Standard library only. The first checker uses 1027 columns with 455 positive and 41 signed rational multipliers; the second uses 198 columns with 97 positive and 24 signed rational multipliers. They regenerate the rows, check every column and RHS exactly, and check all three integer thresholds.