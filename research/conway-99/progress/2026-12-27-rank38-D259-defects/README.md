# The D=259 endpoint has only thirteen deficit partitions

Zhang, Yongxian. This concerns **only** the maximum possible number D=259 of physical unoriented 016 axes in the rank-38 fourth entry without genuine 230. It does not exclude that endpoint. The two no-125 supports are already closed; here the application is to the two supports with genuine 125.

For each vertex p write s_p for the number of 016 supports containing p. Each such support puts precisely four opposite-shore vertices on graph nonedges at p. For a nonedge pq write b_pq≤2 for its opposite-shore population, as proved at 45acf65a21103cce468b31d2e2a4758f2f6f47eb. Thus the physical missing-slot graph has integer weights `m_pq=2−b_pq` on nonedges, zero on other pairs, and exactly
```
sum_q m_pq = 168−4s_p = 4t_p,   t_p=42−s_p≥0,
sum_p t_p = 4158−16D.
```
At D=259 the right side is 14. In particular at least 85 vertices have every one of their 84 opposite nonedge slots occupied twice; at least 43 vertices have **all** 84 nonmate pairs inside their links doubly occupied (the total number of deficient pair incidences over links counted with their multiplicities is 56 because mu=2). These are two separate measurements; at least 29 vertices satisfy both. No hypothesis about ordinary 125s at the same square is being imposed.

Let Adj be the graph adjacency matrix. The support indicator of each 016 is its signed vector modulo two and lies in the kernel of Adj there, by its charge-zero eigenvalue −4. Hence `Adj t=0 (mod 2)`. The odd-deficit set R therefore has even neighbor degree d_R(v) at every vertex. Writing r=|R| and e=e(R), exact common-neighbor counting gives
```
sum_v d_R(v)=14r,      sum_v binom(d_R(v),2)=r(r−1)−e,
4 sum_v binom(d_R(v)/2,2)=r(r−8)−e.
```
Therefore a nonempty R has r≥8; r is even since the total deficit is even, and e is a multiple of 4. Moreover e≤r+sum binom(d_R(v)/2,2), by applying t≤1+binom(t,2) at every internal vertex (the sum of the internal half-degrees is e). This gives e≤r(r−4)/5; for r=8,10,12,14 the resulting respective bounds, including the preceding identity, are 0,12,16,28.

If r=8, e=0 and every degree into R is zero or two. Let B be the 56 points with two neighbors there, C the other 35 outside R. With x=1_R, b=Adj x/2 is 1_B. The real SRG identity Adj²=12I−Adj+2J gives Adj b=6x−b+8*1. The partition (R,B,C) is equitable, with quotient rows (0,14,0),(2,7,5),(0,8,6). If r=10 and e=12, equality in the internal half-degree estimate forces all positive half-degrees to be one or two, their excess occurring entirely inside R, with no isolated point of R. Exactly two points in R have internal degree four, the other eight have degree two. For X those two points and Z the vertices blind to R, Adj 1_R/2=1−1_Z+1_X. The same SRG identity gives (I+Adj)1_Z=5*1−6*1_R+(I+Adj)1_X. At R the left side vanishes. Thus every point of R sees exactly one of X in its closed neighborhood, a more specific necessary condition for this subcase.

Finally list partitions t_1≥...≥t_k>0 of 14. Their weighted hole graph is supported on these k vertices and has no loops, pair capacity two and degrees 4t_i. The sum of the r largest degrees is at most twice the sum of the internal possible weights of those r vertices, plus the external contribution:
```
sum_(i≤r) 4t_i ≤ 2r(r−1)+sum_(i>r) min(2r,4t_i).
```
These necessary inequalities and the odd-set size restriction leave exactly 13 integer partitions: their numbers at |R|=0,8,10,12,14 are respectively 1,5,4,2,1. If R is empty the only possible deficit vector has seven entries equal to two and all others zero. The checker prints every partition. No realization of a hole graph inside an SRG is asserted, and no case with D<259 is removed.

**Replay:** `python3 -IB verify.py`, standard library only.
