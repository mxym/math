# The 026 count without 018: pricing empty vertices separately

Zhang, Yongxian

In station rank 38, suppose there are no genuine 018 axes. The number T of genuine unoriented 026 axes is **at least 549**. If some physical vertex lies on no ordinary 016 axis, then **T≥550**. At T=549 there must be 32 Fano axes, 29 or 30 Fano four-contact pairs, and at most one Fano/ordinary three-contact pair. These are necessary conditions; they do not exclude the second entrance.

## Separating the empty cases

Use the [joint edge price and its notation](../2027-01-01-ordinary-two-way-price-546/), with g=3 throughout. Write e for the number of empty vertices (ordinary multiplicity m=0). For nonempty x let b count its empty neighbors and π the single half-squares with middle x and empty opposite corner. Two observations:

1. **b+π≤e.** Every such opposite vertex is nonadjacent to x, as an adjacent pair has only one common neighbor. Moreover, that opposite vertex determines the two tips at x, since a nonadjacent pair has precisely two common neighbors. This determines the private pair and hence the half-square by the [empty-middle argument](../2027-01-01-ordinary-empty-middle-price-468/). In particular no empty vertex pays twice at the same x.
2. If e=1 then exactly fourteen nonempty vertices have b=1. If e=2 then **at least 22** do: of the 28 directed incidences from the empty vertices, at most two go to each other, and at most four go to common neighbors.

For each nonempty vertex use the local cost C, outgoing/incoming a(x,y) on unused nonempty edges, amount O₀ sent to empty neighbors, and external height-two count z of the joint price. With a scale s define

    Q = s C + Σ_y W[a(x,y),a(y,x)] + γ(O₀−2π) + β(2z−m+π).

Summing gives s Σ C by antisymmetry and the empty-middle identities. In each of the following tests the integer matrix is given by the lower triangle in the corresponding call to run in charges.cpp, followed by γ,β. The checker verifies the required monotonicity, nonnegative γ, and bounds each local charge by the joint two-direction recurrence. It generates the tip bounds anew. No assumption that a minimizing local table is realizable is needed.

* For e=1 keep only b+π≤1, take s=16, γ=31114, β=3966. Every nonempty x satisfies

      Q ≥ −405510 + 24273 [m even] + 204359 b.

* For e≥2 use the earlier empty-allowed local domain, without even imposing b+π≤e. With s=10000, γ=8143230, β=1916899 one has

      Q ≥ −241777218 + 31259811 [m even] + 6749416 [b=1].

At least nine m values are even by the [ordinary parity count](../2027-01-01-ordinary-nonlinear-transfer-539/), so at least max(0,9−e) among nonempty sites are even. Thus at e=1 the total charge is at least −36684770. At e=2 the lower bound is 97(−241777218)+7·31259811+22·6749416. For e≥3 the weaker bound (99−e)(−241777218)+max(0,9−e)·31259811 is smallest at e=3.

## Inventory

The joint price gives

    2399 T ≥ K + 292 (binom(F,2) − h + M₃) − 18600 F,

where F counts Fano axes, h counts their absolute-four pairs and M₃ their absolute-three pairs with ordinary axes. Here K is a lower bound on 2354099 + Σ C / 4. This expression is integral since 19012 and 292 are multiples of four and Σm is a multiple of sixteen. Rounding the charge bounds up after division by 4s gives:

    empty sites      0          1          2         ≥3
    K            1775675    1780900    1776972    1778523

The zero column is unchanged from the joint price. For [F≤31](../2027-01-01-fano-31-and-026-price-517/) the terms after K are at least −454252. For [F=32](../2027-01-01-fano-two-tips-all-weak/) they are at least −459128+292(30−h+M₃), with h≤30. This proves the bounds and even T≥551 when e=1. At T=549 the only possible column is e=0 and F must be 32. Since 2399·549−1775675+459128=504<2·292, we need **30−h+M₃≤1**.

Run `python3 -IBu verify.py` with Python 3.10+ and a C++17 compiler. It checks the hash of the sibling joint-price tip.cpp; its directory may also be supplied as a positional argument. The nonempty case uses the published no-empty estimate directly. The two new local minima were also checked with the forward load enumeration in the previous verifier, grouping by (m,b,π) before subtracting the bonuses.

