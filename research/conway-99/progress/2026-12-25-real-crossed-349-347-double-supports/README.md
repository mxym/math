# Without deleting short exchanges: real crossed 349 and 347 fields price independent double-root supports

Zhang, Yongxian

Consider distinct unsigned 50-site supports of physical 337 exchange-25s realized at two positive pairs P,R. The [global two-pair theorem](https://github.com/mxym/math/commit/fcb0e7315d2aa20449a4742b74b47ba4cfc099c7) gives no third pair, and the [classification](../2026-12-24-unrestricted-337-050-repeat-global-016018226.md) gives independent four-root, green (016) and red (018) cases, or a square (priced [separately](../2026-12-25-square-333-226-physical-inventory/)). Here the independent cases are charged without pruning any same-P short pairs.

* A green support charges one actual absolute-charge-three norm-49 field W, oriented with ordinary sum +33 (charge −3), with four +2 roots, 29 positive singles and four negative singles. Its negative sites draw either a four-cycle or two double edges on the root set. The first kind of W pays at most one such support, the second at most two.
* A red support charges one actual absolute-charge-three norm-47 field W, oriented with ordinary sum +33 (charge −3), with four +2 roots, 28 positive singles and three negative singles. According to their root-incidence multiplicities (4,2,2) or (3,3,2), each W permits at most two root partitions. **Per partition** the respective caps are 16 and 12 at every rank, 13 and 10 at rank 38, and five in either case if true 016 is absent.

These bounds price *physical W fields of the indicated shapes*, not every formal point of an unrestricted shell. The separate global inverse [into an unordered pair of actual 444 sets](https://github.com/mxym/math/commit/0b2ae31348f359a8f2f646d26448052e72528402) still gives green ≤H26 and red+square ≤H22; these alternative inequalities are not independent sources of demand. No global upper stock of the W fields or graph exclusion is claimed.

## 1. The crossed field and its actual inverse

Choose an admissible signing δ on the common support X; for either P or R the sources are b_P=1_P−1_Cp−1_(X−) and c_P=1_P−1_Cp−1_(X+) and similarly at R. The zero-site negative set C_P comprises the ten zero sites adjacent to P. Their actual difference f=b_P−b_R=c_P−c_R is a signed-unit 016 or 018, supported away from X. The two crossed sums agree. Write

    W=1+c_P+b_R=1+1_P+1_R−1_Cp−1_Cr−1_X,
    F=C_P∩C_R.

Then W does not depend on signing or on ordering the 337 ends. Its double positives are exactly the independent set S=P∪R; its negative singles exactly F, which has size four or three respectively. Every other positive site misses S. At each s in S the identity A W=6·1−4W shows d_F(s)=2. Every F station is adjacent to at least one root on *each* side of P|R. The field has ordinary sum 33, giving its displayed numbers of positive singles and squared norm.

On the green field f, choose orientation positive at P. Each P root sees four negative f-sites. Their two opposite-neighborhood rows cover all the negative sites except R; conversely the R rows cover all the positive sites except P. The P pair shares two common f-negative hats for 016 and one for 018. The same holds on the other shore. These facts, including that each actual root is isolated inside its own f-shore, follow from the [unrestricted two-pair classification](../2026-12-24-unrestricted-337-050-repeat-global-016018226.md). They can all be required as necessary tests on a proposed f. For a fixed W and partition, set U_P=D_P−f (D=3I−A), then

    Q_P=1−W+U_P,            X = Q_P+(I+A)1_P  modulo two.

Indeed Q_P=D_P−b_P−c_P is the known 444, so U_P=Q_P+W−1. Thus each f can yield **at most one unsigned support**. The analogous U_R=D_R+f recovers the other Q. The positive entries of U_P are +2 at P, +1 at R; in green it has 28 negative singles; in red it has one negative double and 26 negative singles. The red double is the P-pair hat not in f, lying in F. These are precise 238/240 flags, but their raw shell populations need not be used.

For green, four F sites receive eight incidences, all must hit both sides, so these are four mixed edges, counting multiplicities. Every root has degree two. A loopless degree-two multigraph on four vertices is a C4 or two disjoint double edges. There are respectively one or two bipartitions, modulo reversing sides. For red, the eight incidences at three sites must have sizes 4,2,2 or 3,3,2. In the first case the two pair-sites form a matching; in the second the two triple-sites miss distinct roots and the pair-site consists of precisely those two. In both cases there are at most two allowed partitions: in the second case the pair-site must meet both sides; in the first both matching edges must. At each side precisely one of its two common hats is in F (four incidences on three sites all hit at least once). Thus even in red the in-f hat on each side is fixed by W and the partition.

Every S-triple or quadruple neighbor must be one of these F sites. Indeed it sees both roots of at least one side, so is one of that side's two hats. An in-f hat cannot touch the other side, since those opposite roots are isolated in their own f-shore. In green all hats are in f, so all six root pairs have two distinct hats with no triples. For a fixed root the number of exclusive S-wing sites is 14 minus the number of distinct common neighbors it has with the other three roots; equivalently

    8 + Σ_(F-sites containing that root)(number of roots met − 2).

This gives four eight-site wings in green; red has four ten-wings for (4,2,2) and two nine-/two ten-wings for (3,3,2).

## 2. The green core is unique

For fixed W and P|R, f contains the four fixed roots and the two fixed pairs of hats. Outside them it selects two exclusive sites at each root, of sign opposite the root. Two different f would have constant-weight half-distance at most eight. The norm-14 case is impossible: their difference would be a true Fano, with all seven positive sites adjacent to one of the four exterior roots. Every exterior station sees at most one Fano site on either shore, because all same-shore pairs already have their two internal common neighbors (or use the [direct 016 product bound](../2026-12-21-norm16-long-sum-and-unit028-marks.md)). The nonzero neutral minimum is 14, so the distance must be eight. Then the two f have dot product eight and share exactly the eight fixed sites, all with matching signs. By the [matched cube theorem](../2026-12-20-dot-eight-cube/) their common support induces a 3-cube. But in that eight-set each S-root sees only its own two hats: the four S-roots are independent, and the two other hats have its own sign on an independent 016 shore. This degree-two root contradicts a cube. This proves the claimed per-partition uniqueness.

## 3. Red capacities from genuine fields and four wing bins

The red fields at a fixed W, partition and orientation agree on four roots and two hats and select three sites in each of the four exclusive bins, always with fixed sign on that bin. The distance r between distinct fields is the sum of the four half-distances of the chosen three-subsets. Thus r≤12; r=7 is impossible by the same Fano coverage argument (and smaller nonzero values by the neutral minimum). Two real 018s cannot have product nine at any rank ([the angle-nine exclusion](https://github.com/mxym/math/commit/bae7f7c414e2ed78ac92581b54b116fcf463504d)), so r belongs to {8,10,11,12}.

In a family of m, let L be the graph of r=8 edges. Each of its edges is in at most one triangle. At a fixed field f_i the differences θ_j=f_i−f_j to its L-neighbors are true 016s. If j,k are also L-adjacent then θ_j·θ_k=8. The two oriented product-eight partners of θ_j are already exhausted by θ_k and θ_j−θ_k ([all-rank bound](../2026-12-21-norm16-long-sum-and-unit028-marks.md)). The latter cannot be another θ_l: its product with θ_k is −8, whereas the actual products between two neighbors' differences are 16−r≥4. Thus there is at most one common neighbor on an L edge.

For m≥4 this gives |E(L)|≤floor(m²/4). If there is no triangle use Mantel; otherwise each vertex off that triangle meets at most one of its vertices. Delete its three vertices, losing at most m edges, then induct. For m=4,5,6 the remaining 1,2,3 vertices are bounded immediately; for m≥7 the required floor inequality follows directly. Therefore the total pair distance is at least 10 C(m,2)−2 floor(m²/4). In a wing of size n, frequencies total 3m; writing (q,s)=divmod(3m,n), that wing contributes at most [3m²−(n−s)q²−s(q+1)²]/2. The total upper minus the preceding lower bound is negative at m=17 on wings (10,10,10,10) and m=13 on (9,9,10,10), proving the all-rank caps. If true 016 is absent there are no r=8 edges, and already m=6 has upper 148 versus lower 150 on the larger four bins.

**Rank 38.** Test m=14 for the larger wings and m=11 for the smaller ones. The upper distance surplus over 10 C(m,2)−2 floor(m²/4) is 8 or 2 respectively. Therefore L has at least 45 edges at m=14 and at least 29 at m=11. It has no triangle: a triangle would give at most m+floor((m−3)²/4) edges. It is bipartite: if there were an induced shortest odd cycle of length x≥5, every outside station would meet at most floor(x/2) cycle vertices, giving the strictly smaller bound x+floor(x/2)(m−x)+floor((m−x)²/4).

Take a bipartition and assign base distances 8 across, 10 inside. The actual nonnegative surcharges on pairs form a symmetric zero-diagonal integer matrix K, of total unordered weight at most 8 or 2 respectively. In F7 the actual 018 Gram is 3I−K plus a matrix of rank at most two: base within-block products are 1 off diagonal, cross products 3 and diagonal norm 4. The finite Gram rank is at most six by the [original rank-38 theorem](../2026-12-20-rank38-337-seven-common-pair.md).

For any such nonnegative integer K, nullity of 3I−K over F7 is at most floor(weight/2). Delete a vertex of weighted degree at least two; one removed row and column can decrease nullity by at most one, and the remaining weight drops by at least two. If there is none, K is a disjoint union of isolated vertices and unit edges, all nonsingular for 3I−K (3 and 9−1 are nonzero mod 7). Induction proves the claim. The actual Gram must therefore have rank at least 14−4−2=8, or 11−1−2=8, contradiction. This proves 13 and 10 as the respective rank-38 caps.

Run `python3 -B verify.py` (standard library) for the exhaustive negative-incidence table and arithmetic checks. The proofs do not assert attainability.
