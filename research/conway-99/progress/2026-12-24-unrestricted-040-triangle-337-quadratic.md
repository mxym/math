# An actual 040 triangle transfer and a quadratic global restriction on 337

Zhang, Yongxian

Let b range over the B physical charge-three norm-37 fields of a hypothetical SRG(99,14,1,2), each a true 337 with two nonadjacent positive roots and 35 negative stations. All identities up to the atlas specialization below are rank-independent. Write τ_b for its number of negative host triangles, z_b for its number of all-zero host triangles, and a_b for the total number of zero-zero matched pairs in the two neighborhoods of its positive roots. A noncontact pair comprises two vertex-disjoint triangles with no cross edges. For an oriented integral neutral field q of cost 40, write s(q) for the number of host triangles with q=+1 at all three sites. We count actual fields, not pairs of signs modulo reversal. For a triangle T, D_T is the sum of its three station fields; it is +1 on T, −1 at the 36 private neighbors, and zero elsewhere, with charge 3 and cost 39.

**Two exact transfers.** If T is a +1 triangle of q, g_T=D_T−q has charge 3 and norm 39+40−2·21=37, hence is true 337. A positive double would translate to charge 2 of norm at most 20; a negative double would translate to charge 4 of norm at most 44 with a positive pivot, both impossible. In particular g_T vanishes on T. No additional positive coordinate of q can be adjacent to T, since g_T would be at most −2 there. Thus distinct +1 triangles of q are noncontact. Conversely any zero triangle T in a true 337 g gives q=D_T−g of norm 39+37−2·18=40, with +1 triangle T.

If T,U are distinct +1 triangles in the same q, U is a negative triangle for g_T. Reflect to b=−1−D_U−g_T=q−1−D_T−D_U, a true 337 with T and U both negative. The reflection assertion follows from D_U·g_T=−3 and the same norm-37 pivot proof. Conversely a b with two noncontact negative triangles gives exactly q=b+1+D_T+D_U of cost 40 and both are +1 triangles of q. This can be checked using the reflection in U first, and the zero-triangle transfer at T; no unproved existence of a completion is used. Consequently, writing w_b for the number of unordered noncontact pairs of its negative triangles,

    Z:=Σ_b z_b = Σ_q s(q),       W:=Σ_b w_b = Σ_q C(s(q),2).

There are never four such +1 triangles. Otherwise the two genuine 337 fields b_12 and b_34 above would have squared difference 84: each D_i has cost 39 and each two different D_i,D_j have inner product 18 for anticomplete T_i,T_j. But any two true 337s have product ≥−4, hence squared difference ≤82. In particular s(q)≤3 and **W≤Z**. If centers b are restricted to the residual set with no native 028/042 pairs as in 6f44d8c1, each q can supply at most one b: at s=3 the three b_ij are pairwise at native squared distance 42. This restricted statement uses the rank-38 bin deletion but the unrestricted inequality does not.

**Physical quadratic cut.** The negative-triangle contact graph within a 337 has maximum degree two (two outgoing negative edges per triangle; intersecting triangles form an isolated bowtie). See the companion antipodal-38 reflection proof. Thus w_b≥max(0,C(τ_b,2)−τ_b). There are 231 triangles in the host, 14 touching a positive root, and the latter have 0,1,2 negative sites in numbers a_b,8−2a_b,6+a_b. Indeed each root sees ten negatives and four zeros on seven matched pairs, and the roots are nonadjacent. The 217 triangles without a positive have 225 negative-site incidences and 39−a_b negative edges: 7·35−20=225, and the total number of negative edges is (70+20)/2=45 by the 337 field equation. If n_j count these 217 triangles carrying j negatives, then n3=τ_b, n2+3n3=39−a_b and n1+2n2+3n3=225. It follows that

    z_b = n0 = 31−a_b−τ_b.

Combining the two counting identities gives

    Σ_b C(τ_b,2) + Σ_b a_b ≤31B.
    k Σ_b τ_b + Σ_b a_b ≤ [31+C(k+1,2)]B    (integer k≥0).

The second line uses (τ−k)(τ−k−1)≥0 for integer τ. In particular **8 Στ + Σa ≤67B** and Στ≤floor(67B/8). This takes the rank-38 B=100,000 test ceiling to 837,500 even without a pricing of a. This is not an exclusion: the same 138-coordinate relaxation still permits the triangle total to be zero. The earlier physical matching cut Στ≤3B+42L may simultaneously be used as an inequality on the same population, not as an additive demand.

For reference one can use strict equality terms: let Y_i count q with s=i, 1≤i≤3. Then W=Y2+3Y3, Z=Y1+2Y2+3Y3, and 3Y3≥2W−Z. Each three-triangle q also gives three distinct physical antipodal half-distance-17 receipts at rank 38, pairing g_i with b_jk for the opposite complementary indices. Their common difference b_jk−g_i=2q−1−ΣD_T and their sum plus 1=D_i−D_j−D_k has norm 81, giving half-distance 17. A fixed such pair contains T_j,T_k as two shared noncontact negative triangles and T_i as a shared zero triangle. Counting this across q still requires an inverse price: 3Y3 is not automatically a count of distinct physical pairs or lines.

**Coordinates.** In the same rank-38 138-coordinate normalization as the 337 colored cover, Στ=231·344·atom3959 and Z=231·344·atom3702. The input4 raw-dictionary labels are respectively T3,W,(−3,37,1,1,1) and T3,W,(−6,70,1,1,1), obtained by the triangle-chart canonical reductions of (3,37;−1,−1,−1) and (3,37;0,0,0). Normalization is by 231 triangles and 344 ordinary sectors (no C contribution). Thus the quadratic-cut family can be inserted directly as Z−(k−1)Στ+C(k+1,2)B≥0. At B=100,000 the old 138-row relaxation admitted a numerical control Στ=1,300,000 and Z=1,800,000, giving a negative 3,700,000 margin on the k=8 cut; these numerical controls are diagnostics only and not used in the proof.

**Same matching, actual zero-triangle cover.** Let D be the deleted set of size 2L, R its complement of size B−2L, T=Στ_b, T_D=Σ_D τ_b, A_D=Σ_D a_b and Z_D=Σ_D z_b. For each q with s(q)=2 or 3, the s fields g_T are distinct, mutually at native half-distance 21 in the same box. Hence at most one belongs to R. Each deleted (g_T,T) is an actual zero-triangle flag and determines q; no deleted flag is used by two different q. It follows that Y2+2Y3≤Z_D. Since 2W=2Y2+6Y3≤3(Y2+2Y3), we have the useful new residual-set pricing

    2W ≤3Z_D = 3(62L−A_D−T_D).

In the triangle-reflection graph τ_b is the actual degree. The induced graph on R has maximum degree three by the contact/042 argument. Thus T≤3(B−2L)+2T_D, since each edge with a deleted endpoint is counted at least once in T_D. Combining, with no assumption on the deleted population, gives

    4W + 3T + 6A_D ≤ 9B + 354L,
    354L ≥ (4k−1)T − [9+4C(k+1,2)]B   (all integers k≥0).

For the last line use W≥Σ(C(τ_b,2)−τ_b) and integer convexity. For example at B=100000, T≥800000 forces L≥26837 actual vertex-disjoint native 028/042 pairs. The earlier plain degree cut would give 11905 at T=800000. This is a conditional branch, not a claim that T≥800000 is forced. The old row can remain stronger at lower T. All counts here concern the same L and are imposed simultaneously, never added as independent forest demands.

