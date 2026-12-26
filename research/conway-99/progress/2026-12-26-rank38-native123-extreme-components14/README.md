# The extreme 123 graph: girth six, native 042 stock, and complete small-Hoffman component bounds

Zhang, Yongxian

In original rank 38 let S=C123−99 be the number of genuine native signed-unit 123s oriented to sum +11, J=C222 the native Hoffman 22-block count, T the number of unordered pairs of 123s with ordinary product −12, and P2 the number with product 2. Let D2 be the number of distinct unoriented native 042 axes obtained as differences of the P2 pairs. The [degree-four and overlap result](https://github.com/mxym/math/commit/293ada042165f8996a4885b5710c5675ecf5ffcd) shows that extreme pairs sum to physical Hoffman block indicators, and that distinct neighbors of a vertex are mutually of dot 9. The [native Hoffman theorem](../2026-12-25-rank38-global-hoffman-cap/README.md) shows distinct blocks meet in one or eight. These are all separate from the ordinary or extension-averaged inventories.

**Whole rank:** the extreme graph has no cycles of length 3,4,5 (it may be a forest). Its edges are injectively labeled at each vertex by their native sum H. If Q3 counts difference directions used three times, then Q3≤3S and
~~~
D2 ≥ max(ceil(P2/3),ceil((P2−3S)/2)).
~~~
In particular these directions cannot belong to the 4158+76S native 042 axes with a magnitude-three coordinate. The same bound applies to any subfamily of physical P2 pairs using its own size on the right; for inputs with ternary sums on every triangle, the corresponding differences also have no pure triangle of magnitude three. The existing stock subtractions must not be added a second time.

**Whole fourth entry:** no 018 and no genuine 026 implies J≤5 by the [unrestricted whole-entry 513-histogram theorem](../2026-12-25-rank38-fourth-513/README.md). No other assumption on its palette, 337s or automorphisms is made here. The entire extreme graph is bipartite. Every connected component has at most 14 actual 123s, T≤9S/7, Q3≤S/2 and D2≥ceil((P2−S/2)/2). With J fixed the more precise upper envelopes are:
~~~
J                 0   1   2     3     4      5
component size    1   2   3     6     10     14
mean degree       0   1   4/3   2     12/5   18/7
Q3 per vertex     0   0   0     1/6   2/5    1/2
~~~
The caps describe necessities, not known physical examples. They do not exclude the fourth entry.

## Parity and multiplicity

In a simple four-cycle with fields Y_i let the successive labels be H_1,...,H_4. Consecutive labels differ (H−Y uniquely determines its other endpoint). Then H_1+H_3=H_2+H_4. On taking dot product with H_1, the left is at least 22 while the right is at most 16. At a triangle, two neighbors of the same center would have dot −12 rather than 9.

Along any odd cycle the sum of all mod-two label indicators is zero since each field occurs twice. Remove each label of even multiplicity, and retain one copy of each label of odd multiplicity. This leaves an odd, nonempty set of *distinct* 22-blocks whose symmetric difference is empty. For one block this is impossible. For three, every occupied vertex would be used exactly twice, so the sum of the three pair-intersections would be 33, not 3 modulo 7. For five, a vertex in four blocks has no neighbor in any of the four because they are independent. Its four neighbors in the remaining block (by the Hoffman affine row) would each have odd incidence. Thus multiplicity four is impossible. All occupied vertices would again occur exactly twice; the ten pair-intersections would total 55, not 10 modulo 7. This proves girth at least six throughout the stated rank-38 native setting, and bipartiteness when at most five native blocks exist.

Fix one sign of a 042 difference h, and list all Y_i−Z_i=h giving it. As proved in [the global 042/Hoffman inventory](../2026-12-25-rank38-global-hoffman-cap/README.md), there are at most three such ordered starts (equivalently at most three unordered pairs for the unoriented axis). To recall the key mechanism, Y_i·h=21, hence for i≠j, Y_i·Z_j=Y_i·Y_j−21≤−12 and the nonnegative-integer norm lower bound for Y_i+Z_j forces equality. The starts and ends are disjoint because their h-heights are 21 and −21. Thus three uses give six vertices and their six cross-edges on a six-cycle (the matching omitted is the original dot-two pairs). Any three-consecutive-edge path around that cycle determines the axis from the difference of its two opposite endpoints, even if there are other paths in the full graph: the path is private to this axis. Each triple-used axis costs six such unoriented paths. In a simple triangle-free graph the total number of unoriented simple 3-edge paths is exactly sum over its edges uv of (d_u−1)(d_v−1); the extreme degree at most four and T≤2S give at most 18S. This proves 6Q3≤18S. If directions of multiplicities 1,2,3 are counted by n_i, then P2=n1+2n2+3n3≤2D2+Q3, as claimed.

## Exact finite reflection orbit for J≤5

Label all J blocks H_i. The rank-38 ordinary product b_i=Y·H_i is 4 modulo 7 by the centered native pairing law, and lies between −6 and 17 by the signed-unit footprint. Thus t_i=(b_i+3)/7 is 0,1,2. The edge with label i exists **exactly** when t_i=2: in that case H_i−Y is integral, native, of sum 11 and square 22+23−22=23. It cannot be a negated literal station since no coordinate is −3. The [original native 123 classification](https://github.com/mxym/math/commit/bbf62ce31e254c7a861359fcfc2df1e815011962) makes it a genuine unit 123. Conversely a sum H_i requires Y·H_i=11. For a step at i the new signature is
~~~
u_k = (4 if k=i, else 1+[H_i·H_k=8]) − t_k.
~~~
All active i must be included; an out-of-domain coordinate or more than four active labels discards the entire connected orbit. Escaping a failing orbit cannot rescue another signature already reached from it, since valid transitions are involutions.

The checker covers every labeled graph of one/eight intersections for J=1..5 up to simply sorting its vertices by nondecreasing degree: the loop ranges over all 2^binom(J,2) edge masks and keeps every degree-sorted mask (no unproven graph-class list). For every ternary starting signature it builds the above closure. Missing a feasible J=0 case is avoided by separately recording the isolated vertex.

**No silent state identification.** A walk has an expanded expression sY+sum c_i H_i with s=±1 and integers c_i, initialized to (1,0); a step at i changes it to (−s,e_i−c). The keys retain both s and the angular signature. For these finite cases the checker explicitly certifies that revisiting one key always gives the **same full integer tuple**, not only the same angles. Two different signatures cannot stand for one physical field. Nor can two keys of opposite parity stand for one: that would give an odd closed walk, impossible by the parity proof. This proves the expanded orbit counts actual distinct fields for any genuine input; for unphysical inputs it is only a necessary model.

The exact raw Gram matrix of (Y,H_1,...,H_J) has diagonal 23 then 22s, first-row off-diagonals 7t_i−3, and other off-diagonals one or eight. Check every distinct pair of expanded fields against the actual products {−12,−5,2,9} and require every −12 pair to be an actual enumerated labeled edge (the block list is complete). On the remaining components group all dot-two unordered pairs by difference directions, using squared distance zero with either sign in the Gram matrix, not by coordinate tuples alone. The six-cycle proof ensures a triple-used line is entirely inside one component, so summing the per-component caps gives the global table. Taking the printed maxima does not assert that the formal components attaining them occur.

## The fifteen-field orbit is physically impossible

Before this last step the sole fifteen-vertex isomorphism type from the checker has J=5, all ten distinct block pairs meeting in eight, five fields X_i with signature 0 at i and 2 elsewhere, and ten fields Z_ij with signature 2 at i,j and 0 elsewhere. These are certified over all degree-sorted labeled tables, not asserted from seeing one specimen. The edge labeled H_j sends X_i to Z_ij for i≠j; that labeled H_i sends X_j to the same Z_ij. Consequently W=X_i+H_i is independent of i and Z_ij=H_i+H_j−W. The field W is native, sum 33, square 23+22+2(−3)=39 and obeys AW=6·1−4W. Each block satisfies W·H_i=19.

At a site with block multiplicity d, all five X_i and ten Z_ij are signed-unit. Thus W takes values only −1,0,1,2. A negative site has d=0 (test X_i); a positive double has d=5 (test X_i); any d≥2 has W≥1 (test a corresponding Z_ij). Let a count double sites. There are 3−a negative and 36−3a positive-single sites by the two integer moments of W. If a>0 a double sees neighbor sum −2, requiring at least two distinct negative sites, so a≤1. All ten pair intersections, totaling 80, occur on positive sites. After the doubles are removed, the positive-single sites account for exactly 80−10a pair-incidences. They account for exactly 95−10a block-incidences, since summing the five products W·H_i gives 95, and each double contributes ten. For every integer d, binom(d,2)≥2d−3. Thus
~~~
80−10a ≥ 2(95−10a)−3(36−3a) = 82−11a.
~~~
This forces a≥2, contradiction. Removing this orbit gives the reported caps. No assertion of realizability of the fourteen-vertex template is made.

## Reproduction

Run `python3 -I verify.py`, using only the standard library. The exact local component comparisons and signed integer Gram calculations do not call an optimization solver or rely on floating point. No graph existence or whole-entry nonexistence is claimed.

