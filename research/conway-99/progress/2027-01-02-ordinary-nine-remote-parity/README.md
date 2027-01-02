# Nine ordinary axes through one edge must have a remote cancellation

Zhang, Yongxian

In any SRG(99,14,1,2), select any nine distinct ordinary 016 axes through one edge pq, oriented positively at p and negatively at q. At least one of the 72 vertices outside the two closed neighbourhoods occurs with opposite signs on two selected axes. At least one of the 72 is unused. Equivalently, **a subfamily without remote cancellations has size at most eight**. This applies at every station rank, whether the edge is central or peripheral for each axis. It does not exclude nine occupants with cancellations.

## A parity obstruction independent of the axes

Write A for the adjacency matrix. For any binary kernel word z (Az=0 modulo two), take its zero-one lift and write W for its support. Then the induced subgraph on W has even degree at every vertex and

    0 ≡ ||Az||² = 12|W| − 2|E(W)| + 2|W|²  (mod 4),

by A²=12I−A+2J. Thus |E(W)| and |W| have the same parity. In particular an odd kernel word cannot be supported inside a bipartite induced subgraph: the sum of the induced degrees on one part would be even and count every edge once.

Let c be the unique common neighbour of p and q. Besides p,q,c, their closed neighbourhoods have twelve exclusive tips each. In either bank the induced edges form a perfect matching, since the neighbourhood of every vertex is a union of seven edges. Each exclusive tip also meets exactly one opposite tip: the tip and the opposite root have two common neighbours, one the near root, and the other cannot be c since c is already paired with the opposite root in the near neighbourhood. Hence the two banks together are a disjoint union of cycles. Edges alternate between within-bank and cross-bank matchings, and returning to the initial bank takes an even number of crossings. Every cycle therefore has length divisible by four. The vertex c has no neighbours among the tips.

It follows that an even-weight binary kernel word taking value one at p,q cannot be one throughout the remote 72-set. Otherwise adding the all-ones vector gives an odd kernel word supported inside the two banks and the isolated c, contrary to the preceding observation. This argument does **not** presume that occupancy counts on two matched tips on opposite banks agree.

## Apply the obstruction

Each selected field has two independent shores of size eight and four opposite neighbours at each support site. Its support misses c by independence and consists of the roots, three tips in each bank and eight remote sites. Each support indicator lies in the binary kernel because the signed field has eigenvalue −4. Their binary sum has even weight and is one at both roots. The nine sets of eight remote sites therefore cannot be disjoint: if they were, their union would be all 72 sites and the binary sum would be one there. Since the sum of the sizes is 72, some remote site is also uncovered.

By the [all-rank same-shore alternatives](../2027-01-02-all-rank-ordinary-no-light-pair/), two of these fields cannot share a remote positive. Together with p that would be a repeated same-shore pair. The private-diagonal exception forbids any further common site, whereas q is common. The other possibility is an exact square on the common sites, which would force the remote positive to be adjacent to q. Reversing signs gives the analogous negative conclusion. A repeated remote site thus supplies an actual opposite-sign cancellation.

In the endpoint language, two triples in the p-bank sharing a label give an exact square and no remote contact. Disjoint triples have just the two root agreements: a shared q-bank label would also force a square through pq and a shared p-bank label. Thus **at least one disjoint pair has product 0 or 1, not 2**. In particular a nine-row Gram with off-diagonal entries only 2 and 4 cannot be an actual through-edge configuration. This is a constraint on the selected nine rows, not a bound of eight on total edge load.
