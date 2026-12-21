# A cube-shadow collision exclusion for two high-angle 131 midpoints

Zhang, Yongxian

On the last no121 six-type face, consider the following two graph-wide physical midpoint transfers into a true unit 131 w accompanied by an unoriented true016 direction:

1. The angle-29 same-closed-star transfer, in its **unit131** route. The companion difference F has precisely two positives of w on its signed support, one on either sign, and no negatives of w there.
2. The angle-22 same-closed-star transfer with reciprocal negative second roots that are nonadjacent, and with their two parent pairs at the common root **disjoint**. The companion is the compensated true016 F. On its support w has four positives and two negatives, with two positives and one negative on either sign. The two negatives are exactly the original second roots.

Then the same pair (w, unoriented matching shadow) cannot arise from both transfers, even from different roots, seeds or maximal extensions. Here a 131 is oriented as charge one, so w is not considered up to sign. See the [angle-29 midpoint](2026-12-21-337-q29-rooted-midpoint.md) and [reciprocal-double midpoint](2026-12-21-337-reciprocal-double-midpoints.md) for the transfer formulas.

## The common-shadow bound

Use the [unique matched partition of the surviving C8 norm16 deck](https://github.com/mxym/math/blob/main/research/conway-99/unpublished-neighbor-sieve/shared-norm-18/n16-matched-partitions.md) and the [norm16 deck exclusions](https://github.com/mxym/math/blob/main/research/conway-99/progress/2026-12-20-rank-free-44/README.md). Different cubes with the same oriented shadow are disjoint, have sign-preserving perfect matchings between them, and by the [four-matched-cubes exclusion](https://github.com/mxym/math/blob/main/research/conway-99/progress/2026-12-20-no-four-matched-cubes/README.md) there are at most three. Two different unoriented 016 directions in the same shadow therefore use a common cube and one other cube each. Write these three matched cubes as C_1,C_2,C_3, and let s_i be the signed sum of w on C_i and n the number of negative sites of w in their union.

For any two of the cubes i,j, with third cube k, the number of contacts from exterior w-negative sites into cube i is at least
```
                16+7s_i+s_j+s_k.
```
Indeed sum A w=−4w−2·1 over the eight vertices of cube i. The within-cube contribution is 3s_i, and the two matched contributions from the other cubes are s_j+s_k. The remaining signed exterior sum is −16−7s_i−s_j−s_k.

Outside all three cubes, a site has at most one contact to each sign of each cube, since two same-sign cube vertices already have both common neighbors in the cube. The signed contact sum is the same in every cube, by equality of shadows. Therefore an exterior site makes at most two contacts into the pair i,j unless it makes two contacts into each cube. The latter sites are exactly the possible height-two sites of z_i−z_j, and there are at most eight of them. The unit 131 w has 21 negatives, with 21−n outside the cubes. Combining the lower and upper contact budgets gives
```
    32+8(s_i+s_j)+2s_k ≤ 2(21−n)+16,
    8(s_i+s_j)+2s_k+2n ≤ 26.
```

## Cross-angle use

The two companion directions cannot be identical up to sign, since their support restrictions on w differ. Suppose they have the same shadow and use A,B for angle 22 and B,C for angle 29. The shared cube B contains no w-negative, so both second roots u,v of the angle-22 pair are in A. The fixed common root of that pair is the outside common neighbor of each two-site parent pair at u and v in the signed-support graph. Each parent pair must include its root's single neighbor in B: any two of its other three signed neighbors in its own cube already have a second common neighbor within that cube. As established in the angle-22 transfer, the other two neighbors of each of u,v in the appropriate signed shore give the positives of w there. Consequently all four such positives are in A, so w is empty on B and the two positives from the angle-29 restriction lie in C. The signed sums are (s_A,s_B,s_C)=(2,0,2) and n=2. The budget for A,C requires 36≤26, a contradiction. Equivalently, the two cubes need at least 64 outside-negative contacts, but 19 exterior negatives can provide at most 54.

## Two same-route corollaries

For either route, two different companion directions with the same shadow and the same w are also impossible if their shared cube is disjoint from the support of w. For the angle-29 route this would put two positives in each other cube and no negatives in the union, violating the budget with (2,0,2), n=0. For the angle-22 route it would put four positives and two negatives in each of the other two cubes, likewise violating it with (2,0,2), n=4.

More specifically in the angle-22 disjoint-parent route, on either constituent cube the number of positive sites of w is twice the number of negative sites of w. Indeed each negative is one of the roots u,v and contributes its two old same-cube neighbors left after the parent pair. For two such companion directions with the same shadow and w, the negative footprints in the three cubes can therefore only be (2,0,0) or (1,1,1), listing their common cube first; (0,2,2) is excluded above. These claims restrict collisions only. They do not exclude either route individually or give a multiplicity bound for one 131 independent of the shadow.

