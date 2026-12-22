# All sixteen-edge pure Hoffman grids are impossible

Zhang, Yongxian

**Theorem.** In the pure three-plus-three K4,4 Hoffman relation for the Conway 99 graph, each complementary pair of within-part five-site classes spans at most thirteen edges. Consequently the sixteen cross cells W cannot span sixteen edges at either old positive-edge sign, for any cell-degree pattern. At twelve W edges each pair of distinct rows, or of distinct columns, has **exactly two** W edges between them. This is a pure-grid obstruction, not an exclusion of every M52, a rank, or the full SRG.

Use the physical pure K4,4 layout, the true123 core, and the established result e(X,Y)<=14 from 85025dd2. The proof below uses no enumeration or linear-programming certificate.

Choose the row part and its three old all-row positives P. Let Q be the three all-column positives, N the seventeen old negatives, and B the thirty five-site vertices carrying a pair of column labels. The old positive-edge count epsilon is zero or one; such an edge runs between P and Q. At all physical sites the number of neighbors in P is at most two (same-side labeled vertices see zero; old negatives and opposite labeled vertices obey the physical pure123 bound). Let X,Y be five-site classes with complementary rows ab,cd; S=X union Y. Both shores are independent. The twenty sites of the other four row-label classes and the three sites P all have zero degree into S. The only remaining 66 exterior sites are W (16), Q (3), N (17), B (30). Put T=N union B. For every vertex write d(v)=|N(v) intersection S| and a(v)=|N(v) intersection P|. For p in Q, each old row-label quota is four, its number of neighbors in P contributes equally to all of them, and p has no W neighbor. Subtracting the complementary sums of these four quotas gives d_X(p)=d_Y(p)=r_p, so d(p)=2r_p. Write rho=sum_{p in Q} r_p.

**The fourteen-edge budget.** Suppose e(X,Y)=14. The SRG common-neighbor identity on the 45 pairs of S gives total pair cost 90-14=76. Interior degrees sum to 28, and the above 66 exterior sites carry 140-28=112 incidences. Hence
    (1/2) sum_{v in S}(d(v)-3)^2 + sum_{v in W,Q,T} H(d(v)) = 5,
    H(t)=(t-1)(t-2)/2.
The identity follows by expanding squares and binomial pair counts. All terms are nonnegative. The interior sum divided by two is at least one, since the ten integers sum to 28 rather than 30. Thus Q and T together have at most four units, even before charging W.

**A lower bound at the 47 T sites.** The a-values on T lie in {0,1,2}. The three pairs of independent vertices in P have six common-neighbor incidences. All six occur in T: W and all row-label classes share labels with P, and no Q sees two P. Thus exactly six T sites have a=2. The total a on T is 42-epsilon, by the three degrees of P and its epsilon contacts with Q. The numbers of T sites with a=0,1,2 are accordingly 11+epsilon, 30-epsilon, 6.

The T sites carry sum d=88-2rho. To see this, X has 70 incident edge ends, of which 14 meet Y, 40-2*14=12 meet W by the two available old-coclique quotas, and rho meet Q. No other row five-site class or P meets X. All remaining ends meet T, giving 44-rho; the same holds for Y. Finally P is disjoint from and anticomplete to S, so common-neighbor counts for the thirty P-by-S pairs give
    sum_{v in T} a(v)d(v) = 60 - sum_{p in Q} a(p)d(p).
For every nonnegative integer d and each a in {0,1,2} one has
    a d + H(d) >= d - 2 * 1[a=0] + 1[a=2].
For a=0 the difference is (d-2)(d-3)/2, for a=1 it is H(d), and for a=2 it is d(d-1)/2. Summation therefore gives
    sum_T H(d) >= 12-2rho-2epsilon + sum_{p in Q} a(p)d(p).

**No possible rho.** If rho<=2, the last bound is at least six, exceeding four. If rho>=5, the three even Q-degrees have sum at least ten and their H cost is at least 6 (the minimum for sum ten is (2,4,4)); Q alone exceeds the budget. If rho=4, Q consumes at least three units (the minimizing degrees are 2,2,4), leaving at most one, whereas T requires at least two. If rho=3 and the Q degrees are not all 2, their cost is at least four (0,2,4), leaving nothing for T, whose lower bound is at least four. If they all equal 2, the Q term sum a(p)d(p)=2epsilon, so the T lower bound is six. In every case there is a contradiction. Since larger e were already excluded, e(X,Y)<=13.

For w=e(W), m W edges between the two rows outside X, the old quota equations give e(X,Y)=12+w/4-m (ba09bb50, 85025dd2). Every row has W degree sum w/2. The three multiplicities incident on any one row therefore sum to w/2; complementary row pairs carry the same multiplicity. If w=16 each multiplicity would be at least 3, but three such numbers cannot sum to 8. If w=12, each is at least 2 and their sum is 6, so all three equal 2. Interchanging the label parts gives the column assertions.
