# At a point on a strong Fano pair, at most one other axis is blue to both

Zhang, Yongxian

Let p be on the supports of two genuine Fano axes A,B in a putative station-rank-38 SRG(99,14,1,2). Suppose their absolute inner product is four. **At most one further axis through p can have absolute inner product two with both A and B.** No palette assumption is used. Thus over the whole common square at most four other axes can be blue to both *and meet that square*. The statement does not bound the common blue neighbors which miss the square.

Indeed, suppose there are two such axes C,D through p. By the [red-pair theorem](../2027-01-01-fano-four-through-red/) the pair C,D must be red (absolute product one). We exclude this remaining diagram: the four blue pairs form the cycle with diagonals AB strong and CD red. In particular if four concurrent axes have a strong pair and four blue pairs, the red and strong pairs must share an axis. This does not exclude a four-blue cycle with **two red** diagonals.

## The signed cover

Orient the four axes positive at p. We use the [physical pair table](../2026-12-30-fano-anypair-native/), [heavy squares](../2026-12-31-fano-four-no-cheap-edge/) and the [two-per-edge theorem](../2027-01-01-fano-coedge-at-most-two/). At the fourteen tips in the link of p we have two double tips labeled AB, one each AC, AD, BC, BD, two singles C, two singles D and four unused tips. This follows by counting four negative tips on each axis. No tip can have a third user. Try every pairing of the tips into mate edges with disjoint memberships at the two ends, requiring a [mate crossing](../2026-12-31-fano-station-seven-cap/) for each blue pair.

As in the red-pair theorem, the 84 nonmate tip pairs label the remote vertices. The remote positives of an axis are the six pairs on its four tips; the three remote negatives pair the six tips on its untouched mate edges into nonmate pairs. The sole overlap of remote supports is the extra positive completing the AB square. Allow all signed matchings with exactly this overlap. Sort mate types up to permutations preserving the diagram, then quotient the negative choices only under actual relabelings stabilizing those types. The input sizes are

    link pairings     link classes     signed choices     signed classes
            5952               25               4817               1526.

A second generation, forming multisets of paired tip types before recursively matching the untouched tips, gave exactly the 4,817 choices obtained by expanding these classes.

## Conditions on the twelve remote negative rows

For each remote negative u its twelve remote neighbors have to supply each tip twice, less one for each tip in u's own label or mated to a tip in it. The four home positives in the row leave a perfect matching omitted from the six home labels. For each other support there is either one neighbor on each shore or neither, counting tip hits first. Check both lists at the shared positive of A,B and charge its incidence once. Complete all residual tip demands by distinct allowable labels off the four supports. The construction and first-demand recursion are those of the red-pair proof.

There is a difference at CD: by the [rooted shore count](../2027-01-01-fano-pencil-shore-edges/) the three roots of C blind to D are all positive, and conversely, so no negative row on one can be blind to the other. On each blue or strong ordered contact i,j there is exactly one blind negative of i with respect to j. It is remote because a tip sees p. It forces the positive of i blind to j, namely the unique missed home pair disjoint from j's tips. Enforce the required blind flags, no adjacency between sites blind to the same support, and no adjacency from a forced blind positive to the support it misses.

For a pair of negative rows u,v require symmetry and exactly 2 minus their adjacency and number of common tips as the count of common remote neighbors. **If they have two common remote neighbors, the labels of those neighbors must be disjoint.** Otherwise the latter pair would have u,v and a tip as three distinct common neighbors. This extra check uses only the graph parameters. Search by minimum remaining domain as in the red-pair theorem. A full assignment, even of this necessary subsystem, would fail the verification.

## Reproduction

Run `python3 -IBu verify.py` with Python 3.10+ and GNU C++17 supporting unsigned 128-bit integers. The proof checks all 1,526 representatives in 33,041,124 nodes. Record 1522, the one case beyond the initial 1,500,000-node screening limit, was rerun without that limit and closed after 2,591,775 nodes. The distributed checker has no node cutoff. Optional arguments lo hi replay just the half-open interval [lo,hi), still rebuilding the complete signed domain. No precomputed solution, numerical test or solver is required.
