# A physical transversal cube above 18: more distinct short 337 exchanges

Zhang, Yongxian

At rank 38 without genuine 026, let `N_m` be the number of distinct unordered pairs at exchange radius at most 18 among **any** m genuine 337 fields on one positive pair P. This is not their weighted score Q, nor a count of distinct difference axes. Then

* `N_m ≥ m−17` for every m≥22. On the seven-marker face `{016,020,121,125,127,226,337}`, this holds already at m≥21.
* Summing an integer affine minorant over the 4,158 positive-pair fibers gives at least **22,807 actual short pairs** on the seven-marker face, or **23,474** at S=1. On the entire no-018/no-026 fourth entry with no true 121 it gives at least **14,867**. No entire entry branch is excluded. Without a minimum size restriction the basic `N_m≥m−18` still holds.

## Equality extracts a cube of eighteen-point transverse sets

The [short-circle bound](https://github.com/mxym/math/commit/370028d0a0198c81d44cec4abd8ad7a69cfeb109) forbids any 19 sources with all radii at least 19. The actual short-pair graph thus has independence number at most 18. In particular it has at least m−18 edges (remove one endpoint per edge). At equality its s=m−18 edges are a matching: a common endpoint would cover two edges, leaving an independent 19-set. Equality therefore means 18 components, each a singleton or a pair. Select one element from each component, giving a cube of long-only 18-point sets T. The same construction restricted to any fixed s0 paired components (pick just one vertex from each further paired component) gives equality at m0=18+s0. It is enough to refute s=4, and in the seven-marker case s=3.

All matched radii are in 7..11 at equality if s≥2. To see this, retain any two matching edges plus one source per other component. This is a 20-set with only two short edges. Its weighted score satisfies Q≥3. If Q=3, the four-block bound gives native weight W≤L(20)+21=51. k≤3 and k=4 already exceed this. The oriented five-anchor enumeration in the [full-fiber proof](https://github.com/mxym/math/commit/79468a4966ca87cfecf3e948651146fcd6587dda) leaves four inventory boxes, all empty. At six orthogonal anchors the only multiplicities are (2,3,3,4,4,4),(3,3,3,3,3,5),(3,3,3,3,4,4), each wholly oriented with no off-axis source. Between groups a short radius can only be 12 (5 would be below the neutral minimum); within a group only 14 (7 would give a nonzero **native** square-14 axis, excluded by the [rank-38 original-class inventory](https://github.com/mxym/math/commit/bbf62ce31e254c7a861359fcfc2df1e815011962)). Hence Q=3 would require three different edges, a contradiction. With Q≥4, both edges of this 20-set must be doubly weighted, as claimed.

## The central integer-field bound

Write `D=3I−A`, `D_X=D 1_X`, H for the two common neighbors of P, and `1` for the all-ones vector. P and H are opposite nonadjacent pairs, each the full common neighborhood of the other; every b is negative on H in this branch. Each b is positive on P, charge 3 and squared norm 37, with pairwise products 37−r. For each long transversal put

    f_T = 8D_P + D_H − 4·1 − Σ_(b∈T)b.

This is a neutral integer field, equal to zero at P and one at H. Since its 18 sources are long, their native weight W(T) equals Σ(r−19); physical radii are at most 25. Direct products yield f_T²=104−2W(T). Let y=2·average_T f_T. This is an integer neutral field (singleton coefficients in the doubled sum are −2, paired-end coefficients −1), zero at P, two at H. The field w=y−D_H has charge −2 and squared norm y²−6: D_H²=50 and y·D_H=28. In addition w=2 on P and −1 on H. The equation Aw=4·1−4w forces the sum on the neighbors of each P-site outside H to equal −2. These two private neighbor sets are disjoint, so there are at least four units of further negative mass. Since Σw=22 and z(z−1)≥2|z| for negative integer z, the squared norm of w is at least 22+4 (two double positive P)+4 (negative H)+8 (extra negative mass)=38. Consequently y²≥44.

For each chosen component edge the toggle changes f_T by a vector of squared norm 2r. Independent fair toggles have additive variance, even if their vectors are not orthogonal. Thus

    104−2·average_T W(T) = y²/4 + (1/2)Σ_(matching edges) r,
    Σr ≤ 186−4·average_T W(T).

## Low native transversals

Call a transversal low if W≤39. The old k≤3,4,5 native prices at m=18 are 45,42,40. The six-anchor calculation at 39 leaves **only** six orthogonal norm-five directions, with oriented multiplicities (3,3,3,3,3,3), W=36, or (2,3,3,3,3,4), W=38. Opposite copies would cost at least 3(n_min−1) extra; there are no off-axis sources. Every other transversal has W≥40.

For s=3 or 4 **there are at most two low transversals**, and if there are two, they have exactly the same multiplicities and W. Indeed compare any other low transversal with a fixed one. They share at least 14 unchanged sources. Removing at most four from either multiplicity pattern cannot remove two whole groups. At least five orthogonal lines thus agree; if necessary the sixth is their one-dimensional orthogonal complement. A toggled source cannot move between different lines: this would give weight zero, hence r=5, outside 7..11. Nor can it keep the same orientation, as then r=7 would give the forbidden native square-14. Thus every changed source flips sign on its own line and r=10. Since a low transversal contains only one sign on each line, it must flip the **entire** original group. The fixed set of s≤4 toggles covers at most one whole group (the two smallest have at least five members). Hence at most one further low transversal is possible.

If any matched edge has r=7, **there are no low transversals at all**. In a hypothetical low T let the selected end have direction e_j in its oriented orthogonal frame, and set t_i=−u·e_i modulo 7, least residues 0..6, for the other end u. Then t_j=2 and Σ t_i²≡4 mod 7; at least one other digit is nonzero, or u would have the same residue as e_j and the difference would be native square-14. Since Σ_(i≠j)t_i²≡0, the other digits sum to at least five (a direct five-digit finite check). Replacing e_j changes the transversal's W by exactly Σ_(i≠j)n_i t_i ≥10: its unchanged companions on its own line still pay two. The new transversal is long but would exceed the physical upper L(18)=44.

For s=4, at most two of 16 transversals have W<40, all W≥36. The average is at least 39.5, so Σr≤28. Four radii ≥7 would all have to equal seven. With an r=7 edge there is no low transversal, however, giving Σr≤26. Contradiction.

For s=3 on the seven-marker face, radius eight would give genuine 230 by the [same-positive-pair midpoint theorem](../2026-12-20-conway-337-common-pair-midpoint/README.md), and nine gives genuine 018. At most one radius-seven edge can occur. Its signed difference is a genuine Fano; the [unique-Fano theorem on this face](https://github.com/mxym/math/commit/a00dc81a96d0fcedc78604fb3ce306c58bd49415) leaves at most one physical unoriented Fano. If two matching pairs used the same axis f, orient their starts b,c so each has product −7 with f. Then r(b,c+f)=r(b,c)+7≥26, impossible. With one seven the other two radii are ≥10, giving Σr≥27, while no low transversal gives Σr≤26. Without seven all radii are ≥10. At most two low vertices among eight gives mean W≥39, hence Σr≤30: equality requires three radii ten, two W36 vertices and six W40 vertices. The two W36 transversals must flip one entire group of size three, using all three toggles. An intermediate transversal with one sign-flip has exactly two opposite-orientation pairs within that group, of weight five instead of two, with all other weights unchanged. Its W is therefore 42, not 40. This final contradiction excludes s=3 there.

## Global unweighted prices

Together with [3Q_m≥7m−137](https://github.com/mxym/math/commit/79468a4966ca87cfecf3e948651146fcd6587dda), N≥ceil(Q/2), and Q_m≥m(m−1)/32 for m≥32, the integer minorants are `10N_m≥11m−201` on the full no-026 entry, and `11N_m≥12m−218` on the seven-marker face. Check the small integers directly; for m≥70 the quadratic dominates each line and its slope only grows. Sum on the 4,158 physically distinct positive pairs and insert the published B bounds [89,493](https://github.com/mxym/math/commit/65a7e60992e8da1d7d4c689b0b386575aa04c637) and [96,443/97,054](https://github.com/mxym/math/commit/81d67953f1e7d8b261581640c1217725acfe1b29). The basic bound 805 remains stronger when using only B≥75,649 on the unrestricted fourth entry. No source pair is counted at two different P. Replay in stock Python:

    python -I verify.py /path/to/short-circle/verify.py /path/to/full-fiber-price/verify.py
