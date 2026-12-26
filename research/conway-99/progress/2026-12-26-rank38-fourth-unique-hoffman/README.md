# At most one native Hoffman coclique when 018, 026 and 125 are absent

Zhang, Yongxian

Assume rank 38, and no genuine 018, 026 or 125. No absence of 228 or 121 is imposed; nonunit raw 026 fields remain counted. This covers both the fourth entry’s eight-color +230 and nine-color +228,+230 supports. In the original zero class, let H=C222 count 22-point Hoffman cocliques and write L=C339−231−22H for the raw 339 stock after the following two disjoint collections are removed. Then

    H <= 1,    0 <= L <= 74,    E <= 20.

E is the number of genuine positive-charge native 339s with exactly one edge among the three positives. In particular the *entire* original raw 339 population is at most 305 if H=0 and 327 if H=1. This upper bound is on original native 339s, not all ordinary 339s. These inequalities do not exclude the remaining palettes.

For each of the 231 literal graph triangles T, the field D_T=sum_{x in T} d_x is a distinct native unit 339, because it has value 1 on exactly those three positives. The other 22H fields are d_p−1_C for native 22-cocliques C and p∈C. Each has a unique +2 at p; subtracting d_p recovers C. Conversely if a charge-three norm-39 field w has +2 at p, then w−d_p has charge two and squared norm 22. An integral vector of that norm and coordinate sum −22 is exactly a negative 22-set and must be a Hoffman coclique by the eigenrow; p is in it. These classes are disjoint; L also counts any remaining nongenuine raw fields. See the [older exact raw classification](../2026-12-21-native339-empty-Hoffman-four-six/README.md); the specialized LP bounds of that paper are not being imported.

## A physical consequence of the Hoffman bound

For two actual charge-one true 121s f,h of opposite discriminant classes with f·h=−10, their sum is original-native, has charge two and norm 42−20=22, so f+h=−1_C for a native Hoffman coclique C. If H=0 no such pairs occur; if H=1 their unordered pairs form a matching (each f determines h=−1_C−f), all using that one specific C. In C neither field has any positive; outside C their signs are opposite. Both have five positives, so f has five negative sites outside C and exactly eleven in C, as does h. This is not a general ban on product −10 for nonopposite classes.

## Inputs to the three exact prices

Write N=C123−99 for original-native true 123 fields and e=693 a770 for their positive edges. The [three-stock theorem](https://github.com/mxym/math/commit/adc28d16340c9c3376a7b8f84d014a2b37bb019b) gives N≤11; e≤N, and e is even by reflecting in its positive edge, so e≤10. Its use is confined to the E target. I=98406 a1023 is the nonnegative independent-positive native339 stock; E=49896 a1823.

We use the [established physical inverse](../2026-12-22-123-negative-edge-339-446-link-identity.md), equivalently the explicit J1=T+E−693a3803 formula in the [original inventory paper](../2026-12-21-last-six-native339-unit-inventory/README.md). Here Θ=693 a3803 counts zero triangle caps over negative edges of the true native 123s. Then E=N+e−Θ: each negative edge is isolated and its cap is either positive (exactly one genuine 339 in the inverse) or zero. A negative cap would make a negative triangle though there are at most two negative edges. Conversely if a native 339 has unique positive edge p,q, its cap cannot be zero: subtracting the three triangle stations would give nonzero neutral native norm 14, impossible at rank 38, and a positive cap is impossible for the stated pattern. Thus its negative cap gives the genuine 123 by subtracting d_p+d_q. The [ordinary 123 edge identities](../2026-12-22-123-ordinary-edge-stock/README.md) and [short-field negative-forest theorem](../2026-12-23-true129-negative-forest.md) give the matching condition, hence Ψ=8316 a3090=0, where Ψ counts two incident negative edges. Directly, if a three-point negative path occurred, its center would see four of six positives and each leaf three. Each leaf shares at most one positive neighbor with the center, so both leaves see both positives missed by the center. They would have three common neighbors, including the center. These geometric identities are old inputs, not new theorem claims.

All other inputs are the cited [whole-fourth physical prices](../2026-12-26-rank38-fourth-six-remaining-supports/README.md) and station/fan/complete-color rows; every simultaneous-family coefficient uses allfourth/ and never no121whole/. Only abs18, absT, no125 appear as absence rows. No exact-eight-only price, no no228, no lower g constraint and no small-H case split are needed. The exact rational upper bounds are:

* H <= 12522355574007755338683 / 9775627711624458568570 < 2.
* L <= 6054063325474462061020848341636204123499 / 80906866249261045389398952478496187395 < 75.
* E <= 13645712041903109464353233 / 680951215327928786696357 < 21.

Use certificates.json beside verify_prices.py and the same four original hash-pinned inputs as in the three-stock theorem:

    python3 -IB verify_prices.py rank38-four-families.zip \
        ../2026-12-24-rank38-global-small-shelf-prices/verify.py \
        ../2026-12-21-rank38-six-type-convex/replay.tar.gz \
        ../2026-12-26-rank38-fourth-angle-five/joint.b64

The 42/70, 46/65 and 52/66 positive/signed rows are replayed exactly on all 221 coordinates. Each residual is zero without any zero-angle corrections. The three sign-reversed ceilings printed are −1, −74, −20.
