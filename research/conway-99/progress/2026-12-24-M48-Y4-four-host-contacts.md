# Four-high Y4: the four-host overlap profile, and at most two all-small outsiders

Zhang, Yongxian

This is a necessary condition on the selected rank-42 no-Fano M48/Y4 phase with **four** four-high physical native 22-cocliques, not an exclusion of K=4, Y4, or rank 42. Use the setup of [four high hosts](2026-12-24-M48-Y4-four-high-hosts.md), and the [rank-free three-coclique theorem](../unpublished-neighbor-sieve/shared-norm-18/hoffman-triple-eight.md).

Write C1,...,C4 for the four hosts. The common 444 intersection I consists of p, in all four hosts, and four disjoint triples S_j, where S_j misses host j and belongs to the other three. The 24 O points are missed by all four. On X there are 20 unoccupied sites X0, 9 single sites X_j in each host, and one site X_jk in each of the six pairs. No site in X lies in three hosts. For another actual host D write i=|I∩D|, o=|O∩D|, and l=# old hosts with |C_j∩D|=1. The other intersections are 8. Call h the number of high 444 marks of D. Opposite-pair equality gives h∈{0,2,4}, and no fifth four-high host exists. Thus o=i+4 at h=0, and o=i−3 at h=2.

| h | l | necessary i |
|--:|--:|:--|
| 0 | 1 | 3 |
| 0 | 2 | 2 |
| 0 | 3 or 4 | 0 or 1 |
| 2 | 0 | 4,…,8 |
| 2 | 1 | 3 or 4 |

All other (h,l) are impossible. Entries are not attainability claims. Enumerate p-membership j=0,1, the four sizes s_a=|D∩S_a|=0..3, and the six bits q_ab=[X_ab∈D]. Set i=j+Σs. By relabeling, take the first l old hosts to have small intersections, i.e. set b_a=1 there and 8 otherwise. Intersection with C_a fixes the number of singleton sites of color a in D at x_a=b_a−(i−s_a)−Σ_b q_ab, which is between 0 and 9. Use x0=22−o−i−Σx_a−Σq_ab∈[0,20]. For every two old hosts with b_a=b_b=8, the three including D meet pairwise in eight, so i−s_a−s_b+q_ab∈{3,4}. These small finite choices produce exactly the displayed necessary table. This counts occupancy controls, not graphs.

**Uniform cap on all-small outsiders.** At l=4 the table forces h=0. Summing the four intersections in the displayed formulas gives x0=14+i+j+Σq_ab≥14, in a pool of 20. For any two such D the intersections within X0 have size at least eight, hence exactly eight; two actual distinct hosts intersect in one or eight only. Consequently both use exactly fourteen X0 seats, their six-seat complements in X0 are disjoint, and they share nothing outside X0. Three such hosts would have pairwise-disjoint six-seat complements and triple intersection 20−3·6=2. This contradicts the rank-free triple-eight theorem. Hence **at most two** of the 44 other physical hosts can meet all four old hosts in just one site each.

**Additional contact with the known native 339.** From [the two-defect field](2026-12-24-M48-Y4-K4-two-defects.md), s=3·1−2Σ1_Ca+(3Id−A)(1_I+e_p) has norm39, charge three, no +2, and either three positives or exactly two positives and one −2. Since its absolute positive mass is at most three, −3≤s·(−1_D)≤23: at most 22 negative entries can be hit, with at most one extra from a double. Independently, summing literal station contacts against −1_D gives s·(−1_D)=−66+2(32−7l)+4·14−7(i+j)=54−14l−7(i+j). Thus every D obeys 5≤2l+i+j≤8. In particular an all-small outsider necessarily misses I, even when there is only one; s·(−1_D)=−2. It cannot exist if s is nonunit, since it misses p, which is one of just two positives, and could contribute negative product at worst −1. In the unit case it must contain both positive sites other than p, and no s-negative site.


The [dependency-free occupancy checker](2026-12-24-M48-Y4-four-host-contacts.py) reproduces the displayed table. An independent enumeration reproduced all six rows exactly.
