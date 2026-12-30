# Thirty original-native Hoffman sets are impossible on kw

Zhang, Yongxian

In a rank-38 Conway graph on kw (true 018, 024, 026 and 230 and no other monitored families), the total J of original-native Hoffman 22-cocliques is at most 29. The previous lower bound 18 is unchanged. This closes J=30, not the whole kw support.

For any selection of j original-native Hoffman 22-sets let q be the number of pairs meeting in eight; all other pairs meet in one space point. Each of these q unordered pairs contributes a genuine unoriented native 028 line, by subtracting the two indicators. The two 14-point shores are disjoint, the difference is integral and neutral in the native lattice, and its squared norm is 28. Two different unordered pairs cannot give the same line: orient them to have equal differences, reduce the equality mod two, and obtain a nonempty binary dependence on at most four distinct labels, impossible by the [short-dependency theorem](https://github.com/mxym/math/commit/33a99297623a0fc3f014ef581764c8a8b46b18d6). Thus, even using the raw *oriented* stock, C028 ≥ 2q. This uses the classical physical pair count appearing also in the [three-stock price](../2026-12-26-rank38-three-stock-whole-rank/README.md); we apply the actual line injection and exact integer station counts at the kw endpoint.

If k_x of the chosen sets contain site x, then sum k_x=22j and sum binom(k_x,2)=binom(j,2)+7q. With a=floor(22j/99), r=22j−99a, integer convexity yields

    7q ≥ (99−r) binom(a,2) + r binom(a+1,2) − binom(j,2).

For j=30 the right side is 1881−435=1446, so q≥207 and C028≥414. This station argument holds for any actual selected family, independently of markers. In particular it also gives the weaker smooth bound C028≥5j²/9−3j.

Now specialize to the full kw family with J=30. The [hereditary 24-set dimension theorem](https://github.com/mxym/math/commit/ac45d91d4adca9a3b9e23a92fc7943f719d893e0) gives real native dimension at least 16. Absence of genuine 226 therefore puts the genuine-018 frame in dimension at most 28, and the [kw Fano-one inventory](https://github.com/mxym/math/commit/ff19f490b46a93b4332bb7d81100c4ed5638e5e9) gives at most one Fano and J≤30. Insert J=30 with those same physical and original-coordinate rows, without imposing any specific Fano count or S. The exact 160-term receipt has objective minus the full oriented raw C028 shell and gives C028≤370 after integer rounding. This contradicts 414, with no assumption that either bound is attained. In particular no exhaustive enumeration of 30-label diagrams and no unfinished Fano scan enter this exclusion.

Run `python3 -IBu verify.py` in the published tree. For a relocated workspace the arguments are the kw-native-edge-j17 verifier followed by its usual source arguments. The independent checker reconstructs all 221 rational coordinates and the integer lower bound without an optimizer.
