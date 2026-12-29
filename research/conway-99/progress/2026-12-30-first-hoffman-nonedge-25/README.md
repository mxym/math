# A native Hoffman nonedge must carry 25 oppositely pinned 018 fields

Zhang, Yongxian

Assume rank 38, a genuine 018, no ordinary 016 or genuine 020,024,026,226, and one native Hoffman 22-coclique C. This is the nonempty case of the [native dichotomy](https://github.com/mxym/math/commit/4906051cf6800225f8c4ff49c6d261b8f0aa8771); genuine 121 is allowed. Among the 231 unordered pairs of C-sites, **some pair p,q lies on opposite shores of at least 25 different genuine 018 axes**. Fixing the order gives 25 different actual fields by taking the sign positive at p. Some (not necessarily the same) pair belongs to a common shore of at least 11 different axes. These are necessary local conditions, not assertions that such configurations exist or are impossible.

Take one representative of each of N unoriented genuine 018 axes f; every f is orthogonal to the centered indicator of C by absence of genuine 226. If t is the number of its positive sites in C, then it is also the number of its negative sites in C. Let T=sum t and n_i=#lines with t=i; t≤3 and n_3≤469 by the [three-station decoding argument](https://github.com/mxym/math/commit/6c86bba68b6743e59d319ca933a56cdb36c8dc16). Write M=sum ffᵀ on the 43-space of the negative eigenspace perpendicular to the centered C, and W43=tr(M²)−324N²/43. Then W43≥0. These are sums over actual axes (not the entire theta shell), with N²=N+2 sum_j a_j, tr(M²)=324N+2 sum_j j²a_j.

The Gram matrix of the projections of C's individual site vectors into the negative eigenspace is (27I+J)/63, since C is independent. On the 21-dimensional linear combinations of those projections with coefficients summing to zero its eigenvalue is 3/7 in coefficient coordinates. This 21-space U is perpendicular to the centered C. The squared projection of f to U is (7/3)sum_{x in C} f(x)²=14t/3, since f(C)=0. Thus tr(M P_U)=14T/3. On the ambient 43-space the centered projector P_U−21I/43 has squared Frobenius norm 462/43. By Cauchy and the inequality 2ab≤a²+b², for any positive c,
~~~
abs(14T/3−378N/43)² ≤ (462/43) W43,
T−N ≥ Z(c) := (3/14)[(378/43−14/3) N−W43/(2c)−462c/86].
~~~
Both original-221 prices use c=255, the same stated hypotheses, and no bound on the number of nonnative Hoffman sets. They independently certify
~~~
Z(255) ≥ 15585822591975201451051/13193297741912402870,
3 Z(255)+N ≥ 73164051343321600173863/13193297741912402870.
~~~
Hence T−N≥1182, and sum t²≥3T−2N≥5546 (using (t−1)(t−2)≥0 on integers). The former implies sum 2 binom(t,2)≥2364. The second directly exceeds 24·231=5544, rather than merely 23·231. A single unoriented f contributes exactly t² unordered opposite-shore C-pairs and 2 binom(t,2) unordered same-shore C-pairs. No factor of two for the orientation remains. Also n_2+2n_3−n_0≥1182 implies n_2−n_0≥244 and n_2+n_3−n_0≥713. The lower bounds need not be attained by the same graph.

Reproduction: python3 -IB verify.py in the project, or pass the same atlas, base.py, stock.py, station archive and 337 flags generator as in the cited native dichotomy. The verifier reconstructs the original 221 coordinates and checks all rational multipliers without a solver.
