# One physical neutral 042 pays at most four paired extreme 339s, on disjoint cycles

**Zhang, Yongxian.** Work in an arbitrary SRG(99,14,1,2), without a rank or palette restriction. In the [whole-edge inventory](../2027-01-01-neutral028-whole-edge-inventory/README.md), a genuine 339 whose three positive pairs all pay genuine 028 path components yields a paired 339 and an alternating induced six-cycle K. Take the actual genuine 042 difference X=W−F. Fix the **unoriented axis** {X,−X}, not K. Then:

* All the cycles K over this axis are pairwise vertex-disjoint. Each fixes at most one unordered pair {W,F}.
* There are at most **four** such cycles. Thus the number of extreme genuine 339s is at most eight times the number of physical unoriented genuine 042 axes (equivalently, four times the number of oriented genuine 042 fields). This is a reverse bank, not eight per K and not eight times a raw shell count interpreted as exact.
* At four cycles the external double-contact profiles are (3,36,18,0,0) or (2,39,15,1,0), ordered by how many of the four cycles are touched. In the latter case the unique triple contact hits only the six indicated cycle roots within the 42-support. It sees both misses and six single-contact-profile vertices outside the support.

## One axis and its 42-site support

Orient X arbitrarily, always taking W−F=X and W+F=D_K, where d_v=(3I−A)e_v and D_K is their sum. Thus W=(D_K+X)/2, F=(D_K−X)/2 with no multiplicity at fixed (axis,K). Write S=supp(X). Every site of K belongs to S, has two neighbors on K, and has exactly eight neighbors in S: its two cycle neighbors and all six exterior singleton contacts at that vertex. Every site of S outside K has precisely one K neighbor; every site outside S has zero or two K neighbors. For cycle i let D_i be its 18 exterior double contacts. These assertions can also be read entry by entry as
```
               A 1_{K_i}=1_{K_i}+1_S+2·1_{D_i}.
```
They follow from the physical construction, not just the norm of X: double hits are negative in both paired fields, misses zero in both, and on each single hit exactly one paired field is negative.

## Distinct cycles cannot intersect

Write r=|K_i∩K_j| for two distinct cycles. The ordered adjacency total from K_i to K_j is 6+r, by the previous incidence rule. With c=1_{K_i}−1_{K_j} this gives ||c||²=cᵀAc=12−2r, because each cycle has six edges. The actual neutral integral difference W_i−W_j=(3I−A)c/2 has norm squared 42−7r, using (3I−A)²=21I−7A+2J and sum c=0. The norm of an integral zero-sum vector is even, hence r=0,2 or 4.

The symmetric difference Q of the two cycles obeys A1_Q=1_Q modulo two by the one-axis incidence rule. For any such nonempty q-set with e internal edges, every inside degree is odd and every outside degree even. Sum the common-neighbor budget for all pairs of Q. At an odd degree k≥1 use binom(k,2)≥3(k−1)/2, and at an even degree k≥0 use binom(k,2)≥k/2. This gives
```
 q(q−1)−e ≥ (3/2)(2e−q)+(14q−2e)/2 = 2e+11q/2.
```
Thus q=4 (r=4) is impossible. For q=8 we get e≤4; all eight vertices have odd degree so equality holds and Q induces 4K₂.

Suppose r=2. A site of K_i outside the common two sees two vertices of K_i, one of K_j, and just one of Q, so it sees precisely one of the common two. The same holds on K_j. On a six-cycle this is possible precisely when the two common vertices x,y are opposite: neighboring centers cover only two of the four other sites, and centers at distance two have a common cycle neighbor. Each four-site private set therefore consists of two x-neighbors and two y-neighbors linked by a matching, the two remaining length-three x-to-y paths of that cycle. The two internal matchings use up all four edges of Q, so every private cross-pair is nonadjacent.

Since no support site is adjacent to both x,y, there are exactly 42−2−8−8=24 support sites that are neither x,y nor neighbors of either within S. Each must spend one common-neighbor ticket on a pair from the two private sets: it hits each cycle once and cannot hit x or y. For the sixteen cross-pairs the eight on the same wing (both adjacent to x or both to y) have already spent one of their two tickets at the appropriate common root. The remaining budget is only 8·1+8·2=24 tickets. But x and y each have six neighbors outside S, including their two common neighbors (nonadjacent x,y have exactly two and none are in S). Hence eight exterior sites hit exactly one of x,y. Every such site must hit each cycle **twice**, because by exterior membership its K count is even. Each spends one further private cross-pair ticket. Contradiction. Consequently r=0 for all distinct cycles.

## The four-cycle bound and its last two exterior profiles

Distinct cycles therefore have one-to-one adjacency to each other. The common-neighbor total for all 6×6 cross-pairs is 2·36−6=66. Its contribution from S is exactly 54: the twelve cycle vertices each multiply degrees 2 and 1, and the remaining thirty each multiply 1 and 1. Only a site of D_i∩D_j can contribute off S, there contributing four. Thus |D_i∩D_j|=3. For any five disjoint cycles the five sets D_i have union of size at least 5·18−10·3=60 inside the **57** zero sites. This proves the upper bound four without a spectral or computational search.

At four cycles write n_j for the number of zero sites in exactly j of the D_i, and h=Σ1_{D_i}. Totals 57,72,18 for points, incidences and unordered pair incidences give n₀+n₃+3n₄=3. Applying A²=12I−A+2J to the one-axis incidence rule gives
```
 A1_{D_i}=5·1_{K_i}−1_S−2·1_{D_i}+6·1−(A1_S)/2.
```
For a zero site v let d=d_S(v). Then d≥2h(v) by cycle disjointness and (Ah)(v)=24−2d−2h(v). At least 14−d−n₀ of its neighbors have h≥1, hence 4h(v)≤10+n₀. In particular a point in four D_i is impossible and a point in three requires n₀≥2. The two listed profiles follow. In the one-triple case n₀=2, d=6 at this point, (Ah)(v)=6 while its outside degree is eight; equality forces both misses and precisely six vertices of h=1 as neighbors.

Earlier [six-cycle fiber](../2027-01-01-339-six-cycle-fiber/README.md) considers the **opposite** fiber, fixing the physical cycle rather than the 042 axis. The geometric argument above does not use any upper bound on that fiber. Run `python3 -IB verify.py` for parity, cycle intersection, incidence and all possible exterior moments.
