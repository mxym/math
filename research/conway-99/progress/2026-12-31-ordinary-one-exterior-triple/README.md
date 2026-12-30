# An ordinary 016 has at most one triply hit height-one station

Zhang, Yongxian

All ranks, all palettes. Fix an ordinary 016. With the notation of the [exterior load budget](../2026-12-31-ordinary-exterior-load-budget/README.md), write F,X,Y,B for its 16,8,64,11 support, height-two, height-one and blind stations; put d(y)=|N(y)∩X| and g(b)=|N(b)∩B|. Then at most one station in Y has d=3. This does not exclude one triple, or assert that the ordinary axis itself is impossible.

Suppose there were two such stations y,z. The nine-collision identity and its rigid equality case give exactly these two Y triples, with all other d≤1; there are four B-isolates, four B-leaves and three stations of B-degree two. Each of y,z sees four blind stations and at least three isolates (the bound on the sum of their blind neighbors' degrees is one). If either saw four isolates then the two would have at least three common neighbors. Hence each sees exactly three isolates and one leaf; the leaves are different, and the isolate triples meet in exactly two. The two shared isolates already give the full common-neighbor allowance, so the X-triples I=N_X(y), J=N_X(z) are disjoint. At each of y,z the individual equation is
`sum_{v∈N_Y} d(v) + sum_{v∈N_B} g(v) = 10-3·3 = 1`.
Its one nonisolated blind neighbor is a leaf, contributing exactly one. Thus all its Y-neighbors have d=0.

Choose a blind isolate b adjacent to y but not z (there is exactly one). It has two X-neighbors, twelve Y-neighbors and no B- or F-neighbors. Its own individual equation gives total Y-neighbor d-weight 14. One of those neighbors is y with d=3, and the other eleven have d≤1 since z is not adjacent. Equality 14=3+11 forces all eleven to have d=1, so b has no Y-neighbor of d=0.

It follows that every common neighbor of b with y or z is in X. The adjacent pair b,y therefore uses exactly one member of I in N_X(b); the nonadjacent pair b,z uses exactly two members of J. These two demands use three distinct X-neighbors of b, which has only two. This proves the claim.

Run `python3 -IB verify.py` to replay the blind-neighbor equality, the degree sum and the disjoint pair capacities with integer arithmetic.
