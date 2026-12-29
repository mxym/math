# The 232/335 transfer and two-source local inverse at half-distance nine

Zhang, Yongxian

Throughout, fields and vertices are in the **same** hypothetical strongly regular (99,14,1,2) graph. At every rank and on every palette, take an unordered pair of distinct genuine 226s at squared distance 18 sharing a positive vertex. Its neutral difference is a genuine 018 (a double in norm 18 would translate to charge ±1 below 21). Fix one orientation f=1_A−1_B **once for each unoriented axis** and order the pair b,b′ so that b−b′=f. Then:

* The common positive p is unique and has height **1 or 2**, never blind and never height three, outside the 018. The respective other positives are x in A and y in B.
* Each source pair, together with f, gives either an actual signed-unit charge-two norm-32 field W, or an actual signed-unit charge-three norm-35 field H with a unique positive z. Each fixed (f,W) or (f,H) has at most one inverse in its respective bank. These are true fields, not counts of unrestricted theta shells. The 335 is not assumed absent in any of the applications here.
* Fixed (f,p,x,y,D outside R) has at most one inverse; here D is the 018 blind set and R the two mothers' common negative set. Even without specifying the blind holes, fixed (f,p,x,y) has at most **two** source pairs **across both banks together**. If the 018 has its height-three vertex and p has height one, the cap is one. Consequently, a single axis with height-three vertex pays at most 288 source pairs, and a single axis without one at most 5220. These last numbers are safe upper bounds, not known attained.

## 1. Actual transfer, complete signs

Use d_v=(3I−Adj)e_v, so d_v squared=23 and d_v·b=7b(v)+2q for charge q. The [same-full-positive-pair theorem](https://github.com/mxym/math/commit/1be08ee0974dc69427f60c066426701fde5429c6) gives half-distance at least 11 in that case. Thus the positives have precisely the indicated roles; x,y are both nonadjacent to p. The negatives are B outside y in b, A outside x in b′, and the same sixteen exterior negatives R in both. At exterior v let i(v) be its common number of neighbors on each shore. By the older [unconditional height theorem](../../unpublished-neighbor-sieve/shared-norm-18/height-three.md), both shores are independent, 4-regular towards each other, i≤3, and the four exterior populations n_i are (9−t,54+3t,18−3t,t), t=0 or 1. If t=1 its single vertex z sees three of each shore, cross-matched, five blind sites and three height-one sites; the three same-shore neighbors cover the entire opposite shore with their four-neighbor sets. This census and its norm-36 marking are prior work.

Write k=i(p). If k=3 then x has a neighbor β among p's three B-neighbors by that covering. The site β is a negative common neighbor of p,x in b. The unique triangle partner on pβ is the matched A-neighbor α of p; it is not x since px is a nonedge. Thus b(α)=0. But [every side edge from a 226 positive to either of the two common caps has a negative triangle partner](../../unpublished-neighbor-sieve/shared-norm-18/u226-positive-pair.md). Contradiction.

Put D_B=Σ_{v in B}d_v and K_B=1+D_B+3f, precisely the norm-36 marking s(−f) in the cited height theorem; K_A=K_B+f=s(f). The values of K_B are 1 on B, 0 on A, and 1−i on the exterior. The one-field sum b·1=−22, b·D_B=−56+36=−20 and b·f=1+8=9 give b·K_B=−15. Therefore
~~~
W=b+K_B=b′+K_A,     charge(W)=2,     ||W||²=26+36−30=32.
~~~
On the support of f, W is 1 at x,y, zero everywhere else. Outside it is 1_p−1_R+1−i. There is no +2 or larger: subtracting a station field would give charge one of norm at most 32+23−2(14+4)=19. A value at most −3 similarly gives charge three of norm at most 32+23+2(−21+4)=21<33. At any −2 site z the translate H=W+d_z has charge three, squared norm 35, sum −33 and H(z)=1. Hence its other entries belong to {−1,0}: the sum of H(v)(H(v)+1) is two, already used at z. A second W-double would be at most −2 after translation there, impossible. All W-positives must neighbor z, and in fact are precisely the four zero neighbors of z in H: the charge-three equation at z forces ten negative neighbors and four zero neighbors. This explanation applies also when z has height two, not only to the height-three vertex.

At p these facts exclude k=0; thus k=1 or 2. No R-member has height three, and the total number of negative doubles is t+r_2≤1, r_i=|R of height i|. Summing the charge-two equation (Adj+4I)b=−4·1 over the A shore gives Σ_R i=8+k. Therefore
~~~
r0=8−k+r2,  r1=8+k−2r2,  r3=0.
~~~
If t+r2=0, W is unit (five positive, 27 negative); if t+r2=1, H as above is unit (one positive, 34 negative). To invert an actual receipt at fixed f, use W−K_B,W−K_A; for a 335 receipt first subtract d_z at its unique positive. In either case x and y are W's sole positives on A and B. No uniqueness is asserted after f is forgotten.

## 2. Unmarked blind holes: combined inverse multiplicity two

Fix f,p,x,y. Call R outside D its bright part C, and let h=|D outside R|. It suffices to recover R; the rest of the mothers is fixed. At fixed blind holes two candidates differ by replacement of at most |C|=16−r0≤10 entries of R. If different, the b fields share their entire positive pair p,x, contradicting the half-distance 11 bound. This proves the first, hole-marked inverse.

For different inverses i,j at these same four labels, s(b_i,b_j)=16−|R_i intersect R_j|≥11. Since the blind parts overlap in at least |D|−h_i−h_j, the bright parts obey
~~~
|C_i intersect C_j| ≤ 5−|D|+h_i+h_j.             (*)
~~~
The local rows are:
~~~
t   k   r2   h   |C|        W type
0   1   0    2    9        unit
0   1   1    1    8        double
0   2   0    3   10        unit
0   2   1    2    9        double
1   1   0    1    9        double
1   2   0    2   10        double
~~~
The charge equation at x in b and at y in b′ gives |R intersect N(x)|=|R intersect N(y)|=4+[xy is an edge]. Each such neighbor is bright. The ten exterior neighbors of x have total height 14: the sum over a in A of (Adj²)_{xa} is 14+8·2, with 4·4 paths through B. Their heights are at least one. Thus if t=0 exactly six have height one; if t=1 and x sees z, exactly seven have height one (also two of height two and one z). The identical calculation holds for y. Here both x,y see z if t=1, by the translate in section 1.

* t=0,k=1. A double cannot coexist with another receipt by (*). Two unit receipts must have disjoint C sets, so at x use disjoint sets of at least four of its six height-one neighbors; already **impossible**. Thus in fact this row has combined cap **one**.
* t=0,k=2. Two unit sources have bright overlap at most two, whereas each selects at least four of the six height-one neighbors at x and likewise at y. Their selections intersect in at least two at each of x,y. All such intersections must be the **same two vertices**, necessarily the two common neighbors of x and y (if xy is an edge, only one exists). Thus for three unit sources each pair selects the same two, and beyond them needs at least two of four remaining x-neighbors per source, pairwise disjoint. This rules out three. Two double sources must have entirely disjoint bright sets by (*), and each uses at least three of the six height-one x-neighbors, so at most two doubles. A unit and a double can have at most one bright site in common. If there were two doubles their disjoint selections would cover all six height-one x-neighbors, and a unit selecting four could not meet them both in at most one. If there were two units their x-selections cover the six (sizes at least four with intersection two), and a double selecting three could not meet them each in at most one. This proves the cap two across both banks.
* t=1,k=1. Even two sources are impossible by (*) (bound −1).
* t=1,k=2. Bright parts consist solely of height-one sites and can overlap in at most one. Each takes at least four of seven height-one sites at each of x,y, so two sources share a height-one common neighbor of x,y. These also have z as a common neighbor; hence there is at most one other common neighbor in the entire graph. For three sources every pair must then use that same height-one neighbor. After it there are six available height-one x-neighbors, from which each source needs at least three, pairwise disjoint. Impossible.

For t=0 there are 54 eligible height-one p and 18 height-two p, with at most (9−k)² further x,y choices since neither meets p. The row caps actually give the sharper **54·64+2·18·49=5220**. For t=1,k=1, p is W-positive, hence among the three height-one neighbors of z, and x,y lie among its three A- and three B-neighbors. They cannot be mates in N(z): z is a common cap of p,x, and if x were mated to y on xz the forced negative triangle partner would have b(y)=0. Thus at most 3·3·2=18. For t=1,k=2 there are at most 15·3·3·2=270. This proves the stated 288. These are limits on distinct source pairs per fixed axis, not on 018 axes per 232/335.

## 3. Disjoint and total demands measure different things

For a fixed positive p, on the genuine 226s having this positive join a pair if its half-distance is at most l. The published [local positive sphere bounds](https://github.com/mxym/math/commit/3759e857e44884a5008ba2ae9b4c0e1e598d7b31) give independent set caps K_l=119,42,15 for l=16,17,18 respectively. Turán on the complement gives the minimum number of such near pairs by splitting into K_l balanced cliques. Over all 99 roots the sum counts each pair with one common positive once and each with two common positives twice. There are 2G positive incidences, where G is the true 226 count. Balance all 99K_l bins, or equivalently use convexity, to obtain the lower bound
~~~
r·(2G)−99K_l·binom(r+1,2),    r=floor(2G/(99K_l)).
~~~
On the rank-38 six-marker L+226 palette, N≤500 gives G≥7944, so at l=16,17,18 there are at least 4107, 22716, 77205 root-weighted near pairs. N≤550 gives G≥7660 and the corresponding 3539, 21012, 71525. A half-distance-seven pair cannot have both positives equal and, without genuine 026, its unweighted count is at most [N](https://github.com/mxym/math/commit/dcf2f584eb419f021c868b219e11135fee421e98). At l=16 this gives at least **1804** distinct non-Fano near pairs when N≤500, or **1495** when N≤550. These need not be disjoint: the separately proved **527** and **335** are bounds for disjoint non-Fano near pairs. Neither count says the remaining near pairs must all have half-distance nine.

Run: `python3 -B verify.py` (standard library). The verifier checks all integer row cases and the overlap counting used above, not existence or nonexistence of the entire six-marker palette.
