# Removing the 29-native-Hoffman layer on kw: differences cannot also be 018 sums

Zhang, Yongxian

At 7-rank 38, on the support with exactly the four monitored genuine families 018, 024, 026, 230, the total number J of original-native Hoffman 22-cocliques now satisfies **18≤J≤28**. The support remains open. This removes J=29, in addition to the [previous 30-label exclusion](https://github.com/mxym/math/commit/5b0f126d9eba049ede52c25cde8cf8ffc143c9d5).

Take 29 such sets. Counting incidences and pair intersections at all 99 actual stations gives at least 192 unordered pairs meeting in eight: the minimum of the station binomial sum at mass 638 is 1749, and binom(29,2)+7q is its actual value. The [physical difference injection](https://github.com/mxym/math/commit/5b0f126d9eba049ede52c25cde8cf8ffc143c9d5) or its earlier [native 042 stock source](../2026-12-25-rank38-unique-042-stock/README.md) gives 192 distinct unoriented genuine native 028 axes.

**Non-reuse is essential.** If C,D is such a pair, the actual vector χ_C−χ_D lies in the centered real span of the original-native Hoffman sets, since the constant parts cancel. With genuine 226 absent, each such centered indicator is orthogonal to *every* actual 018 (the [kw Hoffman span proof](../2026-12-30-kw-018-span-lower/README.md)); this is real orthogonality, not a finite residue statement. Thus χ_C−χ_D is nonzero and orthogonal to the 018 span. It cannot itself be a sum or difference of two oriented 018 fields. Each of the 192 axes is therefore genuinely occupied by the Hoffman inventory and has exactly zero 018 decompositions. This argument is valid in any rank-38 palette missing 226. The following prices use kw.

Let H=C028/2 be the raw unoriented native 028 stock, b=6S−E its nonunit count, L the number of actual 018 splits at its axes and M the corresponding native (22,22,28) boxes. In this support, two distinct splits on a fixed axis give an orthogonal pair and one such box: the other two difference costs total 44, with 016 and 020 absent. Thus L=Σt and M=Σbinom(t,2) over these axes, using the same native split convention as in the [kw original rows](../2026-12-30-kw-018-span-lower/verify.py). Genuine axes have at most three splits and nonunit axes at most six under these conditions, the hypotheses of rows kw6n and kw6b in that source. We use exactly three strengthened inequalities:

    2H−2b−384 ≥ 0,
    2M−10L+30H−30·192 ≥ 0,
    3H+12b−M−3·192 ≥ 0.

The first inequality counts genuine axes. In the second, each remaining axis contributes (t−5)(t−6)≥0, and each of the 192 reserved axes would contribute 30. In the third a genuine axis contributes 3−binom(t,2)≥0, a nonunit one 15−binom(t,2)≥0, and a reserved genuine axis contributes exactly 3. Thus the removals are from proven physical capacities, not subtractions of arbitrary counted pairs. The source for the nonunit correction is [the physical three-stock ledger](../2026-12-26-rank38-three-stock-whole-rank/check.py).

The [24-label hereditary dimension bound](https://github.com/mxym/math/commit/ac45d91d4adca9a3b9e23a92fc7943f719d893e0) puts the true 018 span in dimension at most 28 and [the Fano price](https://github.com/mxym/math/commit/ff19f490b46a93b4332bb7d81100c4ed5638e5e9) gives F≤1. The 162-term exact original-coordinate price, using only these three new rows and previously justified rows, yields J≤28.85194503. No J=29 equality is used by that price: needing 29 labels justifies the 192 physical reservations; the resulting upper bound then contradicts their premise.

Replay: `python3 -IBu verify.py` in the published tree. For a relocated tree pass the kw-native-edge-j17 verifier followed by its normal source arguments. The checker rebuilds every signed rational coefficient in all 221 coordinates and independently verifies the integer population and per-axis arithmetic.
