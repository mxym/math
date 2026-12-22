# At least 25 negative hexagons in the three-component girth-six case

Zhang, Yongxian.

In the absence of genuine unit026, let b be a genuine 337 whose negative shore has three connected components and girth at least six. Then it has at least **25** induced negative six-cycles, of which at least **23** meet both positive roots. The result is independent of rank. It strengthens the [hand-proof bounds 17 and 14](../2026-12-22-337-three-components-seventeen-hexagons/README.md) by an exact small-core enumeration. It does not assert a positive population of such 337s, or exclude the subcase by itself.

## Finite coverage of three weighted cores

Use the [prior size/excess and hat restrictions](../2026-12-22-337-three-components-seventeen-hexagons/README.md). A hat is a negative site adjacent to both roots. Suppress degree-two sites in the negative component, giving an undirected connected weighted core on degree-three and degree-four sites. Each edge of weight 1+w inserts w degree-two sites, with 0≤w≤4 by the [far-negative path bound](../2026-12-20-337-short-paths.md). No loop can occur: its corresponding length-six-or-larger cycle would have at least five consecutive degree-two sites. For two parallel core paths their total number of extra sites is at least four, and for three it is at least six, by summing the pairwise girth constraints. Four parallel paths need at least eight extra sites; they cannot occur in the two 13-site enumerations, and in the 12-site, two-hat enumeration they would saturate both hats and disconnect the remaining high vertices. Thus enumerating multiplicities up to three suffices. Both hats are nonadjacent and cannot share a negative neighbor, since their two common neighbors are already the roots.

The standard-library checker exhausts the connected loop-free degree matrices, all allowed subdivisions of the required total length, and all projected core cycles of length at most six (including parallel-pair cycles). It identifies isomorphic weighted cores only by permuting equal-degree labels and permuting parallel-edge weights. Each length-six cycle is induced because the graph has no shorter cycle. The exact counts are:

| Order, excess, hats | Core hexagon populations |
|---|---|
| 13, 4, 0 | four types: 7, 8, 9, 10 |
| 13, 4, 2 | one type: 11, all touch a hat |
| 12, 3, 2 | one type: 8, all touch a hat |

## Both-root counts and aggregation

In the 10+12+13 split with no hats in the 13-site component, both hats are in the 10-site component and give six hexagons, each meeting both roots. The 12-site component has four contacts per root by the [antipodal-core contact proof](../2026-12-22-337-exclude-11-12-12-excess-2-4-4/README.md); since each root has ten negative neighbors in all, the 13-site component also has four contacts per root. Each root has exactly three internal edges among its ten negative neighbors. None of those occur in the two-hat 10-site component, and the two root-color edge counts in the 12-site core are equal. Thus the two counts in the 13-site core must also be equal and complementary to three.

The verifier exhausts all legal balanced root labels with the matching constraint. For equal internal-edge counts 0,1,2 per root the minimum both-root numbers are 7,7,5 for the 13-site core and 12,12,10 for the 12-site core. Pairing counts summing to three therefore gives at least 6+17=23 both-root hexagons. The other hat compositions use the counts in the table and the original hand cases:

| Orders and excesses | Total lower bound | Both-root lower bound |
|---|---:|---:|
| 10+12+13, excess 2+4+4, both hats in 10 | 25 | 23 |
| 10+12+13, excess 2+4+4, both hats in 13 | 27 | 25 |
| 11+11+13, excess 3+3+4 | 27 | 25 |
| 11+12+12, excess 3+3+4 | 28 | 25 |
| 11+12+12, excess 2+4+4 | already excluded; the old counts still imply 27 | 23 |

By the [known directed raw040 injection](../2026-12-21-337-negative-hexagon-exits.md#a-unique-positive-hexagon-on-every-neutral-norm-40-field), for B₃ such actual 337s these are at least 25 B₃ distinct directed raw040s and at least 23 B₃ without a positive double. The latter form a subpopulation of the former.

Run `python3 verify.py`. An independent replay reproduced all three core censuses and both root-label tables.
