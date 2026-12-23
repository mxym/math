# Negative-triangle contact forces lost 337 endpoints

Zhang, Yongxian

Use all B true charge-three norm-37 fields on an SRG(99,14,1,2); no missing type is assumed. The rank-38 138-coordinate specialization and retained colored-cover repeat bound enter only in the last paragraph. Write t_b, z_b for the numbers of negative and zero host triangles of b. Let d_b count its positive roots p at which the four zero neighbors fail to be independent, and a_b count all zero-zero matched pairs in the two root neighborhoods. Each root has four zeros and ten negatives on seven mate edges. Thus d_b is exactly the number of lost 337 endpoints, not the number of zero edges; d_b ≤ a_b ≤ 2 d_b, d_b∈{0,1,2}. Write T=Σt_b, A=Σa_b, D=Σd_b.

**Negative geometry.** At a negative site the number of negative neighbors is two plus the number of positive neighbors. For any all-negative triangle S, g=−1−D_S−b is true 337 (antipodal-38 reflection theorem, 0a0a3176). Each positive of b touches S just once, since a missed root would give height −2 in g, and an exterior site cannot see two adjacent sites of S. The number of negative edges leaving S is therefore two. Their exterior endpoints are distinct and both are positive in g because D_S=−1 there; hence they are nonadjacent, since every true 337 has nonadjacent positives (2026-12-20-unit-26-37-transport.md). Two negative triangles of b cannot intersect, since the two exterior endpoints for the first would be adjacent members of the second. Also they cannot be disjoint and joined by two edges for the same reason. In particular the triangles are disjoint, each uses a different negative neighbor of either chosen positive root, and t_b≤10.

Join two negative triangles when they have one cross edge, and let c_b count these unordered contacts. Each negative triangle has only two exterior negative edges. Hence c≤min(t,C(t,2)). The negative graph of b has exactly 45 edges. Its edges incident on the union of the negative triangles number 3t+2t−c, so c≥max(0,5t−45). For every ordered contact (S,U), the reflection g of b in S is positive at the vertex of U touched by S and is zero at the other two vertices of U. These form a zero-zero mate pair at that positive root of g. For fixed (b,S), its different contact partners give different bad roots of g, since the two exterior negative endpoints are distinct and all the negative triangles of b are disjoint. Since (b,S)↔(g,S) is an involution on all marked negative triangles, this gives the global inequality

    Σ_b(2c_b−t_b d_b) ≤ 0.

**The second, independently compatible local charge.** Use the 040 signed-triangle bijections in 667808d4 and 7d6f55ad. Write w_b=C(t_b,2)−c_b for its noncontact pairs; z_b=31−a_b−t_b. Each oriented raw040 q with s positive triangles (s=1,2,3) gives one zero flag at g_i=D_i−q per positive triangle, and one noncontact-pair flag at b_ij=q−1−D_i−D_j per choice of two. Both are bijections on marked events. In the s=3 class the involution q'=1+D_1+D_2+D_3−q exchanges these roles pointwise at each b: b_ij(q)=g_k(q') for the complementary k, their zero flag is the kth triangle. Thus the number h_b of s=3 pair flags at b equals its number of s=3 zero flags. Write o_b=w_b−h_b for s=2 pair flags, i_b for s=2 zero flags at b, and l_b=z_b−h_b−i_b for s=1 zero flags. These are nonnegative integers and Σi_b=2Σo_b. Set

    x_b = w_b−z_b = C(t_b+1,2)+a_b−31−c_b
        = o_b−i_b−l_b.

Pointwise (x_b)_+≤o_b, so Σ(x_b+(x_b)_+)≤Σ(2o_b−i_b−l_b)≤0. Dropping c_b down to its upper bound t_b in this monotone function and using integer tangents recovers 13T+A≤107B (alternatively check 13t+a−107≤y+y_+, y=C(t,2)+a−31 for 0≤t≤11, 0≤a≤4).

**Integer prices and resulting cuts.** For all t=0,…,11, d=0,1,2, d≤a≤2d and max(0,5t−45)≤c≤min(t,C(t,2)), put x=C(t+1,2)+a−31−c, v=x+x_+, k=2c−td. The companion standard JavaScript exhausts this small integer box and certifies

    13t−94 ≤ 6d+k+v,        135t−1089 ≤2k+9v.

The box conservatively includes the unused t=11 row. Summing gives, simultaneously,

    6D ≥ 13T−94B,             15T ≤121B.

At B=100,000 this gives T≤806,666 without any absence. When T≥800,000, D≥166,667 and at most 33,333 good 337 records remain. The unrestricted 026↔337 cap theorem (2026-12-20-unit-26-37-transport.md) gives A+2B_1≤4N026, where B_1 counts 337s with a zero common neighbor of their two positive roots, and N026 counts oriented true 026s. Therefore 13T≤94B+24N026−12B_1. In that numerical window N026≥41,668 since N026 is even; if N026=0 then D=0 and 13T≤94B, excluding all T>723,076 at B=100,000. These inequalities exclude a parameter range, not rank 38.

**Same retained ledger.** With M'_N actual retained neutral records and O' all occupied slots, R'=M'_N+2B−D−O' exactly: 337 records are not removed by the neutral 026 pruning. If the published rank-38 lower bound is R'−B≥L_R, then M'_N≥L_R+D−B+O'. In particular L_R≥ceil(2985.75+5N016/4+5N026/8+B/16) and ≥2988. At B=100,000,T≥800,000 the necessary M'_N≥101,946+O' follows. The number O' is not assumed equal to 55,440, and one must not add forest bounds on different edge sets. In the original 138 coordinates T=231·344·atom3959, Z=231·344·atom3702, A=31B−T−Z.

Fresh independent V8 replay checked all 366 local integer configurations, including all equality cases. The whole-graph cut uses exactly the same retained-slot ledger described above.

