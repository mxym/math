# Excluding B=100,199 on the rank-38 terminal-six face

Zhang, Yongxian.

Together with the [previous certified upper bound](../2026-12-22-terminal-six-upper-tree-100199/README.md), the following exact trees give **B≤100,198** on the rank-38 six-family face. They do not exclude rank 38 or the graph.

The complementary Q and positive-native-123 cases are already below the window. For Q=1,T=E=H=0 we check both actual shared-zero flags G=0 and G=1. The [fixed-extension 335 support gap](https://github.com/mxym/math/commit/a6347b72ca9552352804cc91088637937a92ba7c) and the whole-shell congruence G335≡5B (mod 7) give G335≥5 at this endpoint. This is the only added inequality. Global G014 is not presumed zero; both its possible branches G014/2=0 and 1 are tested for both G.

The exact trees contain 19 and 23 interval nodes, respectively, five terminal empty integer intervals in each. The integer branch forms are those certified in the [original lower chart package](../2026-12-22-terminal-six-low-tree-99381/README.md); no separate mod-four guard or numerical infeasibility is used. The verifier checks all rational coefficients and every integer child against the original chart, with exact signs and interval rounding.

Run `python3 verify.py LOW99381 OLD TRANSFER STATION UNRES CONVEX STOCK JOINT` using the same eight pinned original inputs as the preceding upper proofs. Both exact trees were independently replayed to completion, including all ten empty leaves. No optimiser is needed to replay.
