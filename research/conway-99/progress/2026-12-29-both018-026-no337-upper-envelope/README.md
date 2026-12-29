# Both 018 and 026, no 337: the upper envelope on genuine populations

Zhang, Yongxian

Assume the rank of 27I+J−9A modulo seven is 38, both 018 and 026 occur, and no genuine 337 field occurs. Let N,T be the actual **unoriented** numbers of signed-unit neutral 018 and 026 axes. The necessary conditions are

* 225 ≤ N ≤ **7,216** and 33 ≤ T ≤ **100,659** (the lower limits were established previously).
* If N ≥ 5,000 then T ≤ **66,999**; if N ≥ 6,000 then T ≤ **53,048**. These are limits within a subinterval, not necessarily feasible endpoints.
* On the entire subface, T + kN ≤ b for the following pairs:

|k|−10|−6|−3|0|1|4|8|12|16|24|32|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|b|93124|94808|97196|100659|101914|106033|114356|128369|149972|203837|258677|

The complementary lower lines are T+30N ≥ 84,362, T+31N ≥ 85,186, T+33N ≥ 86,618. Intersecting the full interval with the [published two actual long shelves](https://github.com/mxym/math/commit/6bd28f4e09ea8fe660f5f8091d8d0a0aeed73add) increases their combined lower bound from 806,124 to **806,494 distinct axes**. The latter change alone is small. The new upper envelope is the main point; the nonempty numerical region is not a construction or an exclusion of the no-337 subface.

## Original-coordinate and integer checks

The fifteen unconditional and two conditional proofs are rational supporting prices on all 221 original coordinates, using the same [third-entry rows and exact flags](https://github.com/mxym/math/commit/6bd28f4e09ea8fe660f5f8091d8d0a0aeed73add). We keep T=L26−4G121, so that a raw nonunit is never counted as genuine. Where needed the additional matching-edge stock is the [zero-337 edge tariff](https://github.com/mxym/math/commit/028c24912886e8ca78171459eb9660bc11bf40dc), and T≥33 is the [nonrepeating-frame theorem](https://github.com/mxym/math/commit/98a5b14741c4c85ef546716c7eff14de8fe5687e). The second-moment row for ordinary axes, if used, follows by taking squared traces in the real 44-space. The two conditional certificates use the already-proved upper 7,216 and lower interval endpoint n: their secant on the exact pair count is 2Σa_j=N(N−1)≤(7,216+n−1)N−7,216n. All inequalities are rounded **after** exact combination. For the two-shelf bound we inspect all integral N in [225,7216], compute the minimum and maximum admissible T by the proved planes, and discard empty intervals. The second shelf bound, the positive part of an upward quadratic with nonpositive constant slope at zero and zero intercept, is nondecreasing for nonnegative T. The minimum of the joint lower envelope occurs at N=825, T=59,612; its location does not represent an attained solution.

Run `python3 -IBu verify.py` with the named sibling directories, or `python3 -IBu verify.py atlas.zip base.py stock.py` with the same three unchanged, hash-pinned sources used by the previous lower-envelope proof. The standard-library checker verifies all multipliers' signs and all 221 coefficients, then performs the integer minimization. Expected: 1,937 nonzero rational terms on the fifteen unconditional prices, 309 terms on two conditionals, two-shelf minimum 806,494.
