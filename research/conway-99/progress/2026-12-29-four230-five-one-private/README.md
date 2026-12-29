# A fivefold 230 sum with one positive singleton is impossible if E230=0

Zhang, Yongxian. Assume the rank-38 [unique four-family support](https://github.com/mxym/math/commit/88a79da136b3272e9d5fb6bf2cf1aed84280284a) and that no genuine 230 has a positive edge. In a fivefold unordered decomposition of a charge-four sum of two 230s sharing three positive sites, the [two-singleton case was excluded separately](https://github.com/mxym/math/commit/c477045dabe93a99a26d3ed6112882e0bd3efff8). We now exclude **exactly one** +1 site. The zero-singleton case is not handled by this argument.

**Geometry.** The five δ_i=2x_i−z are mutually perpendicular real −4 fields of squared norm 44. The three +2 roots of z are shared by both parents in every splitting. If z has one +1 site then each splitting uses that site as one fourth positive, and has one other fourth positive at which the other parent is negative (otherwise there would be two +1 sites). Orient every δ_i to take value +2 at this private vertex; at the singleton it then takes −1. Outside the five private sites there are 40 odd sites O (δ_i=±1) and zero sites (all δ_i=0). This follows from norm 44 and the range of the parents; the private sites are different since both (δ_i±δ_j)/2 are unit 022 fields. All such 022s have independent shores by E230=0. Thus, for any i, an odd neighbor of its private site has ith sign **negative** (otherwise one of the two signs for any j≠i gives adjacent positives). No two private sites are adjacent (use their sum 022). The private site for i has exactly eight O neighbors by its ith eigen-equation, and exactly four of these have negative sign in coordinate j for every j≠i by the jth equation.

On O write s⊂{1,…,5} for the negative coordinates. The Gram matrix 27I+J−9A is 63 times the orthogonal projector onto the real −4 space. Distinct vertices of any one signature s are nonadjacent: an O-edge can agree in at most one bit, by the two 022s for any pair of indices. On the indicator of a size-n signature class, subtract the projections onto the five δ_i. This gives 27n+n²−(315/44)n²≥0, so **every signature has at most four sites**.

The allowed signature edges are antipodal or antipodal with exactly bit i retained (write g_i(s) for the latter). They form a triangle-free graph on the 32 signatures. A site's O-degree t≤7 because its neighborhood is seven disjoint edges. Let L⊂s be its adjacent private labels, l=|L|. The number of its O-neighbors of signature g_i(s) is h+1_{i∈L}, h=(t−4)/2, by the ith eigen-equation. Thus t is even; t=0 is impossible since l_i≤1, t=2 needs all five private labels, t=4 requires l≤4, t=6 requires l≤1. At most one site of degree two can occur: two would have all five private sites as common neighbors. The count of neighbors in the antipodal signature is d=t−Σ_i(h+1_{i∈L})=4−3h−l.

**Reduction to six weight layers.** Put β_s=Σ_{u of sign s} h_u. If i∉s there are no private-i neighbors and β_s=β_{g_i(s)}, by balancing the edges with the retained positive bit i at the other end. These relations connect the empty set with all five four-sets, all singletons with all ten three-sets, and the ten two-sets among themselves (disjointness of two-sets on five labels). The full five-set is separate. Thus β_s, by weight w=0,…,5, equals (b0,b1,b2,b1,b0,b5). All except b5 are 0,…,4, b5 is −1,…,4. Denote N_w the number of O sites at weight w, H_w the number of their incidences with private sites, and C_w=binom(5,w). The exact scalar moment ledgers are

    Σ N_w=40,  Σ w N_w=105,  Σ binom(w,2) N_w=110.
    Σ H_w=40,  Σ w H_w=120, H_0=0.

Indeed each δ_i has mass zero, so there are 21 negative ith signs on O; each distinct pair is orthogonal with no private overlap, hence among those 40 exactly 11 have both negative. Each private-i site sees eight negative-in-i sites and four negative-in-j per j≠i. For a retained *negative* bit, g_i takes weight w to 6−w. Balancing all these edges between the 1/5 and 2/4 layers yields

    H1−H5=5(b5−b1),      H2−H4=20(b0−b2).

Subtracting three times the H mass equation from its first weight moment eliminates H3 and gives b5=b1+2(b2−b0). Also H3 is even, since the incidences with a retained negative bit on weight three count both ends of edges and 30 b1 is even.

Let a_w count the total number of antipodal edges across weights w,5−w for w=0,1,2. Write Btot=6b0+15b1+10b2+b5. The antipodal formula gives H_w=4N_w−3 C_w β_w−a_min(w,5−w). Consequently 2(a0+a1+a2)=120−3Btot, and
     
    a0=4N0−3b0,
    a1=a0+4(N1−N5)−10b1−2b5,
    a2=a1+4(N2−N4)−10b2−5b0.

We do not presume equal population for signatures of the same weight: only β is forced constant in each of the indicated connected groups.

**Exact private and antipodal micrographs.** For each actual pair of antipodal signatures there are up to four vertices on each side. For a side of weight w enumerate every multiset of n≤4 vertex types (h,l,d): h=−1,0,1; 0≤l≤w, l=5 at h=−1, l≤1 at h=1, and 0≤d=4−3h−l≤4. Enforce Σh=β_w and allow at most one h=−1. Record the least Σ binom(l,2) for each sorted antipodal degree sequence. These are prospective common-neighbor charges on the actual private sites. Their sum over all O vertices is at most 2 binom(5,2)=20. Next enumerate every zero-one matrix of dimensions n×m≤4×4. Reject only a pair of rows or columns with more than two common ones. Test its two actual degree sequences against the two lists, preserving the minimum private charge for each triple (n,m,#edges). For each w=0,1,2 sum these triples C_w times by integer dynamic programming; no group-symmetry inference removes any choice. Keep an entry if its private charge is at most 20. Finally apply these three tables simultaneously at (N_w,N_(5−w),a_w), requiring the sum of the minimum private charges ≤20. Allowing separate minimum-attaining configurations can only enlarge the candidate domain.

The three occupancy moments alone give 113 weight populations respecting n≤4 and N5≥1 (the actual positive singleton is all negative). The displayed equalities, β domains and full bipartite table retain exactly
    
    N=(1,5,12,14,6,2), β=(1,1,1,1,1,1),
    a=(1,1,10), H=(0,4,8,16,8,4).

**The surviving numbers cannot be realized.** Each of the five singleton signatures has β=1 and altogether they comprise only five sites; therefore each has just one site, of degree six. At a singleton signature only its unique negative coordinate i can supply a private neighbor. H1=4 forces four of those five sites to use it. For each such site h+1_{i∈L}=2 forces two distinct odd neighbors of signature g_i({i})={1,2,3,4,5}. There are only two sites of the all-negative signature, so they have four common neighbors, contrary to μ=2. This exhausts the stated one-singleton shape.

**Cold replay:** python3 -IB verify.py. Only standard library and integer arithmetic. No floating solver, optimization logs or prior checkpoint files are used.
