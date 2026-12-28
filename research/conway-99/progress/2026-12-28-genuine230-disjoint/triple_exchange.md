# A three-positive zero exchanges two genuine 230 fields

Zhang, Yongxian

Let w be any genuine positive-charge 230 at any rank, and let a zero x see three of its four positive sites, denoted a,b,c. Write p for the fourth. The [all-field zero cap](https://github.com/mxym/math/commit/aeae61a391df619c6a54f7833de873d9da045b03) gives that all four positives are independent and that x is the only zero seeing three; in particular x misses p. This argument does not require a 016 root.

**Involution.** Write d_t=3e_t-Ae_t and E=d_x+d_a+d_b+d_c. Each d_t has charge one, square 23, and has inner product −5 with the station vector of an adjacent site and +2 at a nonedge. Its inner product with a charge-two w is 7w(t)+4 by (A+4I)w=−4. Three edges and three nonedges give E²=74, and w·E=37. Hence W=E−w is a charge-two vector of square 74+30−74=30. Every raw 230 is genuine, as proved in the [actual 230 inventory](https://github.com/mxym/math/commit/80f34013c2a1bb9c39027829cb43a9301afbc7e6). In particular its only values are −1,0,1 and it has four positives.

W(x)=0 and W(a)=W(b)=W(c)=1. Thus W has the **same** three-positive star and applying the rule twice recovers w. The fourth positive p of w is outside the star and misses all four sites including x; W(p)=−1. Therefore there is a different positive q of W. It is the unique negative of w outside {x}∪Γ(x) avoiding a,b,c; in W, p is the unique negative with this property. In particular every physical marked triple (x;{a,b,c}) has an even number of such 230 fields, paired without fixed points. No division by a presumed graph automorphism is made.

**All 99 coordinates.** The link Γ(x) is a perfect matching on fourteen sites. Each of a,b,c has its own distinct nonpositive partner therein. At this partner E=−2; W must be unit, so it is negative in both fields. At each of the other eight nonpositive neighbours E=−1, interchanging a negative and a zero. Since w has exactly seven negative neighbours of x, these eight consist of four negatives and four zeros.

Each of the 84 sites outside the closed link is labelled by its two neighbours in Γ(x). These cannot be a link-matched pair, which already has adjacent codegree one from x. Each nonmatched pair conversely has exactly one common neighbour besides x, and that neighbour cannot be in the link. Hence these are the 84 unordered cross-pairs of the seven link edges, without repetitions. For an outside site y let t be the number of a,b,c in its label. Then E(y)=−t. For t=2 all three sites are negative in both fields by genuineness. For t=1 the thirty sites not matching an arm induce no positive value, and negatives interchange with zeros. Each of a,b,c has eight negative neighbours in w (positive degree zero), one of which is its negative link partner. The twenty-one outside incidences comprise the three double hits and fifteen single hits. Thus fifteen of the thirty t=1 sites are negative in each field. For t=0 the signs negate, so only p and q are exceptional (positive/negative and negative/positive, respectively), the other 49 such sites being zero in both. Together with x this exhausts the 99 coordinates. This classifies the signs for the pair of fields, not an underlying graph.

**How the fourth positives are related.** In a fixed w denote the population of negatives and zeros with a named four-positive neighbour mask S by n[S] and z[S]. Number p by bit 1 and the three positive arms by bits 2,4,8; the convention here labels bits by powers of two. In the link let u be the number of the two arms in p's label which are negative in W; it is determined by the old colours and whether the arm is paired to a,b,c. Since p is a negative site of W with precisely [p~q] positive neighbours, the signed field equation gives
```
[p~q] = u + n[7]+n[11]+n[13] + z[3]+z[5]+z[9] − v .
```
Here v counts **link zero arms** seeing p and one of a,b,c. In fact v=0: all three arm partners are negative. The three n terms count outside sites seeing p and precisely two of a,b,c, and the three z terms outside sites seeing p and precisely one of a,b,c; these are exactly the outside negative neighbours of p in W. No outside zero hits two of a,b,c. The already-known [exclusions on the complete populations](https://github.com/mxym/math/commit/2957e2acd28530f9f89b88b8005acf73aca2c6e8) leave only populations 0.53,0.56,0.107 in the order of the original table. Complete enumeration of the fourteen link arms gives the following sharper classification; columns indicate adjacency, not realizability.

| old profile | two link neighbours of p in w | [p~q] | location of the sole W-negative neighbour of p if adjacent |
|---|---|---:|---|
|53|two negatives, neither a positive's partner|1|outside, old zero seeing one of a,b,c|
|56|one negative and one zero, neither a partner|1|the old zero arm|
|56|two negatives, neither a partner|0|none|
|56|one negative partner and another negative|1|the retained negative partner|
|107|two negatives, neither a partner|1|outside, old negative seeing two of a,b,c|

The fourth row includes the three choices of which named positive has this partner. In particular nonadjacent p,q forces the **same specific** 56 subtype on both fields. When p~q each has its own uniquely located negative neighbour in the opposite field as in the table. This does not exclude the remaining three populations or either fourth support.

Run `python3 -IB triple_exchange.py [rooted_population.json]` to replay the elementary formulas and reconstruct each row's complete link types. The partial 99-vertex incidence classification does not assert a realization.
