# No four genuine 125 fields on a fixed positive two-edge matching

Zhang, Yongxian

At rank 38 with no genuine 018 or 230, **a fixed induced positive 2K2 supports at most three genuine 125 fields**. No absence of 026 or 228 is needed. In particular this applies to both fourth-entry supports without 230. The marking is four fixed positives consisting of two disjoint edges and no others; it is **not** a bound three on a signed square or on an arbitrary positive pair. If no 228 is present either, every actual three-field key injects into an unrooted genuine 131, with full reconstruction from that one field.

## Physical accounting on the fixed four positives

Use the [positive-shore reconstruction](https://github.com/mxym/math/commit/cc258a4f876ac10a7714dcfbf5b8183433e0068c). Write S for the four matched positives. Every one has seven negative neighbors. For h(v)=deg_S(v), the sum of binom(h,2) is 2 binom(4,2)−2=10. The 18 negatives have total S-height 28; since h<=1+binom(h,2), equality forces each negative to have height one or two, and all ten double witnesses are negative. There are no height-three or higher sites anywhere. Write X for the ten height-two points. The 32 single-witness vertices outside S comprise four wings L_s (eight per s): each s has one mate in S and five X neighbors, namely the cap of its matched edge and the two different common neighbors for each cross nonedge. Write L for all wings, and Z for the remaining 53, of height zero.

For any one field f the positives are S plus a set O_f of three isolated positives in Z, and the negatives are X plus T_f, consisting of two points from each L_s. Distinct fields have disjoint O_f: sharing another positive would give five common positives containing both edges, which determine the field by the cited theorem.

Put e=e(X), b_f=e(X,O_f). For o in O_f, it misses all four S, so the eight incidences from o to the S roots via common neighbors give 2 d_X(o)+d_L(o)=8. Its six negative neighbors are all in X union T_f, so 6<=d_X(o)+d_L(o)=8−d_X(o). Thus d_X(o)<=2 **using the actual negative-shore requirement**, not just the common-neighbor budget. At x in X, the 125 equation d_P=2+d_N gives d_(O_f)(x)=d_X(x)+d_(T_f)(x). Since the whole negative shore has exactly 3+2=5 edges, these identities yield
```
b_f = 2e + sum_{t in T_f} d_X(t) = 5+e−e(T_f) <= min(6,5+e).
```
At x in X its two adjacent and two nonadjacent S roots give six common-neighbor incidences. Its two S neighbors already contribute two, so d_L(x)=4−2d_X(x). Consequently sum_L d_X(t)=40−4e. At t in L its one adjacent and three nonadjacent roots give seven incidences, of which its S neighbor accounts for one; hence 2d_X(t)+d_L(t)=6 and d_X(t)<=3.

## True paired outputs and the unused-wing price

For distinct f,g on S put u=|T_f intersect T_g|. Their dot is 14+u and delta=f−g is signed-unit neutral of squared norm 22−2u, so u<=4 by the neutral floor. If D_S=(3I−A)1_S, the field W=D_S−f−g of charge two is also signed-unit: it vanishes on S and X; on t in L it takes −1 plus the number of the two T packets using t; on Z it takes −1 on the disjoint extra positives, zero elsewhere. Hence its only positives are exactly the u common T sites, and its norm is 22+2u.

The possibility u=1 would give a genuine 224, [impossible at any rank](../2026-12-26-230-shared-square-root-inverse/mixed121.md). Indeed its one positive z has eight negative neighbors; their negative degrees are one whereas all fifteen other negatives have negative degree zero. The eight are four matched pairs in the link of z. Each of the other fifteen negatives sees two of the six remaining link vertices, a different nonmatched pair for each: only binom(6,2)−3=12 such pairs exist. Also u=2 would give a true 018 delta, and u=4 a true 230 W. Only u=0 or 3 remain. In the latter case delta is a genuine 016 and W a genuine 228.

On any chosen subfamily join pairs with u=3. Two different such neighbors g,h of f give two different unoriented 016 differences (opposite differences through f contradict equal norms of all three distinct fields). Their ordinary product is (16+16−||g−h||²)/2, hence 5 or 8. These were excluded [at five](../2026-12-26-unrestricted-zero-edge-angular-five/) and [at eight](../2026-12-25-all-rank-no-matched-cube-triple/). The near edges therefore form a matching. Suppose four fields coexist and let k<=2 be the number of their near pairs. Exactly 3k wing sites occur twice and none occurs thrice; since there are 32 wing occurrences across 32 sites, exactly 3k are omitted. It follows that
```
sum_f b_f >= 8e + (40−4e)−3(3k) >= 22+4e.
```
For e=0 the four actual upper prices total at most 20. For e>=1 they total at most 24 while the lower price is at least 26. This proves the claimed cap.

## Three separated fields pay a uniquely reconstructed genuine 131

Consider three fields on S with all u=0 (in particular, every triple in the same domain if genuine 228 is absent). The eight omitted wings have total d_X at most 24; the two sides of the same price now give 16+2e <= sum_f b_f <= 3 min(6,5+e). Thus e=1, each b_f=6, all eight omitted vertices M have d_X=3, each selected T_f has e(T_f)=0, and every o in O=union O_f has d_X=2. In particular d_L(o)=4 and all four are in its own T_f: together with the two X neighbors these are its required six negatives. Also each t in T_f is adjacent to at least one O_f since it sees one S and needs at least two positives.

The actual field Y=D_S−sum f has charge one, is +1 on X, −1 on S union M union O, and zero elsewhere. Thus it is a genuine 131. Every m of M has d_L=0 by the wing equation. Each o in O has d_X=2, hence no negative Y-neighbor by the charge-one equation d_P=2+d_N at a negative. The negative graph of Y is exactly two copies of a double star with two leaves at each end, and nine isolated vertices: the four S centers are matched, each has two unused wings in M, and O provides the isolates. Thus Y itself recovers X (its positives), S (degree-three negatives), M (degree-one negatives), and O (isolated negatives).

In the physical bipartite graph between O and L minus M each O_f triple is adjacent only to its own eight T_f vertices; all eight have a neighbor. Each of the three O_f sites has precisely four wing neighbors. They must be in one component: a lone separate site needs four wings of its own, leaving at most four for both other sites, which would then share at least four common neighbors (impossible). Three separate sites would need twelve wings. The three connected components therefore recover all three pairs (O_f,T_f) and all source fields. This proves the graph-wide injection of separated triples on positive 2K2 keys into actual unrooted genuine 131 fields with this specific shape; no factor for an ordering or chosen core is needed. It is not a cap on an unrelated square or a full nonexistence proof.
