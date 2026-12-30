# Packed-frame restrictions on five further kw endpoint strata

Zhang, Yongxian

Assume station rank 38 on kw (genuine 018, 024, 026, 230), and write J for the total number of original-native Hoffman 22-cocliques. Let W be the actual real span of the genuine 018s. Consider these two properties:

1. Every genuine original-native 123 is orthogonal to W.
2. Any X pairing with all genuine 018s in multiples of seven has W-projection either zero or of **ordinary** squared norm strictly greater than seven.

Both properties hold on **every** following row:

| Actual dimension of W | Number J |
|---|---|
| 29 | 18 or 32 |
| 28 | 20, 30 or 31 |

In particular, on kw with exactly 18 or exactly 32 native Hoffman sets the 29-dimensional row is automatic: the published [eighteen-set span theorem](https://github.com/mxym/math/commit/4ac82c54e9e8db3ca4e82f2ed6b2f9878a8f6d2f) gives native centered dimension at least 15, and absence of 226 makes this native span orthogonal to W. If W had dimension at most 28, the earlier [kw dimension tariffs](https://github.com/mxym/math/commit/e86f1ab2cec85886a16e552206751a061a9ebb75) instead require 20≤J≤31. For J=18 or 32, the two orthogonal spaces therefore exhaust the whole 44-dimensional −4 space, so centered genuine native 123s lie in the centered native Hoffman span itself. The 28-dimensional row requires the reported actual dimension; it should not be applied to an unclassified W of dimension 29. These are necessary conditions, not closures of any of the five endpoint strata.

**Robust prices.** We apply the two [native-123](https://github.com/mxym/math/commit/448987ffe3b984711135a643d056864e6d47fe4e) and [residual minimum](https://github.com/mxym/math/commit/3c345aadd6c35d5a7859ed0fb5cd9854fd225775) projection arguments with d=dim(W)−1. Both take the degree-two and degree-four scalar kernel multipliers directly from the signed J or −J source price at dimension d. All other finite/spherical terms appearing are **degree one**, and are independent of their declared real dimension: their real factor is exactly x·y and works in any dimension. All other original-coordinate constraints remain valid, with the original-frame bound N≤2411 for dimension 29 and N≤2238 for dimension 28. No input assumes the dimension is already d.

In the genuine-native-123 argument let kᵢ be the number (1 to 6) of actual unordered 018 splits at the i-th negative station. The groups and positive orientations are unique and the six-negative-shore graph has at most one edge, as in the cited proof. To preserve the positive terms in that proof, we run every weakly increasing tuple of group sizes, not just six copies of the maximum. If m=2Σkᵢ, the mixed ordered term occurs 2m(N−m) times; the diagonal/partner sum has coefficient m, and each same-group nonpartner product 7 contributes to the coefficient Σ2kᵢ(2kᵢ−2). For distinct ordered groups there are b=Σ_{i≠j}kᵢkⱼ two-by-two blocks of cross terms. Write cₙ,cₐ for the lower bounds over all admissible nonadjacent/adjacent block forms, respectively. There are at most a=2kₜkₜ₋₁ adjacent blocks (zero for just one group), so the sum of the cross terms is at least b cₙ+a min(0,cₐ−cₙ). This counts the adjacent blocks only once and does not require positivity of either lower bound. Minima and maxima on the real height interval use exact Bernstein coefficients as in the original proof.

For the residual argument, the negative-off-diagonal components on the high set have rank at least their size minus one, and their rank sum is at most d after projection. At p=7/18 there are at most six components by orthogonality of nonzero finite norm-four representatives; above it there is at most one. Replace 35/30 from the original proof by d+6/d+1. The integer cross-deficit and weighted price formulas are unchanged.

Under *failure of property 1* the exact signed integer endpoints delivered are (lower J, upper J)=(19,31) for W dimension 29 and (21,29) for dimension 28. Under *failure of property 2* the same endpoints hold, via the separate loss estimates. Taking complements yields the displayed table. For the sensitive upper endpoint 30 at dimension 28 the genuine-123 signed lower bound exceeds −29.885, and the residual signed lower bound exceeds −29.864: this uses the full ordered split counts, not rounded headline bounds.

**Replay.** With the published kw-eighteen-dimension-tariffs directory as DIR run `python3 -IBu verify.py DIR 28 J`, `python3 -IBu verify.py DIR 28 minusJ`, `python3 -IBu verify.py DIR 27 J`, and `python3 -IBu verify.py DIR 27 minusJ`. Only exact rational inequalities are used in classification; decimal echoes are not used in any assertion.
