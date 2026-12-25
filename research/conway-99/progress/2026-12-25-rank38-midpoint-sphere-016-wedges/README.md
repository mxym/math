# The common midpoint sphere and scarce physical 016 wedges

Zhang, Yongxian

On the same rank-38 seven-family face, fix the two disjoint genuine 022 axes and a usable width-22 support U from the [six/one/zero price](https://github.com/mxym/math/commit/dfbc3318d133cea50b5caca6d262f95de90ae206). With its notation, j=m+n+e is a measurable density of the axis pair. The following caps are across **all** positive-root pairs on this physical support, not per root pair.

|j|Earlier physical ceiling (allow a Fano)|New result|
|--:|--:|--:|
|12|49|47; at most four actual parallel Fano edges, and at most eight sites requiring their exceptional degree price|
|13|47|22, or 20 if no genuine Fano is disjoint from U|
|14|46|8|
|15|6|4|

The density-16 ceiling of one and the emptiness at 17–21 are unchanged. For the **whole seven-family face** the total R_(11,11) of true rectangles now satisfies R≤(47/3)L022². At L022≤334/223 (native-123 counts S=0/1) this gives **1,747,710 / 779,087**. With no genuine Fano the old 1936/129 coefficient remains the best one obtained here: 1,674,204 / 746,320. These are rectangle upper bounds, not lower bounds on individual short sources or a complete exclusion.

## Project away two directions shared by every actual point

On the 55 exterior vertices write y=1_P−1_C for a physical midpoint, with two roots and thirteen persistent negatives. Thus y²=15 and y·1=−11. Write k=|N(x)∩U|/2. The [three-set identity](https://github.com/mxym/math/commit/dfbc3318d133cea50b5caca6d262f95de90ae206) gives y·k=2j−44 independently of P. Put S=220−4j and Q=880−18j−H(44,4j), where H(n,s) is the balanced minimum square sum on n integers of sum s. The exterior first moment is S and its second is at most Q. After subtracting the common projections onto 1 and k−S·1/55, all the y lie on a sphere of squared radius **at most**
```
Rj=15−121/55−(2j−44+11S/55)²/(Q−S²/55).
```
The nonzero prescribed centered product precludes zero actual variance in the cases used. For j=12,13,14,15 these rationals are 2372/241, 16130/1783, 6500/811 and 9586/1445. For **any** h selected midpoints, their total unordered squared distances do not exceed h² Rj, by subtracting their mean. Pairwise distances are squared norms of nonzero neutral integral fields. They are even and ≥14. At squares ≤24 all fields are unit, by shifting at a putative double to a charge-one field of square ≤19, below its minimum 21. Thus 18 and 24 are absent here, and a square-14 difference is the unique Fano up to sign.

## A bound on actual parallel Fano edges and a sharper diameter at j=14

For a fixed genuine Fano direction h, no vertex can belong to two physical edges of difference ±h (all y have the same norm). Orient any such distinct edges as z_i−h/2,z_i+h/2; their centers have equal projection along h. Also h is perpendicular to the earlier two common directions. Thus the z_i, after the same projection and recentering, have squared radius at most Rj−14/4. For distinct i,k, z_i−z_k is an ordinary difference perpendicular to h; its square cannot be 14, because that would give a second physical Fano line. Hence the centers have separation squared ≥16, and b such edges satisfy 16 binom(b,2)≤(Rj−7/2)b². This gives respectively 4,3,2,1 at j=12,13,14,15.

At j=12 the older [branching-root degree price](https://github.com/mxym/math/commit/f7f5f73090df385021ce0e126c259897dbdd8094) needs an exception only for a height-three site v that is a neighbor of a branching root in the physical root-pair graph. The previous proof shows its two root pairs form a Fano edge of midpoints sharing the branching root. One such edge can supply at most the two nonshared roots as exceptional sites, because it specifies both physical positive pairs. All other neighbors of branching vertices have height four. The old counting proof hence uses z'≤min(z,2b) instead of z, where z already required that the Fano miss U and that its site have height three. In particular z'≤8. The old global odd/even Fano-site sharing still bounds these smaller per-edge budgets.

For j=14 the actual diameter is at most 28, not just 4Rj<34. Root pairs with a common root already have squared difference ≤16 by the [shared-root theorem](https://github.com/mxym/math/commit/3346f689940ed4daeaa38a8c4c33142524c4f11e). For disjoint root pairs fix their two height profiles among (1,4),(2,3),(2,4),(3,3),(3,4),(4,4). For a proposed distance D=30 or 32, mark which of the four roots lie in the *other* fixed-negative set, t in total. Then c=|C1∩C2|=15+t−D/2. Remove the four roots and partition the 51 remaining sites into both negatives, negative only for the first, negative only for the second, and neither. Their respective sizes are c,13−c−(number of second roots marked),13−c−(number of first roots marked), and the remainder. The k-sums of C1,C2 are 44+K1−2j,44+K2−2j; subtract the specifically marked root heights. Enumerate the k-sum h on the common c sites from zero to 4c (a persistent negative has k≤4), and these two identities and the total S now give all four sums. Their balanced squared sums, plus the exact root squares, always exceed Q or a group is impossible. The verifier tests every one of these finite integers, allowing height up to 6 on the outside-only bin: an exterior k=7 cannot occur for a usable U because all its neighbors would lie in U, inconsistent with the midpoint equation for a fixed zero (it sees no root) as well as either a fixed negative or positive root. Thus no real pair has D=30 or 32. If there were two parallel Fano edges, their straight distance ≥16 would give a cross distance ≥30, so at j=14 there is now at most one Fano edge.

## Each cheap pair has at most one physical wedge; an expensive pair has at most three

Join two of the midpoints when their physical squared distance is 16, calling the resulting simple graph H. For j=13–15 its squared diameter is <42 by the common sphere. We have the following bounds on common H-neighbors, with no finite-rank approximation.

* At a 016 edge, normalize the endpoints as 0 and f. The possible third points have square 16 and product eight with f. The [rank-free C8 theorem](https://github.com/mxym/math/commit/1e2129e2099bbacbb4aa3a357d3d76c440acc454) leaves at most two possibilities g,f−g (the partner f−g always exists as a field once g exists). Their mutual square would be 48, above the diameter. Thus at most one is realized.
* At square 14 even one common neighbor would make two actual 016s have product nine, [already excluded](../2026-12-21-rank38-337-collision9/README.md).
* At square 20 or 22, two common neighbors give two decompositions of the endpoint difference into a sum of two true 016 fields. The [physical quartet uniqueness theorem](https://github.com/mxym/math/commit/858e3c5b43a30b1bde78b431c5cec939b103e317) allows just one unordered decomposition at 022 and at 020 when true 024 is absent. The two orders would give third points of mutual square 64−D = 44 or 42, again too large.

It follows that all pairs of squared distance <26 have at most one common H-neighbor. For any other pair at squared distance D≥26, its common H-neighbors lie on the perpendicular-bisector sphere about the pair's midpoint of squared radius 16−D/4. Two of these neighbors cannot have squared distance <26, because they would themselves have the original two as common H-neighbors. Thus t such neighbors satisfy 26 binom(t,2)≤t²(16−D/4), giving t≤52/(D−12)<4. This is a charge to the actual pairs, not a cap borrowed from an unrelated same-direction count.

In particular H is diamond-free: an edge belongs to at most one triangle. It has e≤floor(h²/4) edges on any h≥4 midpoints. For a direct proof, triangle-free graphs obey Mantel's bound. When a triangle exists, each exterior vertex touches at most one of its three vertices, hence some triangle vertex has degree ≤floor((h+3)/3)≤floor(h/2). Delete and induct, starting with h=4 where five edges would already contain a diamond.

Write q=binom(h,2), z for the number of pairs of square ≥26, and f for a known upper bound on the number of Fano edges. The two independent necessities are
```
beta(2e,h) ≤ sum_v binom(deg_H(v),2) ≤ q+2z,
20q−4e−6f+6z ≤ sum_(i<j)||y_i−y_j||² ≤ h² Rj.
```
Here beta is the balanced minimum of the binomial sum. The lower distance row allows all other expensive pairs at only 26 and all ordinary non-016 non-Fano pairs at only 20. Trying the elementary integers e,z gives no solution at (j,h,f)=(13,23,3),(13,21,0),(14,9,1),(15,5,1). Every larger family contains such a subset, proving all the announced ceilings.

## Global accounting

Use the exact clique/triangle optimizer of the [six/one/zero proof](https://github.com/mxym/math/commit/dfbc3318d133cea50b5caca6d262f95de90ae206); its counting convention and all hypotheses persist. Replace the j=13,14,15 row by the unconditional caps 22,8,4 and truncate j=12's individual z by 8 while retaining its triangle-wide bipartite bound. Every four-clique still has objective at most 55/4 by the earlier proof. The largest triangle relaxation is now 47/3 at densities (12,12,12), compared with 2401/152 previously. This formal optimum and its chosen Fano budgets are not a realized configuration. Without Fano the unchanged 1936/129 maximum is at densities (9,12,12). No lower bound on the number of physical rectangles is asserted.

Run `python3 -I -B verify.py`; no dependencies.
