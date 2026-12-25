# Three positive pairs at most on any repeated 050 support, and the exact three-cube boundary

Zhang, Yongxian.

In a Conway graph with no genuine 018, 024, 026 or 230 (in particular throughout the last seven-color rank-38 palette), let U be the unsigned support of a genuine exchange-25 pair of 337s with identical positive pair. Then there are at most **three positive pairs on U**, not five. No rank condition is used. In particular every putative four/five-positive-pair support on that seven-color face is ruled out; the earlier conditional [four-midpoint bounds](https://github.com/mxym/math/commit/1f3ed6a8b1e21216b0a1e7858724f8488959e4f1) do not describe actual four-positive-pair examples. This does not exclude supports on one, two, or three positive pairs, the seven-color palette, or the rank.

## The missing restriction: one genuine 016 line lies in at most one hexagon

Fix one neutral signing of U and use the [Cartesian-product realization](https://github.com/mxym/math/commit/751547e7ea217672432a4fe361229d87ee9a7bf4) to take the same negative shore at all positive pairs. Denote the resulting genuine 337 fields by b_i. As in [equidistant fields on the other 49 sites](https://github.com/mxym/math/commit/5c0acf4b3ead608ca0a656427c552a87b77354f6), their disjoint positive pairs P_i are anticomplete (a linked square would supply 230), all real differences b_i-b_j vanish on U and are genuine unit 016s (the only other physical alternative is 018). This part of that argument is rank-free.

For an oriented genuine 016 there are at most two oriented 016s with product +8 at all ranks. The [matched-cubes proof](../2026-12-20-dot-eight-cube/) and [exclusion of the 4+4 deck](../2026-12-20-rank-free-44/) are the inputs, explicitly combined in [the norm-16 long-sum theorem](../2026-12-21-norm16-long-sum-and-unit028-marks.md). If a fourth positive pair existed, f=b1-b2 would have all four partners
```
b1-b3,  b3-b2,  b1-b4,  b4-b2.
```
Their products with f equal eight by polarization. They are distinct: the three vectors b1-bj (j=2,3,4) have real Gram 8(I+J), positive definite. This contradicts the two-partner bound.

## The physical boundary forced by three positive pairs

If exactly three occur, their differences are z_i-z_j on three disjoint signed 8-cubes. This is the full [dot-eight theorem](../2026-12-20-dot-eight-cube/): each cube has four plus and four minus stations, induces K4,4 minus a perfect matching, and the inter-cube edges are sign-preserving perfect matchings between each two cubes. Fix the common sign and numbering so b_i-b_j=z_i-z_j. The six roots P_i are on the **plus** sides of their respective cubes: they have +1 in b_i and 0 in b_j. At the two other plus sites of cube i, b_i is 0 and both other b_j are -1. At every minus site of cube i, b_i is -1 and the two others are 0. No point in these cubes lies in U.

The negative set of b_i outside its 25 moving sites has size ten. Four lie on the negative side of its cube, and four on the positive nonroot sites of the other two cubes. Hence precisely **two exterior stations are negative for all three**; all three b_i agree off the cubes. The remaining 23 exterior, non-U sites are zero for all. The positives in any two cubes match root to nonroot (roots in different pairs are anticomplete). Each root has three opposite-sign neighbors inside its cube and one positive nonroot in each other cube; these are five stationary negatives for its own b_i. Since the root has exactly six stationary negatives, it sees exactly one of the two common exterior stations. Each common station meets exactly one root of each P_i: the two common hats of P_i are the two common negative cube corners of its two plus roots, so an exterior station cannot touch both. Consequently the two exterior stations split the six roots into complementary triples, one per cube. These are necessary conditions, not a claimed realization.

For counts on all supports: a same-projective-residue triple of signing lines, oriented to the same norm-one residue in the original six-space, always has all three real products -6. This follows because the only allowed products are +/-6 and +/-10 and exactly -6 reduces to 1. Thus the [four-completions for a true 022 pair](https://github.com/mxym/math/commit/d468ea06158fdf5114887f443d4d76ca588ed62d) and [four per actual native 028 A2](https://github.com/mxym/math/commit/568075022e7237dae57ab9d8aa4de4f26e3eb53c) apply to these triples even for m=1,2,3: after the triple has three true 022 half-sums and three true native 028 half-differences, neither inverse proof uses the number of positive pairs. The same single global E and A stocks are used across all supports and all projective classes; their quotas cannot be added a second time. Arbitrary triples in DIFFERENT projective classes are not thereby priced.

Run `python3 -B verify.py` to check frame arithmetic, counts, and the residue sign lookup. The structural inputs are the three cited earlier theorems.
