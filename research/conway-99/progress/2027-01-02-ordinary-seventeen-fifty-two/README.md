# At least 52 sites of multiplicity three in a coherent seventeen

Zhang, Yongxian

In any SRG(99,14,1,2), select seventeen actual ordinary 016 axes oriented so that each mutual scalar product is +2. At least **52 sites occur in three or more of the selected axes**. Consequently any two such selections have at least five sites triply covered on both sides. This holds at every station rank without a Fano or palette assumption. At rank 42 with 34 ordinary axes the two perpendicular seventeens must have these five sites, whose possible load pairs are (3,3), (3,4), (4,3); this is not an exclusion of the full 34-axes case.

Take the cut notation of [the majority bound](../2027-01-02-ordinary-seventeen-triply-covered/README.md): at a site x put m=its load, e=its coherent sign (chosen arbitrarily on empty sites), d=the opposite-sign degree, q=9−d; let L=sum e>0, K=sum q. The number to bound is exactly 49+Σw(m), with w=(5,2,0,0,0,1,3). By that theorem the only way to fall below 52 has Σw=2 and (L,K)=(1,23) or (3,23).

## The small populations

On each shore the size, sum of m and sum of m² are respectively (99±L)/2, 136 and 408. Enumerate the counts of m=0,1,5,6 within weight two, then solve these three equations for the counts of m=2,3,4. There are five histograms per cut. Four per cut have direct strict prices. In the remaining histogram there are two positive five-sites, no sites with 0,1,6 and only loads 2,3,4 elsewhere. First replay the prior single-site removals; repeat the rooted tests after adjoining the actual counts of the load/sign classes. Distribute each shore-load population among its surviving degrees. On the two shores respectively Σq=(K±9L)/2, and globally 2Σq²=7K+L² and Σmq=0. This leaves exactly 31 and 11 degree profiles. The code recreates them before comparing with the receipt index.

Seventeen profiles are excluded using the counts of unordered pairs of each two types and the total rooted demands in those types (both incidences of a same-type pair are included). Twenty more are excluded by actually pinning two sites, for every feasible flag between them. For two roots x,y, their adjacency h and common label count l, the other fields at site z contribute the numbers h_x,h_y of actual edges (zero or one), and l_x,l_y of common labels with the two roots. The needed sums over all sites, including x,y, are

    Σ hₓ hᵧ = 2−h;  Σ lₓ lᵧ = 14l+2mₓmᵧ;  Σ e_z lₓ lᵧ = 0.
    Σ hₓ e_z lᵧ = −4eₓl;  Σ hᵧ e_z lₓ = −4eᵧl.

Here and below use the two shore incidence Grams 7I+J and the ordinary eigenvalue −4. Subtract both root terms when pricing other sites. The three-site flags retain only membership counts allowed by three subsets of seventeen labels and nonnegative principal minors in both sign-cut projections. The rooted, two-site and cut demands are those in the cited majority theorem.

## Why the four remaining roots form an actual square

In the last **five** profiles (all L=3), let S be the sum of the signed fields and put

    δ = S + (A−2I)e/2;     δₓ = eₓ(mₓ+6−dₓ).

This is an auxiliary integer function, **not** asserted to be an ordinary or other short field. From the graph identity A²=12I−A+2J and AS=−4S we get Aδ=L1−3δ+(3−m)e. In each of the five exact profiles, δ takes only −1,0,1; it has exactly two negative sites, both on the positive coherent shore. The two five-sites also lie on that shore, with d=10 and δ=1. At either five-site Aδ=−2. It must be adjacent to both negative sites and to no site of positive δ. Thus the four sites induce K₂,₂: each opposite pair within one side of the square already has two common neighbors, so it cannot be adjacent and there is no third common neighbor.

**No two of the four share a label.** Adjacent sites could not belong to a common positive independent shore. For either nonadjacent pair, every pair of distinct sites on the same ordinary shore has at least one common neighbor on the opposite ordinary shore, by the actual ordinary core. But its only two physical common neighbors are the other two square sites, both positive. This uses the true ordinary core, not just the Gram of the seventeen signed fields. For a direct arithmetic check of this C8 fact see the ordinary matrix in [the ordinary pencil proof](../2027-01-01-ordinary-height-three-single-pencil/ordinary.py).

## Four-root price

The disjoint label sets give five classes: the four sets of labels at the roots (starting with the two five-sites) and the complement. Let g_i be their sizes. A site contributes counts c_i in these classes, summing to m, with 0≤c_i≤g_i. Its four rooted overlaps are the first four counts. Generate all four root-adjacency bits. The two common-neighbor slots of either nonadjacent root pair are already occupied; no outside site takes both. The sign-cut minus-four and plus-three residual Gram forms are tested on the four roots and the new site, including zero pivots by an exact fraction-free PSD test. For each opposite-shore flag (h,l), the marked-site capacity is

    binom(l,2) + β(4m−hl,d−h) ≤ binom(m,2).

where β balances the load across the indicated remaining slots. Each pair of the m labels through the root has only one opposite-shore intersection; a nonneighbor also consumes its pairs. If the marked root is a five-site, it sees ten opposite neighbors carrying twenty label incidences. The balanced ten bins of size two already exhaust all ten pairs; **every such neighbor has exactly two of its labels, and each pair of those labels occurs exactly once there**. Consequently in class i corresponding to a five-site, the sum of binom(c_i,2) over its opposite neighbors is binom(g_i,2). Positive δ excludes adjacency to a five-site; at a positive-δ outside site with load n the number of its positive-δ neighbors is (3−n)e plus its number of negative-δ neighbors, and cannot be negative.

Besides the rooted site sums, the classes have Σc_i=16g_i, Σe c_i=Σq c_i=0, Σm c_i=48g_i, Σem c_i=0. The q identity sums orthogonality of each field to (A+4I)e/2. The signed neighbor sums at each root are −4 times its class incidence. The unsigned, respectively signed, cross-pair counts in two classes are twice, respectively zero times, the number of distinct label pairs (use binom(c_i,2) on the diagonal). Subtract the four roots themselves. A strict integer separator excludes all five profiles.

Run `python3 -IB verify.py` (standard library). Geometry is regenerated from the two original cut parameters. The proof checks 17,015 price columns in total, including eight single-histogram prices and the 20 two-root, 17 unordered-pair and five four-root terminal profiles. No optimizer output, floating-point eigenvalues or assumed graph instances are used.
