# A missed Fano end leaves at most two support points on the other shore

Zhang, Yongxian

Fix any genuine signed-unit neutral 018 in an SRG(99,14,1,2), with independent shores S⁺,S⁻ of nine points each, and S their union. Let P and Q be the seven-point shores of any genuine Fano, W its fifteen blind points and L its seventy bright points. If the Hoffman end P∪W misses S, then **either all eighteen points of S lie in L or exactly one of each sign lies in Q and the other sixteen lie in L**. In both cases the 018 and the Fano are orthogonal. This is rank-free and does not assume that other Fano ends are missed.

Define t off S to be the common number of neighbours in either ordinary shore, and put t=0 on S. For any set B write s_B=|S∩B| and t_B=sum_(x in B) t(x). The support theorem for [true 018 fields](../2026-12-25-all-rank-018-slot-and-support/) gives A·1_S=4·1_S+2t. A Fano-positive point has four neighbours in Q, no other support or blind neighbours, and ten neighbours in L. Each bright point has exactly one neighbour in P, one in Q and three in W; each blind point has all fourteen neighbours in L. These are the physical [Fano incidence rows](../2026-12-31-fano-venn-cubic-native/). Therefore every genuine 018–Fano pair, without any avoidance hypothesis, satisfies
~~~
2t_P = 18−5s_P+3s_Q−s_W,
2t_Q = 18+3s_P−5s_Q−s_W,
2t_W = 54−3s_P−3s_Q−7s_W.
~~~
For example, the edge count with one distinguished end in Q and the other in S is both 4s_Q+2t_Q and 4s_P+s_L. The analogous counts for P and W give the other two identities.

If s_P=s_W=0, count edges to P separately from S⁺ and S⁻. On P the two ordinary neighbour counts are equal, so 9+3|S⁺∩Q|=9+3|S⁻∩Q|. Call their common intersection size k. The second general identity becomes t_Q=9−5k≥0, hence k is 0 or 1. In the second case the five ordinary exterior points of Q have total ordinary height four. Since t≤3, their numbers at heights zero, two, three satisfy
~~~
#zero = 1 + #double + 2·#triple.
~~~
In fact a triple-height point cannot lie outside *any* Hoffman coclique missing S. Such a coclique contains no height-zero points by the [missed-end height count](../2027-01-01-fano-018-avoided-ends/). Outside the coclique every point sees four of its positive-height points, whereas At=18−4·1_S−5t gives only three at a triple. Thus on Q the more precise formula is **#zero=1+#double**. When k=1, the five exterior heights on Q must be, up to order, (0,1,1,1,1), (0,0,1,1,2) or (0,0,0,2,2). The other two identities give t_P=9+3k and t_W=27−3k. These identities alone do not rule out either k.

The local checker `python3 -IB verify.py` expands the four population sums from the Fano class rows, then verifies the avoidance arithmetic and the three exterior height lists. Its input totals are a relaxation; they need not be realizable.
