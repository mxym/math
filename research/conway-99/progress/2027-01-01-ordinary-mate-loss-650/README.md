# The mate loss and its physical neighbours rule out the joint 649 endpoint

Zhang, Yongxian

At station rank 38 of a hypothetical SRG(99,14,1,2), write N,T for the numbers of genuine unoriented 018 and 026 lines. For every palette,

    2399 T + 30223 N ≥ 1950063 + 292 (binom(F,2)−h+M₃+A₄) − 18600 F.

In particular **T+13N≥650**. The key point is a constraint on *different vertices*: the only two cheap residue lists would have to place too many transfers on the actual unused neighbours of one or three special vertices. Neither switching vertices independently nor choosing favourable costs for each edge can evade that count.

## The case needing a new argument

The [one-sided arrow theorem](../2027-01-01-ordinary-one-sided-arrows-649/) gives the inventory in this statement with K in place of 1950063. All its cases except rate zero already give K≥1950063. Thus we assume that **every** vertex is on at least two ordinary 016 lines. There are no empty or single vertices.

Retain its rate zero and local restrictions. Add [s≥m+12 on twelve tips with five mate pairs](../2027-01-01-ordinary-twelve-tip-full-balance/) and the [two integral collision bounds](../2027-01-01-ordinary-twelve-tip-two-collision-endpoints/). Below, m is the number of through ordinary lines, k the number of active tips, j the number of their mate pairs, s the number of different full pairs, P the sum of binomial(load,2) on them, and z the number of exterior ordinary lines of height two. There are d=14−k unused tips with w=7−k+j mate pairs and v=binom(d,2)−w nonmate pairs. The number of active gaps is G=binom(k,2)−j−m−s.

## The loss from a mate edge

For two unused tips x,y let n_xy count the exterior high lines on which they are on opposite shores. A nonmate pair has capacity two and a mate pair capacity twelve. For each mate pair x,y record its deficit q=12−n_xy. For a nonmate pair write t_xu=2−n_xu.

Consider the other d−2 tips u. Among the lines using x opposite y, there are at most d−2 opposite incidences of x with these u in total: on such a line u would be on the same shore as y, and each pair y,u can occur this way at most once by [same-shore uniqueness at an exterior centre](../2027-01-01-ordinary-active-pair-height-budget/). At most q other high lines use x at all, each with at most two opposite tips. Thus

    Σ_{u≠x,y} t_xu ≥ max(0,d−2−2q).

Use the same inequality for y. Summing over endpoints of the w mate pairs counts each nonmate deficit at most twice. The total deficit over all pairs is therefore at least

    Σ_{mate pairs} (q + max(0,d−2−2q)) ≥ w floor((d−1)/2).

Here q is integral. The assertion is vacuous if w=0. In the one-sided theorem the charge for three units per high line used Σ n_xy plus three times the number of shores using no unused tip plus the number of shores using one unused tip. We can now write

    3z ≤ 3G+2v+12w+(k−1)d+2w−w floor((d−1)/2).

This uses actual mate pairs, not an independent choice of which tips to declare mated.

## Rate-zero excess

For each vertex let Q be its charge at rate zero in the cited proof in unscaled units:

    Q = 19012k + 292P − 13133m + Σ W[o,i] − 1022(2z−m)
        − 1015[m even] + 584 V₀ + 2044 V.

Here o,i are the actual outgoing and incoming loads on one incident unused edge. W is +1184 for o≥11 and i≤3, −1184 in the reverse case and zero otherwise. V₀ and V are exactly the one-sided and first triangle marks; their sums are nonpositive. The checker uses the same total outgoing lower bound O, incoming upper bound I, individual caps cap,L and the new mate loss above. With no empty vertices the notation R of the previous price is 84−2m−s−v. For clarity the W calculation may even be relaxed as follows:

* At most min(d,floor(I/11)) edges pay the negative charge, and none if L<11. If cap>3 also cap this count by floor((d·cap−O)/(cap−3)), since the outgoing load on each such edge is at most three.
* For cap>10 at least max(0,ceil((O−10d)/(cap−10))) edges have outgoing load at least eleven. Of these at most floor(I/4) can avoid the positive price, and none can avoid it if L<4.

Write e_x=Q+16505. The checker produces these lower bounds in order m=2 through 23:

    14692  8268 19134 12710 12448 17152 11326 21594 12848 7884 18166
    12326  9144 17060 11250  6286  2520  4012  8114  5242     0    0

They also agree with an independent C++ calculation using the full two-way edge recurrence.

Let E count vertices with even m. By [the ordinary parity and residue identities](../2027-01-01-ordinary-missing-labels-square-residues/), E≥9, Σm is a multiple of 16 and Σk is even. So E is odd. Suppose

    1015(E−9) + Σ e_x < 8860.

There are at most three vertices with m≤21, since each costs at least 2520. Choose E and the multiset of those at most three multiplicities. The remaining vertices have m=22 or 23, with counts determined by E. The only lists satisfying the cost and the residue of Σm are

    E=9   (11)          minimum 7884
    E=9   (18,18,18)    minimum 7560.

The respective special stars must have (k,j,s,z)=(9,3,19,26) and (11,5,32,13). In the second case each special star has less than 3820 to spend on its own excess. In either case all other vertices have e_x<1300. For them the same finite table gives:

* k belongs to {12,13,14}. For k even, e_x≥260.
* At k=13 the unique unused edge must bring in at least nine units, since 2z−G≥9.
* At k=12 each unused edge must bring in at least two units, since the other supplies at most min(z,12) and the total is at least 2z−G.

## The actual neighbours

**One special star.** Its five unused tips must be vertices with k=12 or 13, as a vertex with k=14 has no unused edge. Its total outgoing amount is at most 2m=22. If two or more neighbours had k=13, this would require at least 2·9+3·2=24 units. At least four neighbours therefore have k=12. Since Σk is even over 99 vertices, there must be an odd number with even k. The special star has k=9, so at least five of the other vertices have even k. This costs at least 7884+5·260>8860.

**Three special stars.** At each of the three centres there are three unused tips, two of them mated. The [eleven-tip equality case](../2027-01-01-ordinary-unused-tip-matching/) at z=13 forces each of those two mates to occur on at least eleven exterior high lines. In that notation L=9 and a=b′=2, so each has eleven singleton-shore occurrences. Thus each sends at least eleven units to the centre. Neither can be one of the other special stars: on an eleven-tip star of multiplicity 18 the outgoing cap is at most ten. Neither can have k=13, since the centre can send at most 24−18=6 units to a tip with unused mate, by the [inactive-tip count](../2027-01-01-ordinary-triangle-price-59-630/). Hence both endpoints have k=12.

These three physical mate edges are distinct: an adjacent pair has a unique common neighbour, here its special centre. They need at least four distinct endpoints. Otherwise they form a triangle, in which the common neighbour of each edge is itself a k=12 endpoint, impossible. Again the number of even-k vertices must be odd; all three special stars have k=11. At least five other vertices cost 260 or more, giving 7560+5·260=8860. This finishes the contradiction in both cases.

## Consequences

The rate-zero inventory constant is now at least

    2354099 + (−16505·99 + 1015·9 + 8860)/4 = 1950099.

Taking the minimum with all other rates gives 1950063. As before, F counts Fano axes, h their strong pairs and M₃,A₄ their mixed absolute-three and absolute-four pairs with ordinary 016 and genuine 018 respectively. The [Fano deficit bound](../2027-01-01-fano-four-at-a-point-26-total/) yields

    2399(T+13N) ≥ 1557567 + 964N + 292(M₃+A₄).

At 650 the slack is 1783. Thus F=26 and N≤1, and additionally 292(13−h) must fit. When both counts are positive this means N=1, T=637 and h=13. For T=0, the earlier N≥60 persists; at N=60 we require F=8 and M₃+A₄≤13. These are necessary bounds, not a complete branch exclusion.

Run `python3 -IBu verify.py` with the standard library and GNU C++17. Supply the sibling 2027-01-01-ordinary-two-way-price-546 directory as the optional first argument if needed. The only source needed outside this directory is its hash-checked tip.cpp.
