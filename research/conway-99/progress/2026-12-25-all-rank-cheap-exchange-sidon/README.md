# All-color cheap exchange squares commute: physical N, cube stock and true 230 color matchings

Zhang, Yongxian

**Any rank, all genuine palettes.** In a fixed positive-pair fiber of true 337s let C=E7+E8 count all cheap unordered exchanges and let d(v) be the degree in the cheap graph. N is the number of distinct genuine short pairs (radius at most 18), not the number of walks. For sums over whole-graph populations write B for the number of true 337s. Then
~~~
 sum_v binom(d(v),2) ≤ E9+...+E14+2E15+2E16;
 2(N−C) ≥ sum_v [d(v)(d(v)−1)−floor(d(v)^2/3)];
 4 C² ≤ 3 m N     (fiber size m);    4 C_global² ≤ 3 B N_global.
~~~
If U18,U20 are the global numbers of genuine unoriented 018,020 axes, put K=max{k≥1: 3 binom(k,2)≤U18+U20}. There is also
~~~
 2(N−C)+2K E24 ≥ sum_v [d(v)(d(v)−1)−floor(d(v)^2/4)].
~~~
With no 018 or 020 assumed absent, this supersedes the particular H8-only multiplicity charts of [34fdb80e](https://github.com/mxym/math/commit/34fdb80e42a96b2bf1fff7a787f198ddd4f4a89b). Those finite maxima are still valid ceilings for their separate relaxations, not the best actual multiplicities. The upgrade uses an already published all-rank Sidon theorem, not a new enumeration of the earlier 016 proof.

## The direct Sidon transfer

The [signed and binary Sidon theorem](../2026-12-24-all-016-sidon/README.md) states that the union of **actual Fano and 016 supports** is binary Sidon: the XOR of two different supports identifies their unordered pair. At a middle vertex of a nonreturning cheap walk a,b,c the two supports are distinct, since a switch on a specified support is just bitwise complement there (all fields are binary off the same positive pair). Its root XOR a⊕c is their XOR. Thus every second walk with the same physical endpoints must take exactly these supports in the opposite order. For completeness the signed neutral field on any one such support is unique up to sign: half the sum and half the difference of two alternate signings would be integral neutral on complementary parts of its at most 16 sites; if both were nonzero the smaller would have square ≤8, below 14. In traversing opposite edges of the square the sign change therefore cannot reverse on only the overlap with the other support. For two distinct supports this forces their support intersection to be empty, and the two steps commute physically. Conversely disjoint incident switches complete the whole square, since their signed sum gives a real integral field with the same two positives and 35 negatives. Any physical pair admitting two middles admits exactly those two.

Different Fano supports cannot be disjoint by the [all-rank orthogonality exclusion](https://github.com/mxym/math/commit/a00dc81a96d0fcedc78604fb3ce306c58bd49415). Hence the only possible two-middle diagonals are mixed width 15 and double-eight width 16. All remote endpoints of nonreturning cheap walks have radius 9..16 by the [cheap triangle theorem](https://github.com/mxym/math/commit/ab88ceb44b107daa71866eef349b4fce9bfa4a1b). This proves the first row. A used double-middle diagonal is counted twice in the walk sum and once as a genuine noncheap short pair.

## Disjoint directions and inverse cube stock

On the d(v) incident physical directions put an edge when their supports are disjoint, giving J_v. Every disjoint family gives all binary toggle combinations as actual fields, keeping its signs and roots. Four disjoint switches would give a same-positive radius ≥28, impossible: ||a+c−D_P||²=94−2r, charge four, square at least 44. Thus J_v is K4-free. Its edges count precisely the wedges admitting a second middle. Therefore
~~~
 N−C ≥ sum_v [binom(d(v),2)−|E(J_v)|/2].
~~~
Turán gives |E(J_v)|≤floor(d(v)^2/3); summing d(v)^2≥4 C²/m yields the first quadratic. Applying Cauchy again across different P gives the whole-graph quadratic.

Every triangle of J_v completes a physical 3-cube, counted at exactly eight vertices. If one direction were Fano, the other two would be eights, and their simultaneous toggle of width sixteen would form a Fano rectangle, contrary to [width at most thirteen](../2026-12-21-337-fano-rectangle-width.md). Every actual such cube thus has four body diagonals at radius 24.

Fix one physical diagonal a,c at width 24. Every full all-eight cube with this diagonal determines an unordered partition of its 48 switched sites into three physical 016 supports; orientations normalized from a agree on all cross intersections. Distinct partitions cannot share a block: after removing it the two remaining signed summands have unique decomposition by the signed 016 Sidon theorem (equivalently the two remaining XORs already suffice). Consider any two different partitions. Each of the three blocks on the first side has size 16 and meets some opposite block in at least six sites. No cross intersection exceeds seven by the [all-rank true 016 angle bound](https://github.com/mxym/math/commit/4bb935c3e54cd4da7ce2c55e4407d96ceafb1f89). For any overlap of size six or seven the signed difference of its two normalized true 016s has norm 20 or 18 and is a genuine unit: their signs coincide on the overlaps. These are different **unoriented physical outputs** across the at least three pairs and across every pair of these partitions on this diagonal. Indeed the signed-Sidon property recovers the two unoriented summands, and no block can lie in two partitions of the same diagonal. Thus 3 binom(t,2)≤U18+U20 for the actual number t of cube completions of this diagonal. This is per diagonal, not a global charge of every cube to a distinct 018 or 020. Consequently sum_v triangles(J_v)≤2K E24 (eight vertices per cube divided by four body diagonals). Removing at most one edge per triangle from each J_v and applying Mantel proves the remaining displayed estimate.

## Distance deficit and bad-only population: genuine consequences

For a fiber or selected subfiber put D=−sum_(i<j)(r_ij−19). Put W=sum_v binom(d(v),2). When one restricts to an arbitrary selected family missing the fourth corner, the upper bound on W and the K4-free double counting stay valid as inequalities (a double-middle pair still corresponds to a real square). The K E24 cube row above uses the **complete** fiber. If all m records are bad there is no seven exchange, by the [all-palette physical Fano midpoint](../2026-12-20-conway-337-common-pair-midpoint/README.md) together with the [bad-source seven prohibition](https://github.com/mxym/math/commit/ab88ceb44b107daa71866eef349b4fce9bfa4a1b). Write c=E8. Let j=9 always, j=10 if 018 is absent, j=11 if also 020 is absent. Write T(n,h) for the sum of binomial pairs when n items are distributed as equally as possible among h bins. At least y=max(0,T(2c,m)−(N−c)) pairs must be *used* doubled diagonals: W≥T(2c,m); with only eights these doubles have radius 16. Hence
~~~
 y≤N−c,     D≤(19−j)N+(j−8)c−(16−j)y.
~~~
Using the [all-rank-38 four-zone D floor](https://github.com/mxym/math/commit/90192cc1292fc874d2fc74e13051d9da7da40d02), sweeping integral c,n gives, in the three regimes:
~~~
 bad family      18        24         30           42
 actual Nbb ≥   27/29/30   55/58/62   93/99/106   197/212/229
~~~
This is a necessary physical population bound if a given original root has that many bads; it does not assert the sizes occur. The rank restriction in this numeric table is inherited from the four-zone input.

## Full-graph actual 230 colors (rank 38)

Color every true H8 edge by its genuine charge-two square-30 midpoint q. At a physical source b the midpoint gives its oriented genuine 127 b−q. The oriented-016-to-127 map is injective [by the original recovery theorem](../../unpublished-neighbor-sieve/shared-norm-18/exclusion.md#every-oriented-norm-16-vector-gives-a-different-unit-labeling-of-type-127), so each real q colors a matching on **all genuine sources**, not merely a bound by all f and q pairs. Let U230 be the number of genuinely used q's (or any upper bound such as all genuine 230s), W8 the total monochrome-*width* eight wedge count, W14 the part with endpoint radius 14. Then
~~~
 2 W8−W14 ≤ (U230−1) E8,    W14≤E14.
~~~
In particular this row uses the actual number of 230 fields and the r14 diagonal cannot be charged twice.

In the normalized six-space where the charged-337 labels have norm 2 and pair product r−19 mod 7, the finite 230 midpoint y of two such labels is their arithmetic mean, by the symmetric midpoint identity. For width eight it has norm 6 and every incident source x satisfies x·y=6; the next source is 2y−x. For a path with real colors q,q',q in succession, let the internal vertices carry labels x,2z−x, z the finite label of q'. Both internal vertices have product 6 with y (the finite q label), implying y·z=6, so (y−z)²=0. This includes two distinct real colors with identical finite label. A two-step path via y,z has endpoint difference ±2(y−z), and a diagonal radius r∈9..16 has native squared difference −2r, hence has isotropic difference precisely at r=14. Thus for a pair of colors with nonisotropic difference, each connected component of its two matchings is a one- or two-edge path. The number of shared vertices is at most half the number of edges in their union. For an isotropic pair it is at most the number of edges. Sum the two inequalities with respective weights two and one. Each edge of a genuine color participates at most U230−1 times and each monochrome-width wedge has one unordered pair of actual colors. This proves the stated count, including U230=0 where E8=0. It doesn't replace the whole-graph 230 stock by a raw shell.

Standard Python 3:
~~~
python -IB verify.py
~~~
The verifier checks the support-change sign elementary case, reproduces the displayed actual bad-subfiber integer floors and validates the finite reflection scalar identity. All graph, inverse and Sidon-transfer arguments above are theoretical.
