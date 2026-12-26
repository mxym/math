# Closing D=387 on the five-native-123 layer by a physical Fano / separator price

Zhang, Yongxian.

Scope: rank 38, on both supports of the fourth entry without true 125 (so neither true 018 nor true 026 is present). Here N is the true native 123 population, D the unoriented 016 population, and L=G014/2 the unoriented physical Fano population.

Suppose N=5 and D=387. The [zero-illumination theorem](https://github.com/mxym/math/commit/d8af5c47af2f08891b078eee1e92353bba8c3058) gives E=0 and every native 123 perpendicular to every true 016. Two original 221-coordinate prices give L≥165175/6832>24 and J≥12301/296695>0, where J=49896 a1823. By the exact native [negative-edge/cap inverse](https://github.com/mxym/math/commit/f16b4dad27fd566c492f6efc5c4e187b0bae9905), J counts the negative edges of true native 123s whose triangle cap is actually positive. There is no native 014; the graph-wide ordinary Fano population L need not vanish. Each Y has one negative edge because E=0. Select a genuine native Y whose unique negative-edge cap is positive. Thus the cap-positive root count is exactly one for this Y and L≥25.

We combine three **actual, distinct** inventories relative to this chosen Y:
1. The 30 signed rooted transversal triple slots used jointly by 016 and Fano fields. The cross-family nonoverlap is the [physical Fano hole theorem](https://github.com/mxym/math/commit/2993a24f0fff78b5f88cddfbfef0a2fdfaa159ba).
2. The 27 middle-colored ordered separating slots of [the 393 theorem](https://github.com/mxym/math/commit/2038e1666cfc2bb5167d333d30207142a062f98c). They are jointly valid for Fanos: for a nonadjacent pair p,q on opposite Fano shores, each of the four neighbors x of p in that Fano sees exactly two members of the q-wing, by the Fano complement-incidence table. At x, the rooted triple is p and these two vertices; at fixed p,q,x it is uniquely determined by the **graph**, since the latter vertices are exactly the two common neighbors of nonadjacent x,q. This slot cannot be reused by two fields, within or across families, by the same physical transversal triple nonoverlap as in (1). No ambiguity is hidden by forgetting the mate y. The independent inventories (1) and (2) can be charged with nonnegative coefficients even when they refer to some of the same underlying configurations.
3. Only for Fanos, charge each *unordered nonedge* across both the Fano shores and the Y shores. There are 6·17−36=66 such Y nonedges, since the six positive stations have six negative neighbors each. No two Fanos can use the same nonedge this way: orient each positive at the first endpoint and negative at the second, then apply the [physical Fano nonedge theorem](../2026-12-21-fano-angle-two-share-edge.md). No orientation factor is included.

Use the published 16-station and 14-station cores and necessary Y-color restrictions, with 17,381 and 56,155 labeled restrictions respectively, retaining all physical possibilities. Fano products with native Y are multiples of seven; the admissible products include 0 and both ±7 orientations. The integer verifier contains all profiles and the complete 17 matched-star supply enumeration. Each 016 costs at least 43776, and each unoriented Fano costs at least 38304. The source lower bounds and the star upper bounds use the **same** integer coefficients. After 66 extra nonedges are included in the supply, the actual positive cap subtracts 9228:
```
43776 D + 38304 L + 9228 <= 17907516.
```
At D=387 and L=25 the left side exceeds the right side by **624**. Equivalently D≤352931/912<387. This excludes the whole D=387 endpoint on N=5 in both supports; it does not exclude N=5. Together with the preexisting 393 bound the remaining D range on this layer is 388,…,393 before subsequent refinements.

Reproduce the physical certificate with `node verify.js`. Reproduce the two original-column prices with Python standard library, as in [the N6 proof](https://github.com/mxym/math/commit/512a386358ed44d1fd13eacbd8fdc5478e168c7e):
```
python verify.py source.zip base.py replay.tar.gz joint.b64 H0_directory nine_parent_verify.py
```
Neither verifier runs a numerical optimization.


Both independent cold replays passed. The original-column exact prices were confirmed on every one of the 221 coordinates, and the physical certificate gave the strict 624 excess.
