# A physical charged field excludes the fifteen-edge complementary five-pair

Zhang, Yongxian

**Result.** In the pure three-plus-three Hoffman K4,4 grid (with zero or one old positive edge), every pair of complementary five-site within-part classes spans at most fourteen edges. As a result, if the W grid has sixteen edges, the three opposite-row-pair multiplicities, and separately the three opposite-column-pair multiplicities, can only be (2,2,4) or (2,3,3), in sorted order. At twelve W edges all six row pairs and all six column pairs occur. No full grid, sign or rank exclusion is meant by this statement.

Start with the actual pure K4,4 layout and the established physical incidence bound that any exterior station sees at most two pure positive stations, and each old negative sees at most two of either positive triple (the pure123 core profiles of c479b72b, b5a0cc74b, and the six-positive types in the W-grid notes). Thus no station outside the opposite positive triple sees more than two members of the chosen positive triple: same-side labeled sites and all W see none. We use no assumptions about automorphisms and no solver certificates.

Let A be the SRG adjacency matrix. The two old positive triples P_A,P_B consist of the all-row and all-column sites; the old true123 field is +1 on these six sites, -1 on the 17 old negatives N and zero elsewhere. It satisfies (A+4I)b=-2·1. Let X,Y be the two five-site classes of complementary row-label pairs ab,cd and put S=X union Y. Both shores are independent. The other four within-row-label classes (20 sites) and P_A (3 sites) share a label with every S vertex, so they have no neighbors in S.

The ten-site avoidance bound of ba09bb50 gives e=e(X,Y)<=15; here is the short argument: with at most 66 exterior sites touching S, their pair cost is at least (140-2e)-66. The ten interior degrees sum to 2e; at e=16 their binomial pair cost is at least 36, and increases by at least 6 with each additional edge. The full pair budget is 90-e by the SRG common-neighbor counts, already too small at e=16.

Suppose e=15. Write d(v)=|N(v) intersection S|, and U for the other 66 exterior sites after deleting the 23 listed non-neighbors. We have the exact nonnegative identity
    (1/2) sum_{v in S}(d(v)-3)^2 + sum_{v in U}(d(v)-1)(d(v)-2)/2 = 1,
because interior and exterior degrees sum to 30 and 110 and their combined pair cost is 75. In particular d(v)<=3 throughout U and at most one vertex of U has d outside {1,2}.

For every old positive p in P_B the contacts in the complementary classes are equal, d_X(p)=d_Y(p)=a_p. Indeed p is outside the four old row cocliques and sees four members of each, has no W neighbor, and its P_A neighbors contribute equally to the four quotas. Add the a,b quotas and subtract the c,d quotas. Thus d(p)=2a_p for these three sites: it is 2 at each except possibly one 0. Write rho=sum a_p, which is 2 or 3.

Let h be half the sum of the four row-coclique indicators minus half the sum of the column-coclique indicators. Old coclique quotas give Ah=-4h. It is integral, with values +2 at P_A, -2 at P_B, +1 at the row five-site classes, -1 at the column five-site classes and zero elsewhere. It has zero sum and squared norm 84. Define
    D=3I-A,    z=1+D 1_S-h.
Since A^2=12I-A+2J, D^2=7D+2J. Computing with sum_S h=10 gives
    (A+4I)z=-2·1,   sum z=-11,   norm(z)^2=233-14e=23.
For example ||D1_S||^2=410-14e, <1,D1_S>=-110 and <h,D1_S>=70. No extension-membership hypothesis about z is needed: all equations concern actual 99 vertex coordinates. Since z is integral, its total positive weight is (sum |z| -11)/2 <= (23-11)/2=6.

The three old P_A sites each have z=-1, so the sum of the signed weights seen by these three sites is exactly 6, with each incidence counted. On the opposite triple z(p)=3-2a_p and the old cross-positive edge count is epsilon<=1. If rho=2, the opposite triple contains weights (3,1,1), using five of the at most six positive units. That triple contributes at most 3 epsilon to positive weight seen from P_A; all other positive sites contribute at most 2, by the two-neighbor cap. The total is <=5, already impossible.

If rho=3 the opposite triple consists of three +1 sites. The rest of z has at most three positive units, so seen positive weight is <=epsilon+6<=7. Thus P_A can see at most one unit of negative weight. But sum_{n in N} d(n)=26: at each of the ten S vertices the old true123 equation gives d_N=2+d_{P_B}, and contacts from P_B number 2rho=6. At an old negative n one has z(n)=1-d(n), so the combined absolute value of its negative coordinates is at least 26-17=9.

At most six old negatives can avoid P_A: by the old true123 equation any such n has at least two positive neighbors, hence sees a pair among the three P_B sites. Those three pairs have only six common-neighbor incidences in total. On this set of at most six sites, the e=15 nonnegative identity permits d(n)<=2 except for at most one value 3; the negative weight hidden there is at most seven. At least two negative units must therefore be seen by P_A, contradicting the upper bound one. This argument does not rely on counting exceptional old core types.

Finally, if w=e(W) and m is the number of W edges between the two rows outside X, the established row-coclique quotas give e=12+w/4-m (derivation in ba09bb50). Opposite row pairs have equal m since every row has W degree sum w/2. As e<=14 we obtain m>=w/4-2. For w=16 all three multiplicities are >=2 and sum to 8; for w=12 all are >=1. Transposing labels proves the column statements.
