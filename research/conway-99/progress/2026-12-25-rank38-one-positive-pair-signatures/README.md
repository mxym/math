# One physical positive pair already gives the signing-class tariffs on every used 050 support

Zhang, Yongxian.

On the last rank-38 seven-family palette **all used unsigned exchange-25 supports U** satisfy
```
                s_U <= 8 + a_U + sum_rho binom(s_(U,rho),3).
```
Here s_U counts physical unoriented signings, a_U is the number of unordered 020+030 signing pairs on this U, and rho runs over the original norm-one projective residue classes. If a_U=0, then s_U<=15, with equality requiring an actual matched three-cube system of 016 fields on U. Previously this was established [only when at least two different positive pairs realized the support](https://github.com/mxym/math/commit/25892a8137b70205aafe0572e55d8263388d4090); this result also covers supports on a **single** actual positive pair, with any number of signings. It is a necessary inventory constraint, not a proof that 15 is attained or an exclusion of the seven-family palette.

## Why deleting the second positive pair still works

By the [centered midpoint readback](https://github.com/mxym/math/commit/1f3ed6a8b1e21216b0a1e7858724f8488959e4f1) one physical positive pair on U supplies a norm-three midpoint M in the original six-dimensional square-determinant F7 space, perpendicular to every signing on U. Its complement W has dimension five and nonsquare determinant. In a subfamily with no 020+030 pair all finite signing products are +/-1, meaning actual products -6/+6. In a balanced subfamily (all triangular sign products positive), reorient all finite products to +1: nine such physical vectors would have sum of squared norm 18 although its entries are odd on all fifty sites, so at most eight.

Otherwise orient an unbalanced triangle of classes to pair products all -1. The Gram matrix 2I-J is nonsingular of determinant -4, nonsquare. Its perpendicular complement V in W is a plane of **square determinant**, hence is anisotropic since -1 is a nonsquare in F7. If a further signing has anchor products v=(+/-1,+/-1,+/-1), the norm of its projection onto the anchors is (3-(sum v)^2)/2. For nonconstant patterns this is 1, so the residual vector is isotropic and zero. The six patterns give exactly the three original projective classes. In the constant case orient v=(1,1,1); the fixed projection has norm 4, leaving a residual y in V with y^2=1-4=4 modulo seven. For any two such oriented vectors the finite product must be +1 or -1, hence y.y' is either 4 or 2. At product 4, (y-y')^2=0, so anisotropy gives equality. At product 2, the Gram determinant 4*4-2*2=5 modulo seven is nonzero and nonsquare, impossible for two vectors spanning the square-determinant plane V. Thus at most one additional projective class is possible, exactly as when two physical midpoints were known.

For completeness, choose the four projective representatives with mutual finite products -1. Within each class the actual products are -6, across classes +6. Reversing all signs in one of any two classes shows their combined population is at most eight. Sixteen signings would force four classes of four: half the sum within each is an integral vector of norm 32, with mutual products 24. Their pair differences are real 016s, but no four equidistant integral vectors with all differences real 016 exist: fixing the difference of the first two yields four oriented product-eight partners although [at most two are possible](../2026-12-21-norm16-long-sum-and-unit028-marks.md). With 15 signings there must be three classes of four and one of three; differences of the three four-class half-sums force the matched-cubes theorem. For arbitrary U, delete at most one signing per 020+030 pair, then apply the unbalanced four-class bound k<=2+binom(k,3) to each class or the balanced bound eight; restoring the deleted vertices proves the displayed inequality.

## A single set of global inventories, covering m=1 as well

Let m_U be the count of positive pairs on U. For the whole collection of used U, let T be the sum of the same-residue triple counts in the displayed inequality. Its [single global budget](https://github.com/mxym/math/commit/6d5f825c1da5b9643689e065d5ebbf4705cdaca5) obeys 3T<=4E and T<=4A for *actual compatible* true-022 pairs E and *actual* native-028 root-system triples A, not the raw numbers of their lines. Also sum_U m_U a_U<=E15, the actual number of exchange-15 edges with the same positive pair of 337s, by the [physical 10+15 rectangle tariff](https://github.com/mxym/math/commit/25892a8137b70205aafe0572e55d8263388d4090). Therefore
```
  sum_U max(0,s_U-8) <= E15 + min(floor(4E/3),4A).
```
A support of multiplicity one still spends these same prices. The m-weighted version must not charge the same 022 or A2 price m independent times.

Run `python3 -B verify.py` for direct finite-field replay of the five-space conclusion and integer endpoint groups. This does not need graph-search software.
