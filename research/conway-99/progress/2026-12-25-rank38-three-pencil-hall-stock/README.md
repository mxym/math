# A simultaneous assignment to actual long axes from the entire Fano/016/018 pencil family

Zhang, Yongxian

Let F,D,n be the numbers of **unoriented actual** Fano, 016 and 018 neutral lines respectively, and put K=F+D+n. A line means its two opposite signed representatives modulo simultaneous sign. All squared norms below are physical centered squares. We prove that, in every rank, all unordered pairs of different lines among these **three families taken together** can be assigned different physical axes of squares 30–56. The representatives are sums or differences of the two source lines. This gives at least binom(K,2) such axes, not merely binom(n,2). Rank 38 then forces these two-shelf lower bounds, with no 337 or 121 absence imposed:

| Genuine 018 | Genuine 026 | Distinct physical axes of squares 30–56 or 70–90, at least |
|---|---|---:|
| present | present | **548,128** (in fact a whole-rank lower bound) |
| present | absent | **897,652** |
| absent | present | **733,376** |
| absent | absent | **1,325,770** |

The two square ranges are disjoint, so no cross-shelf adjustment is required. These are not separate bounds on each range, vertex slots or repetitions, and none is an exclusion. The high range alone retains its previous bounds when those are applicable.

## Simultaneous representatives

For an unordered source pair {x,y}, use the projective axis of the longer of x+y and x−y. For nonorthogonal sources it has unambiguous projective meaning. For orthogonal sources there are two possible, distinct projective axes of the same norm. Their outputs cannot differ by sign alone, since x,y are nonzero and distinct as projective lines. The permitted angles in the [joint physical split table](../2026-12-24-joint-high38/README.md) show that the largest squared norm is 56. Distinct Fanos are [never orthogonal](https://github.com/mxym/math/commit/0cf4967f4a3d44bd4e749cb6d6ade0d9d06f6394); hence the minimum longer square is 30. We assign by square, as follows.

* At 38 and above the joint split table gives a unique unordered decomposition, across all three families together.
* At 36 the only competing decompositions are two pure 018/018 splits. A longer pure-018 sum has square 36 **only for orthogonal sources**. The [parity pseudoforest construction](https://github.com/mxym/math/commit/a18550458bc26e2bace64ba478434d446dd93ee4) assigns one of the two outputs injectively for all orthogonal 018 pairs. Such an assigned axis is unavailable to any other family by the joint table. All other decompositions in this square are unique.
* At 34 two mixed 016/018 splits can meet, or two pure 018/018 splits can meet, but the two families cannot collide with one another. A pure 018/018 split is not a longer representative of square 34. In a **mixed** longer representation of square 34, the sources are orthogonal. Form the bipartite incidence graph between these mixed pairs and their possible projective outputs. Every left vertex has degree two. Every right vertex has degree at most two by the no-three-mixed-splits theorem at 34 in the same joint split table. Consequently every set of left vertices has at least as many neighbors: count its two edges per vertex in two ways. Hall gives a simultaneous system of distinct representatives. All nonmixed longer representations at 34 are unique.
* At 32 neither pure 018 nor mixed 016/018 longer sums occur (their minimum squares are 36 and 34). In the only remaining competing pure-016 category the Sidon theorem rules out a double split; the joint table also rules out a collision of pure 016/016 against an 018/018 split at 32 and all collisions involving a Fano. Thus either choice for an orthogonal 016/016 or Fano/018 pair at this square is valid.
* At 30 the possible longer outputs come only from two Fanos of absolute inner product 1, or from an orthogonal Fano/016 pair. Fix the projective output h. The companion e is the *other* signed sum of the same sources, so (up to sign) e is distinct from h, has the same physical parity, and has square 26 or 30. By the [whole-lattice short parity bound](../2026-12-24-all-short-parity-three/README.md), a parity class containing h of square at most 32 has at most two axes up to square 34, jointly across lengths. Thus h fixes e, and the two half-sums of h,e recover the unordered projective source pair independently of the orientations. Different source pairs cannot conflict.

**Bonus not needed for the table.** At least binom(K,2)+b0+b1 axes occur on the first shelf, where b_j counts unordered 016 pairs of absolute product j. Both orthogonal 016/016 outputs at 32 are uniquely split and cannot be taken by another pair. A pure 016 pair of angle one also has an otherwise unused *shorter* output of square 30; its companion has square 34, so the same short-parity bound proves uniqueness against every longer selection at 30 and against all other such bonus axes.

## Rank-38 quantities and exact price

Let T be the genuine **unoriented** 026 count (not the raw coefficient), B the actual charge-three 337 count, and M=B+T. For the high shelf use the four earlier exact [short-projective-pair spectral prices](https://github.com/mxym/math/commit/a2ddc704313398b1b5db66648265bab4df85c310): H ≥ (s M²−d M)/2, with the exact coefficients reproduced in verify.py. Only 'whole' is unconditional; the three others require n=0 (not T=0). This counts *different* physical sums at squares 70–90 after their inverse-multiplicity weights, not pairs. The three new original 221-coordinate identities, each with positive inequality multipliers and signed equality multipliers, are:

    M + 22 K ≥ 69038              (no absence)
    M + 32 K ≥ 9028728/101        (T=0)
    M + 18 K ≥ 69038              (n=0).

The complete physical histogram spaces regenerated by the checker have respectively 526, 525 and 514 elements. The middle calculation uses the already proved implication b3=0 when genuine T=0, and permits nonunit raw 026. No fourth-entry-only lower bound is imposed in the other entries. For n=0 we additionally use [M≥59674](https://github.com/mxym/math/commit/be8e7fdc7753dbda2f6cd89cf48f105f8e172d36). For the fourth branch [M=B≥75649](https://github.com/mxym/math/commit/65a7e60992e8da1d7d4c689b0b386575aa04c637) and [D≥62](https://github.com/mxym/math/commit/e476af9916b18cd8645d896b4a091fabde8b7cb3) are valid. None of these extra inputs is used for the unrestricted and 018-only entries.

For each integer M the checker takes the ceiling of the relevant lower bound on K, applies binom(K,2), and adds the largest independently rounded valid high-shelf bound. The exact envelope minima (bound,M,K) are
(548128,56872,553), (897652,60978,888), (733376,59678,520), (1325770,75649,62). These parameter pairs minimize a lower envelope, not graphs exhibiting equality. The enumeration covers 0..120000 (or the stated lower cutoff); beyond it the high-shelf quadratic already exceeds two million and is increasing. We have not obtained a contrary upper bound on the represented inventories.

## Replay

    python -I -u verify.py ATLAS_DIRECTORY /path/to/base.py /path/to/source.tar.gz /path/to/atlas-python

Inputs are the same as the [rank-38 real four-inventory tradeoffs](https://github.com/mxym/math/commit/2edefcb29d13d26e305beef5d75eb1c225eab7ec); the source tarball has SHA-256 2b62a67564a17f9e579db401db1e7c842c5a7b08efca5f9077f3f651d602d2be. The checker independently recomputes the original-coordinate dual identities and integer envelopes without optimization libraries. Its output does not substitute for the physical injectivity argument above.
