# 1,921 literal 042 directions, without rank or support assumptions

Zhang, Yongxian

Every hypothetical SRG(99,14,1,2) has at least **1,921 distinct unoriented literal native 042 lines** (at least 3,842 signed fields). If all 63 possible rook grids occur, it has at least 1,945. This does not assume any shell is missing, or an upper bound on nonliteral 339. It is NOT an existence decision.

Use the same [two-family grid catalogue](https://github.com/mxym/math/commit/0e8998c671b3b70be7f2ce0d62c54c917987f5ea), object columns, case distinction and premises. Instead of pricing the integral statistic 6G+2Dg, put weight W−6 on each grid, where W is the sum of its six line degrees minus six. Summing over all actual grids gives **2Dg−6G**, an even integer. No other column costs anything. Exact integer certificates on 24,594 reconstructed columns give bounds 74 if G=63 and 98 for every G≤62. They are not assumptions about the actual number of grids. The two inequalities are independent of the previous two prices.

Let P be the number of triangular prisms, v the number of nongrid squares with both prism directions, b_i the number of nonliteral prism images with i prisms, and H3 the number of literal 042 axes with exactly three unordered representations. As in the [prism collision ledger](../2026-12-27-native042-grid-incidence-stock/), P=6G+b1+2b2, b1≥2v, and ℓ=3696−P−2Dg−2b2+H3. Consequently
```
ℓ = 3696−2P−(2Dg−6G)+b1+H3
  ≥ 3696−(2P−(P mod 2))−(2Dg−6G)+2v+H3.
```
The second line uses b1≡P mod 2 and 2v even. The [whole-graph prism bound](../2026-12-20-crossing-bound-1641/) gives P≤839 and hence 2P−(P mod 2)≤1677. This proves ℓ≥1921+2v+H3 (1945+2v+H3 if G=63). The ordinary constant was 1767; this improvement of 154 is separate from the stronger L-dependent bound and must not be added to it.

As a second consequence, the unrestricted rank-38 cover prices in [the original 221-coordinate certificates](../2026-12-26-rank38-global-024-026-337-prices/) increase: replace the 949 literal lines already allowed in each by 1921, with the **same single nonnegative multiplier** on newNeg8 or newNeg16. The verifier compares those prices to the original file and prints the integer bounds after exact rational ceiling.

Run `python -IB verify.py` in a checkout; for a split tree pass the archive and the original three-certificate JSON. The graphs, case splits and mechanisms behind the rows are explained in the linked source. No numerical solver is used.
