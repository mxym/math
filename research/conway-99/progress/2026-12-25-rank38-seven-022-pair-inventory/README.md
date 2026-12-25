# At most 18,872 usable pairs of genuine 022 lines over all high exchange-25 supports

Zhang, Yongxian

Assume the last rank-38 seven-family palette {016,020,121,125,127,226,337}. For each projective residue class of actual 022 lines choose one of its two finite orientations and orient every 022 in the class to that residue. It is nonzero since its norm is 22. Let F be the total number of unordered pairs in the same class at real product eight, **with no opposite sign at a common site**. Equivalently their oriented difference is a genuine original/native signed-unit 028. We prove
```
F ≤ 18,872.
3 Σ_{U with at least four root-pairs} binom(s_U,3) ≤ 4F,
so the sum of actual signing triples is at most 25,162.
```
The second inequality is the [cross-support completion theorem](https://github.com/mxym/math/commit/d468ea06158fdf5114887f443d4d76ca588ed62d): its actually used edge stock is a subset of F, and the physical triples determine their supports. We do not multiply the number of 022s by the number of 028s, or claim every eligible edge gives a triple. At most [384 genuine 022 lines and 466 genuine native 028 lines](https://github.com/mxym/math/commit/40bc60b5e833cac51d49154baa84c1cc9ac98b4f) are available. The naive total bound on F was 73,536. This is a necessary inventory upper bound, not an exclusion of the palette; two-signing supports are not counted by the displayed triple sum.

## The nonunit exception ledger

The [whole-palette native correction](https://github.com/mxym/math/commit/b0a7f2b92ee24f0840d5cd2fcc61dc675b88387a) gives at most one nonliteral native 123 b, with no positive edge. When b exists, all nonunit native unoriented square-28 lines have representatives h_p=d_p-b, p one of the six independent positive sites of b. Each has just one double, at p, and distinct such representatives have absolute product 7. If there is no b there are none. This is where S≤1 and the positive-edge conclusion are used. All other native neutral nonzero differences have norm at least 28. Ordinary neutral nonzero fields have norm at least 14; on this support square 18 is absent (all such fields are unit).

Fix an oriented 022 f. A product-eight neighbor giving a nonunit difference requires |f·h_p|=14. Here f·h_p=7f_p−f·b and f·b is a multiple of seven (b is native, f neutral). The genuine charge-one floor 21 applied to b±f of square 45±2f·b gives |f·b|≤12. Up to reversing f this forces f·b=−7 and f_p=1. Write k for the number of positive f sites on the six positive sites of b. On that six-set the sum of f is at least 2k−6, whereas on the 17 negative sites of b it is at most 11−k. Consequently −7=f·b≥3k−17 and k≤3. Each qualifying p gives at most one neighbor: at a chosen line h_p, exactly one of f±h_p can have the same square as f. Thus the number of *nonunit* product-eight edges in any one m-vertex class is at most floor(3m/2). The same bound is automatic for b absent. For the charge-one floor and rank-38 native field conventions see the [six-type replay](../2026-12-21-rank38-six-type-convex/) and the [native square-28 decomposition](https://github.com/mxym/math/commit/5d9bd8c966ed132b47318f22c535c2f2d12754fc).

## Parallel compatible edges create two negative pairs

Within one oriented residue class of m lines all distinct real products are −6, 1 or 8. They are congruent to 22≡1 mod 7. The other candidates are ruled out by the minimum cost of either signed sum (e.g. product −13 gives forbidden square 18), the native floor for the difference (product 15 gives 14), or equality.

Group the F_m compatible edges by their unoriented native difference line. Fix the direction α of one such genuine 028 line. Its k pairs have endpoints
```
x_i = v_i+α/2,    y_i = v_i−α/2,
v_i·α=0,          ||v_i||²=15.
```
No two such edges share an endpoint: the high and low endpoints have opposite products ±14 with α, and a high (or low) endpoint uniquely determines its partner. For i≠j the two products v_i·v_j±7 must both be in {−6,1,8}. Hence v_i·v_j=1. In particular x_i·y_j=x_j·y_i=−6, while β=x_i−x_j=y_i−y_j has native square 28 and is orthogonal to α. Each unordered pair of parallel edges thus charges the two *different* unordered negative pairs {x_i,y_j} and {x_j,y_i}. The difference across the first diagonal is α+β and across the second is α−β. The horizontal difference need not itself be genuine.

## For one negative pair, at most twenty charges

Fix one unordered same-class product −6 pair, order it x,y once and put z=x−y of native norm 56. A charge determines a split z=α+β into orthogonal native square-28 legs. At least one leg, say α, is compatible, in this precise sense: x−α and y+α are genuine 022s compatible respectively with x and y. We count unordered splits of the **fixed vector** z; the signs of its legs, once their lines are specified, are fixed by their positive product 28 with z. For a specified split and a designated compatible leg the two other corners are x−α and y+α, leaving no other source. Thus each split gives at most two charges, even when both legs are compatible.

Write each split as z/2±t_i; t_i²=14 and t_i·z=0. For two *distinct* splits, the two differences t_i±t_j are nonzero integral native fields of squares 28±2t_i·t_j. Both squares are at least 28, so t_i·t_j=0 and both differences have native square 28. Among all the legs at most one can be nonunit (distinct nonopposite legs have product 0 or 14). Also at most one of all the lines t_i±t_j, i<j, can be nonunit: orthogonality of the t_i gives distinct lines with absolute mutual products 0 or 14, whereas two different nonunit lines have absolute product 7. If there is a nonunit leg then *none* of the t_i±t_j can be nonunit: their products with that leg are 0 or ±14, and they cannot be the same line since they are orthogonal to z. These statements concern actual integral differences even if the t_i are half-integral.

Let a be the number of same-sign overlaps of x,y and b=a+6 the number of opposite-sign overlaps. Hence 0≤a≤8, and there are exactly 61+2a points outside the union of their two supports. On the b opposite sites, orient α as a designated compatible leg. From compatibility at the corners its coordinate is either 0 or the sign of x. The other leg is respectively twice that sign or once that sign. On a site occupied by exactly one endpoint both legs are either zero or that site's signed difference, and at a like-sign overlap α=β=0 (the compatible transitions x→x−α and y→y+α impose opposite inequalities). At the other zeroes of z, namely outside the entire union, α=−β is zero or a unit entry. Thus the sole possibility for a nonunit leg is a double at an opposite-sign overlap. Call the cancellation set of this split the outside sites where α=−β≠0. The equation α·β=0 shows it has size b if both legs are unit, or b−1 if a leg is nonunit (exactly one double). On this set t_i is ±1.

If two cancellation sets meet, one of t_i±t_j has a double there. In the all-unit-leg case there is at most one such pair/sign, and at most one such site because its field has only one double. In the case of a nonunit leg the cancellation sets are completely disjoint by the preceding paragraph. In either case l splits occupy at least lb−1 outside sites. Therefore
```
l ≤ floor((62+2a)/(6+a)) ≤ 10.
```
This is the source of the factor twenty, after the two choices of charged leg. Distinct negative pairs need not have disjoint inventories; we only sum their individually bounded inverse multiplicities.

## Integer count over all classes

Let q=binom(m,2), n_− the number of product −6 pairs, P the number at product 8 including the nonunit exceptions. Since the oriented sum of these m true fields has nonnegative real square,
```
0 ≤ 22m+2q+14P−14n_−.
```
Put h=floor((11m+q)/7). From n_−≤q−P, n_−≤P+h and F_m≤P≤F_m+floor(3m/2),
```
n_− ≤ min(q−F_m, F_m+floor(3m/2)+h, floor((q+h)/2)).
```
In the parallel-edge bins the number of charges is Σk(k−1). For F_m genuine compatible edges spread over at most 466 genuine difference lines, insert unused bins of size 0; convexity of k(k−1) gives the minimum at the balanced split. Writing F_m=466u+r, the necessary inequality is
```
466u(u−1)+2ur ≤ 20 n_−.
```
The standard-library checker tries every 0≤F_m≤q for each 1≤m≤384. The maximal allowed for m=384 alone is 16,416; it is **not** enough to assume a single class. Integer dynamic programming maximizes the sum of the class allowances over every partition of every total stock ≤384, giving 18,872. This last relaxation can spend all 466 available lines separately within each class, so it does not require an unjustified independence assumption. Its formal extremizers need not be realizable.
```
python -I verify.py
```

## How much 337 stock can these highly repeated supports actually carry?

At each U with m≥4 positive pairs and s signing lines one has m≤5, s≤8. The Cartesian-product description gives exactly two 337 endpoints per positive pair and signing line, so U contains at most 10s distinct 337s (and at most that many incidences even if there are coincidences). Each costs binom(s,3) from the preceding **one global** budget of 25,162. Maximizing the total 10s over this integer budget gives:

| Supports being counted | Maximum 337 incidences summed over such supports | Distinct actual 337s that occur on none of them, at least |
|---|---:|---:|
| m≥4, s≥6 | 75,480 | 20,844 |
| m≥4, s≥7 | 50,270 | 46,054 |
| m≥4, s=8 | 35,920 (at most 449 supports) | 60,404 |

This uses the independently established global lower bound G337≥96,324. Counting one 337 on several qualifying supports overcounts rather than undercounts their union; the last column is consequently a valid conclusion about distinct graph fields. The complement includes both less repeated supports and fields not arising in this exchange-25 construction.
