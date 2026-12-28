# Twelve unconditional inventory planes for the second rank-38 entrance

Zhang, Yongxian

Let the native rank be 38, suppose there is no genuine 018, and suppose at least one genuine 026 exists. Write T for the number of **unoriented genuine** 026 axes, F for the number of unoriented Fano axes, and B for actual positive-charge 337 fields counted once. The new certificate gives twelve simultaneous inequalities in B,T,F on the whole entrance. For example, if T=27 (the current lower endpoint), **F=27 and 92,123 ≤ B ≤ 92,504**. With 27≤T≤100 one still needs 91,758≤B≤93,499. At the other end T=104,755 needs 4,387≤B≤44,372. These are necessary bounds, not realizations or branch exclusions.

Four short examples, valid for **all** T and F in this entrance:
```
681 B + 1682 T − 12600 F ≥ 62440926
−1595 B + 4628 T + 62442 F ≥ −145734350
1895 B + 4352 T ≥ 173446056
1883 B + 3396 T ≥ 169951536
```
The checker outputs all twelve primitive integer rows as (coefficient of B, coefficient of T, coefficient of F, right side). For a fixed integer T, intersect the planes before discarding F. The table illustrates the resulting projection on B at **exactly** the indicated T (not constant envelopes between them).

| T | least B allowed by these inequalities | greatest B allowed |
|---:|---:|---:|
| 27 | 92,123 | 92,504 |
| 100 | 91,758 | 93,499 |
| 1,000 | 89,232 | 94,999 |
| 10,000 | 72,221 | 98,101 |
| 50,000 | 22,176 | 93,587 |
| 90,000 | 4,986 | 61,375 |
| 104,755 | 4,387 | 44,372 |

## Why the planes do not require intervals

For discovery only, the known integer T range [27,104755] was partitioned into six intervals [l,h] at 100,1000,10000,50000,90000. For a given interval, F lies in [f0,f1] obtained by retaining the 0≤F≤55 satisfying 1801h+13104F≥399873 and h≥u(F). Here u is the stronger of τ(F,10) and the minimum of the three light-Fano-clique lower bounds on T, exactly as proved in the [light-anchor theorem](https://github.com/mxym/math/commit/9fcd0e9c5b21b39bc924912211b08f6bc59b1488); the first affine inequality is [the rare-026 price](https://github.com/mxym/math/commit/9d1f5238ae211875b21d18b49daa07a57a9be7f4). There are no other assumptions for a subinterval.

Each dual, targeting sB with s=1 or −1, is an exact identity on the original 221 coordinates:
```
sB = v + a(T−l)+b(h−T)+c(F−f0)+d(f1−F) + R.
```
The four displayed multipliers are nonnegative; R is a nonnegative sum of published physical inequalities and a signed sum of exact equalities. Crucially, after **all four conditional rows** are subtracted R≥0 on the whole second entrance, not merely in the box used to find the dual. Thus every one of the twelve certificates supplies the global inequality
```
sB − (a−b)T − (c−d)F ≥ v−al+bh−cf0+df1.
```
They can be intersected even at T that was not in the original box. This is what gives the endpoints above. It also explains why treating only the twelve constant dual values loses information.

The physical rows of R are the unrestricted raw chart inequalities and the proved no-018 equality rows from the [two-sided original inventory](https://github.com/mxym/math/commit/0ba78413d32d01161e07a5f98e3687772d9e9c1c), including its native-grid prices, inactive-edge/ordinary-016 and Fano rows. The only extra priced physical row is the [genuine mixed triangle count](https://github.com/mxym/math/commit/8be5356a58d458d8805c2992d69583ae4314e818) 238392 a3654 − 9G121 ≥0. The 9G121 nonunit correction is retained. No numerical LP value, approximate equality, or additional assumption that a shell is absent is used.

## Necessary genuine high-angle pairs

This connects directly to the [physical high-angle matching and weighted invoice](https://github.com/mxym/math/commit/f75bc66ac7b6ac0324faccd62848af24d70a1980), without assuming T absent. For T=27 and thus B≥92123 that theorem forces at least 45,517 **disjoint** physical common-positive pairs of 337 fields of radius at most 22, and weighted score W≥169,328,867 (choose ℓ=265). Since each unordered pair pays at most 32, at least 5,291,528 different physical pairs contribute to W. Even throughout 27≤T≤100, at least 45,335 disjoint pairs and 5,249,421 contributing pairs are necessary. These are two bounds on related physical pairs, not additive. No sufficient upper bound for their global supply is proved here.

## Replay

Run `python3 -IBu verify.py` in this directory from the repository, or supply `atlas.zip base.py stock.py` as the three arguments. Only the Python standard library is needed. The three compressed chunks contain twelve exact certificates (1,146 nonzero terms), uncompressed SHA-256 `1a2e2be56b981d3da1779c01fb310b902a1c77088595751df60a9dce69f9d57a`. The checker rederives the original rows, checks positivity of each inequality multiplier, strips all four conditional rows, checks the resulting **unconditional** identities in all 221 coordinates, and intersects all planes at the indicated endpoints.
