# Eleven ordinary axes on one edge force at most 18 on either endpoint

Zhang, Yongxian

On a physical edge carrying exactly eleven ordinary 016 axes, at most **18** ordinary axes can contain either endpoint. This does not exclude eleven through the edge.

All statements concern a hypothetical SRG(99,14,1,2) of station 7-rank 38. No palette exclusion is used. Fix a physical edge pq, its mate c and private neighbor banks X (at p) and Y (at q), with X_i adjacent to Y_i. Orient the old ordinary 016 axes on pq by p+,q−. Let g be another ordinary axis, positive at p, not containing q; hence g(q)=0. Write h(q)=1+u for the number of its positive neighbors at q, and C=[g(c)=−1]. Then u=0 or 1. Its four p-tips (negative neighbors) exclude q.

* The Y bank contains u positives and 1+u−C negatives of g. All remaining positives away from p, X, q, Y and c number P=7−u, and all remaining negatives number M=3−u+C.
* Each Y-positive of g must be unused by every old axis. Otherwise p,Y_i would be two positives common to that old and g. The common-square theorem requires both common neighbors q,X_i to be their common negatives, while g(q)=0. Its matched X_i must be a negative of g, since p and Y_i have a common negative in g's 8+8 core. For two new axes there is also no common Y-positive, by the same square argument. Thus at most 12 minus the number of occupied Y labels of the old family can have u=1.
* In particular the old, disjoint-tip product +2 charges against g have cap M, not just 4. Such a pair needs a shared negative outside the p-tips. This cannot lie in Y (old signs there are never negative), and each of those M far negatives admits at most one old owner. This is a per-axis cap, not a count of distinct points across different choices of g.

For the labelled test the Y incidence triples can be renumbered to coincide with the X triples: any label used at least twice is a full square, so at its cross-mate the same set of old axes is present. Every old axis has three tips in X, three positive neighbors in Y; the leftover single-use labels therefore match per axis, and unused labels can be added arbitrarily. At repeated labels our test respects the actual cross-mate; at singletons it deliberately does not impose a cross-mate relation. Y-negative labels whose repeated cross-mate is among g's tips are forbidden by negative-shore independence.

Fix the concrete subset of Y-labels at which g is negative, of size 1+u−C. Their old-owner masks must be pairwise disjoint since the same old+/g− cell has at most one site unless the pair is heavy, when it has none. For an old row i with r common negative p-tips:

1. At r=2 the pair is a heavy square, product 4. Its other positive agreement lies in the remote 72 (Y-positives do not see an old positive); there are no negative agreements beyond the two tips and no oppositions.
2. At r=0 or 1, the only positive agreement is p, and there is at most one station in each other sign cell. Write e_i for the 0/1 incidence at a chosen Y-negative label, A_i for an additional negative agreement, B_i for an old-negative/new-positive opposition, and C_i for an old-positive/new-negative opposition beyond the Y bank. Then
       t_i = 1+r + A_i − B_i − e_i − C_i,
       A_i ≤ 1−r,   B_i ≤ 1,   C_i ≤ 1−e_i.
   All A, B, C events here are in the 72. None share the same *old* sign at a common remote station, by the old-through-edge same-sign rule.

It suffices in a necessary packing test to minimize A_i to max(0,t_i−1−r+e_i); whenever an actual A_i above the minimum is discarded, discard one available B_i or C_i at the same time. Leave retained events at their actual sites. Enumerate the surviving choices for the B and C flags. Require |A|,|C|≤M, |B|,|heavy|≤P. If |heavy|+|B|>P at least that excess of disjoint heavy/B pairs must have an old-to-old opposition pair (old Gram product below 2); require a bipartite matching of at least the excess. Similarly for A and C at the M negative slots. These are relaxed tests: two orientations can request the same Gram pair across different tests, and a passed board is never asserted to exist.

For several new rows a Y-negative may have at most two owners (opposite-nonedge theorem at p,Y), and two owners there have disjoint p-tips, with mutual signed product 0,1, or 2. Indeed if they shared another negative, the common pair would have to support a square involving p, to which Y is not adjacent. With p a positive and Y a negative agreement, at most two oppositions remain. In particular two new rows cannot share two Y-negatives. This last observation is not needed or imposed in the program: distinct extension candidates can use independent Y choices. Passing a search node is necessary only, and is not a geometric realization.

Inputs: [eleven-edge front and endpoint tests](../2027-01-02-ordinary-eleven-edge-excludes-twenty-two/), [same-shore rule and signed squares](../2027-01-02-ordinary-twelve-endpoint/), [opposite-nonedge theorem](../2027-01-01-ordinary-no-opposite-triple/). 

## Complete finite check

Use the cited eleven-edge front on twelve actual exclusive tips. A repeated label is placed against its actual mate; singleton and unused labels have no imposed bank-to-bank identification in the individual sign test. Regenerate all 34,853 triple/Gram records. The script explicitly checks a permutation on the eleven old fields and one on the twelve tips in every reduction, including all 55 products; the resulting 19,923 representatives suffice regardless of any unresolved input symmetry.

Apply the upstream rank-five or rank-six finite Gram model to the new axes and enumerate all candidate four-tip masks (allowing the cap). Keep the old triple intersections and both possible signs of any rank-five tail, use the individual signed slot condition above, and find a clique of 8 new vertices whose four-tips share one common allowed pairing and for which each old or new block retains a private pair. No partial family with K current blocks can use more than 84−2·19+K different tip pairs, because the non-private pairs must be among the full labels of the final star; the private pair of the new block is new to the partial family. This remains necessary if more than 19 actual axes occur: select eleven through the edge and 8 other axes from the same endpoint. As in the upstream clique search, proper greedy colors bound the remaining clique size from above. Every one of the 19,923 representative searches terminates with no surviving clique; there is no timeout rejection. The physical arms through just one root are included.

Run `python3 -IBu verify.py` with the cited folders adjacent, or `python3 -IBu verify.py --input PATH/whole11.txt` with the pinned upstream export. `--lo/--hi` designate a half-open interval of representative indices in increasing order. Python 3.10+ and C++17 with 128-bit integers; no optimizer or third-party packages.
