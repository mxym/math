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

## Strengthening: the angle-22 disjoint-parent route is single-use per (w, shadow)

This strengthens the preceding necessary footprint alternatives. The first shadow-collision note was published in commit 8ce5a031; neither residual footprint actually gives a second use of the angle-22 route. The earlier angle-29 same-route statement is unchanged.

**Both negatives on the common cube.** Suppose the two different companion differences use A,B and A,C with both negative sites u,v of w on A. The two are nonadjacent and of opposite cube sign, hence antipodal in A. Both transfers have the same two intra-cube parent sites a,b: at each root the unique parent in its own cube is the third neighbor after removing its two w-positive neighbors in that cube. In the C8 norm16 core the two sites a,b are adjacent. Here is a standard-library exact check on the published [canonical C8 columns](https://github.com/mxym/math/blob/main/research/conway-99/unpublished-neighbor-sieve/shared-norm-18/n16-five-shore-cores.md). Bits 85,135 select one half-cube in the two shores. The result is a check of a necessary signed core, not a search for graphs.

```python
M = (53, 77, 83, 106, 154, 166, 169, 212)
P, R = 85, 135
from itertools import combinations

def e(s, r):
    return (M[r] >> s) & 1

def ns(r):
    return {s for s in range(8) if e(s, r)}

def nr(s):
    return {r for r in range(8) if e(s, r)}

def defect_pair(X, neighbors):
    ans = [pair for pair in combinations(sorted(X), 2)
           if len(neighbors(pair[0]) & neighbors(pair[1])) == 1]
    assert len(ans) == 1
    return ans[0]

assert all(sum(e(s, r) for r in range(8) if (R >> r) & 1)
           == 1 + 2*((P >> s) & 1) for s in range(8))
assert all(sum(e(s, r) for s in range(8) if (P >> s) & 1)
           == 1 + 2*((R >> r) & 1) for r in range(8))
count = 0
for u in range(8):
    for v in range(8):
        if e(v, u) or ((R >> u) & 1) != ((P >> v) & 1):
            continue
        a, = [s for s in defect_pair(ns(u), nr)
              if ((P >> s) & 1) == ((R >> u) & 1)]
        b, = [r for r in defect_pair(nr(v), ns)
              if ((R >> r) & 1) == ((P >> v) & 1)]
        assert e(a, b)
        count += 1
assert count == 8
```

The old common positive roots of the two inputs, p_AB and p_AC, both cap the edge ab. Since λ=1 they must be the same p. But then p and u share a and the two matched copies of u in B and C. These are three distinct common neighbors, impossible.

**One negative on each cube.** In the remaining footprint (1,1,1), each cube has one w-negative root and two w-positive sites, both of sign opposite this root in the oriented shadow. All three negative roots have the same shadow sign, since each of the two companion directions joins two of them with opposite signs in the signed 016. Fix one of the angle-22 sources, say between cubes A,B, with roots u,v. The two common neighbors of u and v are positive in both raw234 fields. Neither is the old common positive p, which misses both u and v. They cannot be in the third cube: there each vertex has height one for F_AB, so such a common neighbor would be a w-positive vertex, but it would be a same-shadow-sign matched copy of the two roots, whereas the third cube's two w-positives have the opposite shadow sign. Neither common neighbor can be in A or B, since u,v have opposite signs in the independent-shore F_AB. Thus both are exterior to all three cubes. Each has height one or two for F_AB, with respective w-value +1 or zero.

We claim at least one of these two common neighbors has height one. Orient the shadow so the roots have its positive sign. Label the four positive shadow positions in A,B so that the positive matching preserves the labels. Label a negative-shadow vertex in either cube by the label of its same-cube antipode. Let π be the permutation giving the negative matching from A to B. In the F_AB positive shore, the positive-shadow site in A of label x and the negative-shadow site in B of label y have 2−[y=x]−[y=π(x)] internal common neighbors. Thus the norm16 deficiency edges run from x to x and to π(x), on these two four-sets. The simple C8 deck forces π to be a four-cycle. Write u,v also for the positive labels of the two roots; u≠v because the roots are nonadjacent. The single intra-B parent of v is the negative-shadow site labeled π(v): the other parent is the positive matched copy of v in A, and having the external p as their second common neighbor leaves no other signed-support common neighbor. Equivalently, the backward match of that intra-B parent is the A antipode of that positive A parent.

If an exterior common neighbor z of u,v has height two, it has two contacts inside B, one of which is v and the other is a negative-shadow site of label y. It cannot be either of the two w-positive sites of B: they and z are all old zero neighbors of v in its original 337, hence independent under no026. Therefore y lies in {v,π(v)}, the labels of v's antipode and its intra-cube parent. Also y must lie in {u,π(u)} by the deficiency formula at u, since z is an exterior common neighbor. These distinct edges of the four-cycle on labels intersect in at most one label. A given possible pair (u,y) has just one outside common neighbor, again by its deficiency one. So at most one of the two common neighbors has height two, proving the claim.

The height-one common neighbor has w=+1. It touches u and v at two same-shadow-sign singleton contacts, so its shadow value is nonzero and it makes exactly three contacts into the three-cube union. Since all s_i=1, the total outside negative contacts into the union must now be at least 3·25+3=78. On the other hand, for each exterior vertex z let d(z) be its contact count into all three cubes, and r(z) the number of pair differences F_AB,F_AC,F_BC for which z has height two. If the common shadow is nonzero these numbers are (3,0); otherwise each cube contributes zero or two contacts, giving (0,0), (2,0), (4,1), (6,3). In particular d(z)≤3+r(z). The total r(z) is 24, as each signed 016 has eight height-two sites and every site of the unused third cube has height one. At least one of those appearances is the old common positive p of the angle-22 input, where w=0 (it has height two). The 18 exterior negative vertices of w therefore contribute at most 3·18+23=77 contacts, a contradiction.

Consequently the angle-22 reciprocal nonadjacent disjoint-parent midpoint maps injectively into (oriented true131, unoriented cube shadow). Together with the cross-route exclusion, none of these used pairs is also used by the angle-29 unit131 route. This does not bound the number of distinct usable shadows per 131.
