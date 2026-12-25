# Consequences of no 016 angle eight: slot triples, joint long axes and red triangles

Zhang, Yongxian.

All statements concern genuine physical fields of a hypothetical SRG(99,14,1,2), in **all ranks and palettes**. The input is [the complete matched-cube exclusion](../2026-12-25-all-rank-no-matched-cube-triple/README.md). In particular two distinct 016 lines now have ordinary absolute product at most six: seven and larger than eight were already excluded. This document establishes joint physical restrictions; it is not a rank or graph exclusion.

**The actual 018 angle-ten graph and slots.** Join two unoriented true 018s when their absolute product is ten. The graph is both triangle-free and [quadrilateral-free](../2026-12-24-true018-no-fourcycle/README.md). In a triangle either the three representatives could be oriented to pairwise product −10, making their sum have square 54−60<0, or they could be oriented to all products +10. In the latter case the true 016s x−y and x−z have product eight. Thus every length-two path ends at a distinct nonadjacent pair, and no unordered pair is the ends of more than one such path. With a_j the number of 018 pairs at absolute product j, E=a_10, n the number of lines and d_x their degrees, the cited exact endpoint-angle calculation therefore sharpens to

    sum_x binom(d_x,2) ≤ min(a_0,E) + a_3+a_4+a_5+a_6+a_7+a_8.

Its previous +3Δ term is zero. Also, at a rooted (p,Q) slot with a fixed set of four positive QQ labels there are at most **two** actual oriented 018s with that same signature: a third forces a real matched triple of cubes by [the exact-signature theorem](../2026-12-24-018-same-signature-triples-two-L016.md). This does not bound the total across different QQ signatures by two.

**The 032/034 joint stock loses its mixed surcharge.** In the notation of [the joint high-stock calculation](../2026-12-24-joint-high38/README.md), both C32 and C34 vanish (not just C34=3Δ). For a putative repeated mixed split x+f=y+g at either shelf, the older proof forces x−y=g−f to have square sixteen, with f,g distinct true 016s. This is precisely their forbidden inner product eight. Equivalently the provided finite cross-Gram table with the new angular range removes both cases directly. All previous exclusions (in particular the real quadrilateral at 032 and the forbidden pure 016/016/040 box) remain in force. Consequently, including all pair outputs of 014,016,018 and counting both signs for orthogonal pairs,

    S32 ≤ L32 + W_(16,24,32) + W_(20,20,32),
    S34 ≤ L34 + W_(16,22,34),
    S36 ≤ L36 + W_(16,20,36),      S_s≤L_s for s≥38.

Here L_s is the corresponding inventory of possible physical lines and W counts true four-018 boxes, not bare triples of shell labels. The RHS contains **no extra E term**.

**All actual 020, 022 and 024 split graphs are red-triangle-free.** For fixed oriented q with q²=s, write an 018 splitting as q/2±u. Two splits are red-linked when one complementary axis has square 16. Each such link lifts to a matching between the two pairs of true 018 endpoints, with product +10 down the matching, as in [signed two-covers](../2026-12-24-signed-018-lift/README.md). A balanced red triangle would lift to an actual angle-ten triangle and is now impossible for every s. For an unbalanced triangle in any of the shelves 20,22,24, orient its u_i to have common product −d, d=10−s/4>0. Each u_i has square 18−s/4 and is perpendicular to q. Then

    h=q/2+u_1+u_2+u_3 = (q/2+u_1)+(q/2+u_2)+(q/2+u_3)−q,
    l_i=u_j+u_k=(q/2+u_j)−(q/2−u_k)    for {i,j,k}={1,2,3}

are integral neutral fields, with h²=s−6, l_i²=16 and h·l_i=s/2−4. At s=20 this is a physical Fano×016 at product six, excluded by [the all-rank mixed theorem](https://github.com/mxym/math/commit/2cf704030f112d1dc6918e3f72cdbf996da03fd7). At s=22 it is two 016 lines at product seven, formerly excluded. At s=24 the signed sum gives [a fourth red-linked true split and a forbidden K4](../2026-12-24-signed-018-lift/README.md). No assumption about missing Fanos or the number of decompositions has been used.

For any of s=20,22,24, sum over the actual unoriented q lines on that shelf. Let e_s be the total number of true 018 splits, R_s the total red pairs, O_s the other pairs of splits, and L_s the number of available q axes (one orientation chosen per axis). The following all apply to these **same** inventories:

    2 R_s ≤ e_s + 2 O_s;
    O_s ≥ k e_s − k(k+1)L_s  for k≥0 integral;
    2k R_s ≤ 2 O_s + binom(k+1,2)e_s  for k≥0 integral.

Indeed Mantel gives r≤floor(v²/4) in a v-vertex fiber, so r≤o+v/2, and o≥binom(floor(v/2),2)+binom(ceil(v/2),2)≥kv−k(k+1). Finally, [the red graph is K2,3-free](../2026-12-24-signed-018-lift/README.md), because a positive-gain red four-cycle would give a true four-cycle. In a triangle-free red graph only a nonedge can be the ends of a two-step red path; each has at most two middle vertices. Thus sum binom(d_i,2)≤2o, while the integer tangent gives a lower bound 2k r−binom(k+1,2)v. These are simultaneous restrictions, not three disjoint supplies.

**Binary consequence.** Three distinct real 016 supports cannot XOR to zero. Otherwise (f±g±h)/2 are all integral neutral and their four squared norms average twelve. The nonzero neutral minimum is fourteen; some signed sum must vanish, giving a forbidden 016 angle eight. Combined with the earlier binary Sidon theorem, any five-cycle in the true 018 angle-ten graph must have five different 016 edge labels: the XOR of their supports is zero, so cancellation of repetitions could only leave one or three distinct supports.

Run `python3 -IB check.py` for the complete high-shelf cross-product table and three red-triangle norm and cost identities.
