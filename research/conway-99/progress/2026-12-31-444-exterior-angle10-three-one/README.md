# Product ten exterior to a 444: three common positives, one common blind

Zhang, Yongxian

Suppose two exterior 024 lines f,g of a genuine 444 have absolute product ten. Orient them so f·g=10. Write P_f,P_g for the two eight-site positive sets and K_f,K_g for the two seven-site blind sets of their true 127 inverses. Then **|P_f∩P_g|=3 and |K_f∩K_g|=1**. In each private part of either support there are seven sites of each sign, including five active and two inactive sites of either sign. The three pairwise crossing-edge counts of the two private parts and their overlap all equal ten. The result applies at every rank and for every palette; it does not exclude this last joint configuration.

**Cross counts and signs.** Put U=supp(f) only, V=supp(g) only and W=supp(f)∩supp(g). Since h=f−g has cost 28 and is exterior to the 444, the [short exterior theorem](../2026-12-31-444-exterior-short-lattice/README.md) makes it signed-unit. Its two shores are independent: the excess formula gives 6−9e≥0 for the common number e of edges per shore. Consequently the overlap is same-sign throughout and |U|=|V|=14, |W|=10. Each of the supports U∪W,V∪W,U∪V induces a four-regular bipartite graph. At every vertex the two cross-group degrees agree; all three cross-edge counts are equal, say k. A vertex of U sees either no vertex in each other group (inactive, blind for g) or one in each (active, height one for g); the same applies in V. Thus internal degrees in U and V are 3 or 4.

The sign split in U is 7:7 or 6:8, since a 5:9 or worse imbalance contradicts minimum three and maximum four. In the 6:8 case every smaller-side vertex has degree four, all six belong to K_g, and they have a common sign on f. Each needs an internal K_g neighbor, because K_g induces P₄+P₃ with no isolated sites. These six vertices cannot supply one another. The seventh member of K_g is outside U and W (all eight larger-side vertices have degree three; K_g misses the g support), so it can be adjacent to at most one of the six: an off-support B site on f has at most one neighbor of either sign. This is impossible. Thus U is balanced, and so are W and V, because f and g have twelve per sign and agree on W. The sum of internal degrees in U is 56−k, so k is even. Exactly 14−k sites of U are g-blind, which gives k≥8; their numbers on the two sides agree. Write p=|P_f∩P_g| and b=|K_f∩K_g|.

**One crossing count.** For x=f or g write s_x=|x|, μ_x=(A−3I)s_x/2−1−1_Z=1_(P_x)−1_(K_x)−s_x/2. The two true 127s are μ_x±x/2 and μ_x²=21. Put d=s_f−s_g; d²=28, its sum is zero, and dᵀAd=112−4k. Since (A−3I)²=21I−7A+2J,
~~~
 ||μ_f−μ_g||² = 7k−49,
 μ_f·μ_g = p+b+(14−k)+10/4,
 p+b = 29−5k/2.
~~~
Nonnegativity excludes k≥12. At k=8 the two integral neutral differences (μ_f−μ_g)±(f−g)/2 have norm squared 14 since d·(f−g)=0 by the sign balance. They are genuine signed Fano fields (the two 127s have all plus sites in Z and minus sites in B, so a difference is signed-unit). Their difference has cost 28, making them two different orthogonal Fano lines, contrary to the [all-rank no-orthogonal-Fano theorem](../2026-12-24-no-orthogonal-fano/README.md). Thus k=10, p+b=4. There are four inactive sites in each private part, leaving only three blind sites per core outside U,V,W; hence 0≤b≤3.

**Four complete coarse partitions.** Use each b=0,...,3, p=4−b. Divide U and V by sign and activity (populations two inactive, five active per sign), W by sign (five each). The remaining 17 sites of B have height at most one on each line; the (0,0),(0,1),(1,0),(1,1) populations are b,3−b,3−b,11+b. Divide Z by P_f and P_g membership; the four populations are 28+p,8−p,8−p,p.

For any center in any class enumerate all possible neighbor-count vectors. The number of B neighbors is six or ten according as the center is in B or Z. At a signed site each 024 needs zero same-shore and four opposite-shore neighbors; away from its support it needs equal counts on both shores given by its height (on Z, two plus the positive-set membership). Choose the two W-sign neighbor counts; this determines the totals to each U and V sign. In either private group the W-degree equals its active bit. In W the W-degree is in [2,4], since its B degree is six and both cross degrees equal four minus that W-degree. A far site blind for either field cannot see W. Distribute remaining neighbors in all ways within each of the seven coarse B groups and among the four Z classes, never counting the center itself. For each of the two positive-eight degrees d_P impose its 127 equation d_P=d_K+d_positive_shore−2−4Y(center) for Y=1_P−1_K−1_positive_shore. The [full two-pole count](../2026-12-31-127-long-two-poles/README.md) also gives d_P=2 at a support site, d_P∈{3,4} on K, d_P≤1 at B-height one, d_P≤2 on Z off P, and zero on P itself. No assumption that the resulting signatures are realizable is made.

Our certificate uses separate B and Z halves of each center star, requiring their counts to agree on the center class and both positive-eight degrees. Class totals, symmetry of edges, and for all pairs of same-part endpoint classes the identity A²+A=12I+2J are imposed. For class sizes c_i,c_j the two-step sum is Σ v_i(v_j−[i=j]) plus the once-oriented direct edge count, equal to 2c_i(c_j−[i=j]). Each half-star multiplicity is between zero and 99. For the three excluded b values the printed integer y satisfies
~~~
    −y·rhs + 99 Σ_columns min(0,y·column) > 0.
~~~
This forbids all actual graphs in these three cases. The b=1 relaxation is not asserted feasible as a graph, nor excluded here. No floating-point solver is required to verify the result.

Run `python3 -IB verify.py` in this directory.
