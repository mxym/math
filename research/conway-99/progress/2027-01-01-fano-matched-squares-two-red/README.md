# Two concurrent matched Fano pairs need two red cross-pairs

Zhang, Yongxian

At station rank 38, take four genuine Fano axes through a point p whose graph of strong contacts is **exactly two disjoint edges**. At least two of the four cross-pairs are red (absolute product one). Equivalently at most two are blue (absolute product two). The assertion holds on any palette and does not require the whole graph to have 26 Fano axes.

Here is a consequence at 26 axes with thirteen strong contacts. Write Z for the eight uncovered points. For a covered point x let s be the number of strong pairs amongst its four axes. Then

    |N(x) ∩ Z| ≤ 3 if s=0,    ≤ 4 if s=1 or s=2.

Indeed the [deficit theorem](../2027-01-01-fano-four-at-a-point-26-total/) gives a matching and exactly four axes at every covered point. Each has four support neighbours there. No edge carries three axes. With b blue pairs there are 2s+b doubly used neighbours, so 16−2s−b distinct neighbours are covered. For s=0,1 use b≤5−s by the [four-axis red-pair theorem](../2027-01-01-fano-four-through-red/); at s=2 use b≤2 by the result here. This need not be sharp. It does not rule out the perfect matching or all intersections of its squares.

## The missing case

Four concurrent axes already require a red pair. For a counterexample with just one red pair we can label the axes 0,1,2,3 with strong pairs 01,23, blue pairs 02,03,12 and red pair 13. Orient the axes positively at p. As in the [strong-square row argument](../2027-01-01-fano-strong-square-common-blue/), the fourteen neighbours of p form seven mate edges. There are two tips with membership 01, two with 23, one for each blue pair, one singleton 1, one singleton 3 and five unused tips. This uses both the [coedge bound](../2027-01-01-fano-coedge-at-most-two/) and the [heavy square geometry](../2026-12-31-fano-four-no-cheap-edge/).

Enumerate mate matchings with disjoint memberships at the ends and a [required mate crossing](../2026-12-31-fano-station-seven-cap/) for each blue edge. The 84 pairs of nonmate tips label all remote vertices. On each axis the six remote positives are the pairs of its four tips. Its three remote negatives must be a perfect matching on the six tips on untouched mate edges, avoiding the mate edges themselves: each such tip already sees p and requires a negative neighbour. Of the positive vertices just two are shared, one for each strong pair. Require all twelve remote negatives to be distinct and off those positives.

Identify matchings of tips by permuting indistinguishable tips and the axis names preserving all contacts. For the negative choices quotient only by relabellings stabilizing the given table of paired tip memberships. The [red-pair bound](../2027-01-01-red-fano-pair-125-one-edge/) requires the four mate classes used by axis 1 and the four used by axis 3 to overlap in at most two classes. The exact counts are

    mate matchings    mate tables    signed choices    signed orbits   after red bound
             8,760             26             6,042            2,024               773.

A separate generation from multisets of mate types and the eight matchings of three unused mate edges independently reproduced the full 6,042 signed choices by expanding the 2,024 representatives.

## Row test

For each remote negative u enumerate its twelve remote neighbours. For every tip t their labels must contain t exactly 2−[t in L(u)]−[mate(t) in L(u)] times by the common-neighbour equations, where L(u) is its tip label. The four home positives used omit a perfect matching on the four home tips. On each other axis the row sees one site of each sign or neither, accounting for the tips first. Try all subsets of the two shared positives, debit each used positive once and require all its axes to agree. Fill the remaining tip demands with distinct labels off the four supports.

On a blue or strong pair each side has one blind negative and one blind positive relative to the other, by the [pair table](../2026-12-30-fano-anypair-native/). On the red pair no negative is blind to the other support, by the [rooted shore count](../2027-01-01-fano-pencil-shore-edges/). A blind negative is necessarily remote. The blind positive on its home axis is one of its two omitted positives and avoids the other axis's tips; there must be exactly one such omission. For a blue pair precisely one omission uses the shared tip. For a strong pair one omission is forced to be the positive completing the common square, since the blind row cannot touch the other support. Enforce these blind restrictions, including independence of a blind set and absence of its edges to the corresponding support.

For distinct remote negatives u,v require reciprocal adjacency and exactly 2−[u adjacent v]−|L(u) ∩ L(v)| common remote neighbours. If there are two, their labels must be disjoint, since they already have u,v as common neighbours. With a single common remote neighbour y:

* If u,v are adjacent, y cannot share any tip with either of them. For instance the edge uy already has v as its common neighbour.
* Otherwise u and v also share a tip t, and y cannot have t in its label. An edge yt would have both u and v as common neighbours.

The row search tries the smallest remaining domain, discarding only incompatible rows and choices with unachievable blind flags. It has no node limit. A single surviving assignment of the twelve rows would fail the test. **All 773 representatives fail to admit such an assignment** (21,439,387 nodes, largest individual search 898,651).

## Reproduction

Run `python3 -IBu verify.py` using Python 3.10+ and a GNU C++17 compiler. Optional bounds lo hi replay just the half-open interval [lo,hi) of the 773 retained rows. No generated input files are needed.
