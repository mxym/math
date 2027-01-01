# Four Fano axes through a point must contain a red pair

Zhang, Yongxian

In station rank 38, in any palette, take four distinct genuine Fano axes through a point p. **Some two meet only at p.** Equivalently they have absolute product one (a red pair). This is a local statement at every such point, not a ban on fourfold occupancy. In particular if a fourfold point has s strong pairs, it has at most 5−s blue pairs.

## The entire signed domain

Orient all four axes positive at p. By the [pair table](../2026-12-30-fano-anypair-native/) and the [exclusion of cheap squares](../2026-12-31-fano-four-no-cheap-edge/), a nonred pair meets in an edge through p (blue, product two) or a square through p (strong, product four). Signs agree on the intersection. For either type, exactly one positive and one negative of each support are blind to the other. Exterior points are either blind (no support neighbor) or bright (one neighbor of each sign), and the blind set of each axis is independent.

Suppose there is no red pair. The fourteen neighbors, or tips, at p are paired by the seven edges of its link. Each axis uses four tips as negatives, no two mates. By the [common-edge bound](../2027-01-01-fano-coedge-at-most-two/) each tip belongs to at most two of our axes. Give a blue pair one common tip, and a strong pair two. Each axis therefore uses 3 plus its strong degree in double tips, so strong pairs form a matching of size h=0,1,2. Add singles to reach four tips on each axis and empty positions to reach fourteen. Among the possible pairings of the tips into mates we require disjoint memberships at opposite ends, and a [mate crossing](../2026-12-31-fano-station-seven-cap/) between the two exclusive triples at each blue pair.

The 84 vertices away from p and its neighbors correspond bijectively to unordered nonmate pairs of tips: the second common neighbor of each pair. For axis i with tip set Tᵢ the six remote positives are the six pairs inside Tᵢ. Indeed every pair of tips in Tᵢ has a second common neighbor on that axis by the Fano incidence rule. The three remote negatives match up the six tips on the three untouched mate edges: each of these tips already sees p, so must see exactly one negative, not on the link. Try every such nonmate matching. A remote negative cannot be a positive of another axis or a second remote negative, by the complete pair intersections above. A strong pair has one shared remote positive, the opposite corner of its square.

For each h there is one pair diagram up to permutation of the axes. The first quotient sorts the two membership masks on each mate edge and then the seven edges, minimizing over permutations preserving the diagram. Equal codes give actual relabelings. For each representative the second quotient uses the full stabilizer of that list, including interchanges of indistinguishable tips or edges, applied also to the three remote negative labels of each axis. No automorphism of the putative graph is assumed.

| h | link pairings before quotient | link classes | signed choices over classes | representatives |
|---|---:|---:|---:|---:|
| 0 | 4,923 | 26 | 5,637 | 1,643 |
| 1 | 5,520 | 21 | 4,454 | 1,244 |
| 2 | 7,590 | 7 | 1,404 | 116 |

## Twelve simultaneous rows

Use the [remote row equations](../2027-01-01-fano-at-most-twentynine/). For each of the twelve remote negative vertices u let L(u) be its two-tip label. We choose the twelve remote neighbors of u. At every tip a the sum of incidences of their labels with a must be

    2 − [a ∈ L(u)] − [mate(a) ∈ L(u)].

This is the common-neighbor equation for u and a, after counting common neighbors in the link. On the home axis i, u must see four remote positives, hence exactly the complement of a perfect matching on Tᵢ: it pays all four tip demands of two, and no other neighbor can use a tip in Tᵢ.

On another axis j, u sees at most one tip in Tⱼ, already a negative. If it does, select one remote positive of j. Otherwise choose either no neighbor in this support or one remote positive and one remote negative. Require agreement on the selected subset of shared positives across all lists and charge each physical vertex once. Complete the remaining demands with pairs outside all supports. At the first outstanding tip, choose the required one or two distinct partners of positive demand, disallowing mates. This exhausts the simple completions without having to assume anything about the edges between unnamed vertices.

**Forcing the missing blind positive.** For i distinct from j the negative of i blind to j must be remote, since every tip sees p. Mark j on precisely the row of that negative u. The unique positive of i blind to j is not p and must miss u, since the blind set of j is independent. It must therefore be one of the two omitted pairs on Tᵢ and be disjoint from Tⱼ. At most one of the two is disjoint because the pairs partition Tᵢ and Tᵢ meets Tⱼ. Require exactly one such candidate. No negative of j may be adjacent to it, and neither may any other row marked blind to j. These are the additional tests in `init` and `missok`.

Finally enforce reciprocal adjacency on the rows and, for each pair u,v of these vertices, exactly

    2 − [u adjacent to v] − |L(u) ∩ L(v)|

common remote neighbors. Two rows blind to the same axis cannot be adjacent. Within a home axis no blind flag may repeat, and each of the three required flags must be spent exactly once. Branch on a remaining row with fewest choices, retaining compatible choices at every remaining row. Reject also if an outstanding flag is unavailable or the last row of a home axis cannot supply its exact outstanding flags. A complete assignment would leave this test undecided and fail the verifier.

## Reproduction

Use Python 3.10+ with assertions enabled and GNU C++17 with unsigned 128-bit integers. Run `python3 -IBu verify.py`. No graph samples, solver, numerical decisions or search limits are used. The optional command `python3 -IBu verify.py h lo hi` checks just the half-open interval [lo,hi) of the h layer, with the full input regenerated and hashed. Omit lo and hi to run that entire layer.

| h | representatives checked | search nodes | largest search | complete assignments |
|---|---:|---:|---:|---:|
| 0 | 1,643 | 203,562,993 | 4,811,186 | 0 |
| 1 | 1,244 | 64,059,229 | 2,161,887 | 0 |
| 2 | 116 | 4,722,484 | 507,613 | 0 |

All 3,003 representatives are excluded. This is 272,344,706 search nodes, not a count of graphs or of distinct partial matrices. A zero-node record means a necessary row domain was empty before branching. The four records exceeding three million nodes (h=0, indices 1023, 1606, 1611, 1613) were rerun to completion, not rejected at that threshold. An independent generation using multisets of link labels and recursive matchings of the untouched tips gave exactly the same 11,495 signed choices after expanding the representatives under their stabilizers.
