# A bounded matching on the actual unused tips; the eleven-tip boundary has at most thirteen high lines

Zhang, Yongxian

In a putative station-rank-38 SRG(99,14,1,2), use the [active-gap budget](../2027-01-01-ordinary-active-pair-height-budget/README.md) at a station c. Among its 14 neighbors, k are active (on an ordinary line through c), b are empty (on no ordinary line) and d are nonempty but unused. Let w be the *actual* number of mate pairs amongst those d, let u=d−2w, v=binom(d,2)−w and G=binom(k,2)−j−s−m. For z external ordinary lines of height two at c,

    z ≤ G + min(6d, 2v+12w, 12w + 2wu + 2 binom(u,2)).

Here 2v+12w is the previous bound. With k=11,j=5,m=18,s=32 and b=0 we have d=3,w=1,G=0, and in fact

    z ≤ 13,        I ≤ 28.

In particular the putative z=16, I=32 integral boundary is excluded on every palette. I is the sum of incidences of actual exterior high lines on the d unused tips, not on all fourteen tips. No conclusion here requires such an eleven-tip star to exist.

## A capacitated multigraph on physical tips

Each external high line has a pair of positive and a pair of negative neighbors of c. By the [ordinary same-shore result](../2026-12-28-rank38-ordinary-016-cap142/README.md), either such pair is different from every other external high line's same-shore pairs, and from the s+m pairs used by through lines: c is the external common neighbor, so a different line sharing the same-shore pair would force c inside the first line. If an entire shore's two neighbors are active, it spends a free active pair. At most G lines can do so. Every remaining line meets the d unused tips on both shores. Select **one** actual opposite-shore pair in the d tips for each of them. Keep all multiplicities.

Every vertex of this selected multigraph has degree at most 12: every line using a fixed tip t has a *different* other same-shore tip, not its mate. A nonmate edge has multiplicity at most two by [no opposite triple](../2027-01-01-ordinary-no-opposite-triple/README.md); a mate edge is bounded by either vertex degree. This proves the first two alternatives. Partition the d vertices into 2w mated vertices M and u others U. Write the edge counts as E_MM,E_MU,E_UU. The degree bound gives 2E_MM+E_MU≤24w; all edges using U are nonmate, so E_MU≤4wu and E_UU≤2 binom(u,2). Summing gives the third alternative. If one replaces actual w by a permitted range, maximize the complete right side over that range: no monotonicity of its last expression is assumed.

There is also a convenient exact small-scope interface. Index each high line by its unordered pair of disjoint subsets (S,T) of the d tips, with |S|,|T|≤2; these are where its two shores meet the d tips. An individual pair is unordered both within each subset and between the two subsets. Its multiplicity is an ordinary integer. A mate pair cannot lie within one subset. For a pair of distinct tips p,q, its number of same-subset occurrences is at most one; its number of different-subset occurrences is at most two if p,q are nonmates. Most importantly, for each tip p the number of occurrences whose containing subset is **exactly {p}** is at most k−[p's mate is active]. Each needs a different same-shore partner among the active tips, and the mate cannot be used. For empty subsets the total number of occurrences, counting two for (∅,∅), is at most G. The sum of |S|+|T| with multiplicity is exactly I. These are necessary inequalities on the same population, not tests for a graph realization.

## Three tips, one mate pair

In the stated eleven-tip boundary the unused nonempty tips are x,y,t with x,y mates and t's mate active. No ambient empty-tip assumption is needed beyond b=0 at this star. The gap count is zero. Thus on every contributing line both shores contain an unused tip. Let L,A,B count lines whose entire unused footprint is xy, xt, yt. Let C,D count those with footprint xyt and t respectively on the shore of x or y (x,y cannot have the same sign). There are no other cases, and C,D≤1 from the distinct same-shore pair rule. Define a=A+D and b'=B+C, the opposite-shore loads of xt and yt. Both are at most two. The number of lines on which x is *alone* on its unused shore is L+A+D = L+a; each has an unrepeated active same-shore partner, so L+a≤11. Likewise L+b'≤11. Hence

    z = L+a+b' ≤ 11+min(a,b') ≤13,     I = 2z+C+D ≤28.

At z=13 necessarily L=9 and a=b'=2. Thus at least nine actual ordinary lines then contain the edge xy and have exterior height two at its triangle cap c. The two mate tips each exhaust all eleven active same-shore partners on their singleton-shore incidences. Nothing in this proof bounds all lines through an arbitrary edge by nine.

The attached verifier checks the integral endpoint and the matching inequalities over all d≤14. Run `python3 -IB verify.py`; no solver or external data is needed.
