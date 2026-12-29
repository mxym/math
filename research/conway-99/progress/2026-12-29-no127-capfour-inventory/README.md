# Actual populations on the two remaining no-127 supports after the four-square cap

Zhang, Yongxian

On the rank-38 first entrance (genuine 018, no genuine 026), assume genuine 127 is absent. The [complete four-square cap](https://github.com/mxym/math/commit/42bb8fdb1894eebc6601aa08b8ba849603091472) required both genuine 020 and 230 and gave g+G226≤4158. This leaves exactly two formal possibilities, distinguished by genuine 228. The lower bounds below are for actual populations, not raw multiplicities of potential root pencils:

| remaining possibility | genuine 230 | unoriented genuine 018 | genuine 337 | unoriented genuine 020 |
|---|---:|---:|---:|---:|
| no genuine 228 | 15,571 | 2,941 | 11,433 | 14 |
| some genuine 228 | 15,577 | 2,941 | 10,815 | 14 |

Each column has its own rational certificate; all bounds must hold in any realization of its row, but their optimizing solutions need not coincide. These are lower bounds only, not constructions of either support and not an exclusion of either. In the first entrance, use the [original unrestricted no-127 inventory](../2026-12-29-first-entrance-no127-inventory/README.md) with D=0, C226=0, T226=G226, and the additional nonnegative row 4158−g−G226. In the first case set exactly G228=0; in the other use G228−1≥0. No other absent-marker inference, positive-edge type assumption, or false raw-shell zero is used. G230 is genuine by the [charge-two cost-30 purity and edge bridge](../2026-12-28-230-disjoint-tricolour-bridge/two_edge_stock.md). The no-016 conclusion means a 230 root *defined as a split into two 016s* cannot be demanded; these are genuine 230 fields themselves, including those with no such roots.

Run `python3 -IB verify.py` in a full checkout, or supply the same five inputs as the unrestricted no-127 inventory. The checker loads the eight saved rational prices, verifies every nonzero multiplier and all 221 coefficients, and checks each covers the entire J=0,…,42 range (D=0 is inside the block 0,…,12).
