# A 022 pair pays once per U; no root triangle and refined width-22 caps

Zhang, Yongxian

Fix the exact rank-38 seven-family face. A width-21 or 22 [root graph at a fixed actual U](https://github.com/mxym/math/commit/3346f689940ed4daeaa38a8c4c33142524c4f11e) has no triangle. At width 22, a U with three antipodal signings has the following maximum counts of real midpoints **across all** positive pairs, improving 55. The table is per physical U, not per residue direction. A Fano not disjoint from U counts in the first column as well: it cannot supply a difference supported entirely outside U.

|t|no disjoint genuine Fano|general seven face|
|--:|--:|--:|
|3|46|50|
|4|43|48|
|5|41|46|

**No triangle.** Suppose the actual root pairs are uv,vw,wu. As every two share one root, the previous theorem forces their midpoint differences to be 014 or 016. Two Fano differences are impossible by uniqueness of the Fano line; just one would give 016 product nine. The three 016 differences therefore come from three disjoint oriented cubes as before. The sign argument now differs from the common-root star case: each of u,v,w is positive in two midpoints and zero in the remaining one. It is a negative-sign site on the cube belonging to the missing midpoint. On a cube the other three negative sites are negative only for the cube's own midpoint; its four positive sites are negative in either *other* midpoint. Thus each external negative set C_i spends 3+4+4=11 cube sites. Outside the cubes the common negative set has size 24−w. For each pair the further shared negatives are the four positive sites on the third cube; their shared root is on its negative shore and sees just three of those four. The root needs six common negative neighbors. At width 22 there are at most five. At width 21 the permanent common negatives must therefore all be neighbors of all three roots, giving even a single pair of roots at least three common neighbors, impossible. This prohibits a triangle of three root *pairs* in addition to the earlier exclusion of a degree-three star.

**Which roots can neighbor a branching root?** At width 22 write k_x=|N(x)∩U|/2 outside U. Every root has k_x≤4 and every root pair u,v has k_u+k_v≥5: they see respectively 10−k_u and 10−k_v of the 13 common negatives, overlapping in just the two common neighbors of u,v. In particular k_x=0 and k_x>4 are ineligible.

Fix a root u with two different partners v_i. As for the [width-20 signed-block accounting](https://github.com/mxym/math/commit/4cf2c5a78108ef833d070bd0eb36e280e576a223), set Z_i=(N(u) outside U) minus C_i, F_i=C_i outside N(u), and s_i=1_{v_i}+1_{Z_i}−1_{F_i}. Now |Z_i|=4−k_u, |F_i|=3+k_u and |s_i|_0=8. The distinct v_i are private (an old root cannot be negative in the other C by the no-double bound). There are no contrary intersections. A 016 difference makes these two blocks disjoint. A 014 difference gives one shared site. In either case the field s_i−s_j at its positive root v_i sees exactly four negatives, since these genuine fields have independent shores. It already sees 8−k_{v_i} members of F_i before cancellation: of the 10−k_{v_i} old external negative neighbors exactly two are common neighbors with u. Thus k_{v_i}=4 in the 016 case, and k_{v_i}≥3 in the 014 case. A k=3 neighbor in the latter case is in the Fano's support (it is a private positive or negative of the difference), disjoint from U.

Call k=4 sites high, as well as the at most fourteen k=3 sites on a disjoint Fano if one exists. The root degree is at most two. Every degree-two root has **only high neighbors**. Hence any component containing an eligible nonhigh vertex is an isolated vertex, an isolated edge, or a path on three vertices with that nonhigh vertex in the middle, except that a nonhigh vertex of degree one must have a degree-one neighbor (so it too lies on an isolated edge). All other components have maximum degree two entirely on highs. In every case twice the edge count is at most twice the available high population plus the eligible nonhigh population: for the three-site star this gives 4≤5. Thus with n_j the whole U-exterior census and z the number of exceptional k=3 Fano sites,
~~~
2E ≤ n1+n2+n3+2n4+z ,  0≤z≤min(n3,14d).
~~~
Here d=0 without a disjoint Fano and 1 otherwise. One does not multiply the fourteen sites by the number of roots or axes.

For a three-sign U use the [eight original classes](https://github.com/mxym/math/commit/20c0b307a14f5d1b0bba084a0d6941f35a50c14f). Their degrees inside U are 4+2r; in each of the four 5-site bins the r sum is t, and in each 6-site bin t+4. On all exterior sites the sum of k is S=204−8t, and the sum of k² is 808−36t−Σ_U r². This follows from 1_U^t A²1_U=12·44+2·44²−Σ_U(4+2r). Balanced integer squares in the eight bins give upper bounds Q=652,600,548 on that exterior second moment for t=3,4,5.

The verifier proves the table by literal rational pointwise majorants. If a+bj+cj²−h[j=3] majorizes p(j)=(0,1,1,1,2,0,0,0) on j=0…7, with c,h,l≥0 and h+l≥1, then
~~~
  2E≤55a+bS+cQ+14dl .
~~~
For d=0 take (a,b,c,h,l)=(4/3,−1/2,1/6,0,1). For d=1,t=3 take (2/3,1/3,0,2/3,1/3); for d=1,t=4,5 take (4/3,−1/2,1/6,1/3,2/3). The resulting floor bounds do not rely on LP feasibility being an attainable graph.

**Global use with actual axis pairs.** Let D_2 be the number of unordered pairs of disjoint genuine 022 axes whose union actually supports a midpoint with precisely two antipodal signings. Let D_{3,t} count such *pairs* with three signings and parameter t. These sets contain genuine physical pairs, not residue pairs or merely pairs at signed product zero. A pair f,g supplies sign-lines f+g and f−g, on the unique support U=supp f union supp g. Conversely two different sign-lines at any eligible U recover their two unoriented complementary axes by half sum/difference. The total k of antipodal signings at that U is independent of the choice of midpoint: every whole-U unit neutral signing is compatible with every actual midpoint of that U. Thus a two-sign U pays one pair, a three-sign U pays three different pairs, and no pair can pay for another U. Writing R_(11,11) for actual rectangles, counted once each, gives
~~~
R_(11,11) ≤ 55 D_2 + 50 D_{3,3} + 48 D_{3,4} + 46 D_{3,5}.
~~~
The respective coefficients improve to 46,43,41 on three-sign U having no disjoint Fano. D_2+ΣD_{3,t}≤binom(L022,2); the same-U triple has already spent three pairs in D_{3,t}, so there is no extra factor of three or number of root pairs. No numerical upper on disjoint-pair stock beyond independent established prices is claimed. Exactly similarly R_(10,10)≤118D'_2+93D'_{3,5}+84D'_{3,6} for genuine unordered 020 pairs, by the cited width-20 result. These inventory rows are not graph exclusions.

Run `python3 -I -B verify.py` for all sign cases, degree charges, moment budgets and rational inequalities.
