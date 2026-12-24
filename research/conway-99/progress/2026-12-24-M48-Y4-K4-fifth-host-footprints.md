# Every all-large outsider occupies all four triple groups, all four singleton pools, a double and an empty site

Zhang, Yongxian

**Scope.** On the four-high K4 subface of the selected rank-42 no-Fano M48/Y4 case, there are [at least five all-large outsiders](2026-12-24-M48-Y4-K4-bin-station-cap.md). Each is a fifth actual 22-point native Hoffman set D meeting each of the four old sets in eight. **Every such D** contains one or two points of each of the four old-missed triples S_j, one to three of each of the four nine-point singleton pools X_j, at least one of the six named doubles, and one to four of the 20 old-empty X sites. D cannot avoid any one of those groups. In particular **no singleton can center a native four-fan**, even when the unique low 339 contact exists. Only the 20 old-empty X sites can still center one. This is not a proof against all five outside hosts together or against the K4 face.

**Coverage and outcomes.** The [old geometry and named necessary profiles](2026-12-24-M48-Y4-four-host-contacts.md) and [single-extreme restriction](2026-12-24-M48-Y4-K4-one-total-exception.md) give 279 named all-large occupancy profiles before accounting for possible edges among the actual six doubles. Only complementary pairs of those doubles can be adjacent. Permuting the four old labels induces the full permutation group on the three complementary pairs, so it suffices to take the binary edge masks e=0,1,3,7 (zero, one, two, three true edges). For each e, quotient the 279 profiles only by permutations fixing that edge mask. The 176 combinations, not graph candidates, are accounted for as follows:

| e | Named orbits | Negative real projection | First physical moments, strict | Refined physical moments, additional strict | Still open |
|---:|---:|---:|---:|---:|---:|
| 0 | 31 | 6 | 15 | 2 | 8 |
| 1 | 57 | 11 | 25 | 4 | 17 |
| 3 | 57 | 8 | 30 | 4 | 15 |
| 7 | 31 | 3 | 18 | 3 | 7 |
| total | 176 | 28 | 88 | 13 | 47 |

**First necessary population.** The nineteen named physical seats are p, the twelve points of the four triples, and the six double points. They are individual vertices, not independent coordinates. Within each triple name its points in D first (permitted by symmetry). For matrix rows, group together points of that same triple with the same actual D membership; do not merge across triples. The remaining six pools B_j are the four singleton pools, then old-empty and O, with sizes 9,9,9,9,20,24. The D masses d_j on them are part of the profile. For each i among the nineteen seats, its exact six row counts come from the [physical station table](2026-12-24-M48-Y4-K4-bin-station-cap.md). Adjacencies among the nineteen seats are fully specified by e.

Let x range over the 80 vertices of those six pools; a column specifies its pool j, membership m in D, and vector t of neighbor counts to the named groups. The [station diagram equations](2026-12-24-M48-Y4-K4-native-fan-centers.md) give the allowed t and the six numbers k_i of neighbors of x in B_i. Explicitly let v be its number of I neighbors (sum of all non-double t entries) and u_a its number in S_a. Then k_a=4(1−[x∈C_a])−v+u_a−Σ_{q containing a}t_q. The O count is v+2 for X centers and v−2 for O centers; the empty count is the remainder of 14. At a singleton only its own S group and nonincident doubles can be neighbors and v≤2; for old-empty v∈{1,2,3,4}, with v=1 requiring the p edge; at O, 2≤v≤4. The counts already known among D-positive named groups are h. Thus 4(1−m)−h outside neighbors must be in D. In B_i their available interval is

    max(0, k_i − (|B_i|−d_i − [i=j](1−m))) ≤ ν_i ≤ min(k_i, d_i−[i=j]m).

Reject only when these six intervals cannot supply the required sum, or when a D-positive center has a forced D-positive neighbor. These conditions follow from independence and A1_D=4(1−1_D).

On the eighty actual columns price the six pool sizes, their D masses, and their degrees to each named group. For named groups G,H price Σ_x t_G t_H, obtained from 1_G^t A²1_H=12[G=H]|G|+2|G||H|−1_G^t A1_H after subtracting all known contributions of the 19 anchor centers. Also price Σ_x t_G m, equal to 1_G^t A1_D with those nineteen centers subtracted. The [companion checker](2026-12-24-M48-Y4-K4-fifth-host-footprints.py) tests each saved integer price on every allowed column. If its maximum column value is m_* and its value on the forced totals is b, then b≤80·max(0,m_*) is necessary; all 88 prices violate this strictly. No solver status or floating-point sign is used in the checker. The other 28 exclusions use exactly positive-pivot 25-station projection and integral triple loads as in the [single-small certificate](2026-12-24-M48-Y4-K4-single-small-cap.md).

**Refining D itself.** Let P_i=B_i∩D. These are six actual *disjoint* independent sets and **there are no edges between any pair of them**. For every physical point x, a new column specifies the six integers ν_i=(A1_{P_i})(x). Outside the anchors enumerate the six bounded integers above with exact sum 4(1−m)−h; on an anchor the outside neighbor counts are given by its exact row rather than inferred. All 99 sites now count, grouped by their exterior pool or their named group. Besides cardinalities and named-group moments, impose

    Σ_x t_G(x) ν_i(x) + Σ_{x∈P_i} t_G(x) = 2 |G| |P_i|,
    Σ_x ν_i(x) ν_j(x) = 12[i=j]|P_i| + 2|P_i||P_j|.

Both are direct entries of A²=12Id−A+2J. In the second equation the edge term vanishes by independence of D, including i=j. Also price ordinary edge reciprocity between P_i and every B_j and every G. Each of the thirteen saved integer prices strictly exceeds 99 times the allowed nonnegative column maximum. Each is an additional exclusion after the first pass.

**Consequences on actual points, not just tables.** In all 47 surviving orbits every S count is one or two and every singleton count is one, two or three. The only (p-membership, sorted S counts) values left are (0,1122), (0,1222), (1,1111), (1,1112); the third is absent when all three double edges exist. Every profile has a nonempty double mask and nonzero empty occupancy. The checker tests the bounds on the full orbits; they are invariant under relabeling.

The [native four-fan center proof](2026-12-24-M48-Y4-K4-native-fan-centers.md) already excludes all I, O and double centers. At a singleton center it leaves three signatures after applying the actual low host's negative-site prohibition, up to relabeling the center as X_0. Their unique all-large member has p=0, S counts respectively (2,2,1,2), (2,1,2,2), (2,2,2,1), and in **all three** cases the actual double mask and empty occupancy are both zero. This conflicts with the new footprint theorem. Thus at least 79 of the 99 points have no native four-fan, unconditionally, and the intersection-one graph on native hosts through each such point is triangle-free by native closure. Even the 20 remaining possible centers are only candidates. No claim is made that any of the 47 retained occupancy orbits is realizable.

**Replay.** Run the companion Python 3 file using the standard library, e.g. `python3 -I 2026-12-24-M48-Y4-K4-fifth-host-footprints.py`. Its first price population covers 853,987 column evaluations. The second prints the column count and strict integer margin for each additional exclusion. The two stages count disjoint sets of orbit indices.
