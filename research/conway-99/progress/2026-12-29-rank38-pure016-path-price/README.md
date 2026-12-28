# A pure 016 inventory price with a smaller nonsquare penalty for P≥32

Zhang, Yongxian

For every rank-38 Conway candidate, irrespective of the marker palette, let D count its unoriented ordinary 016 axes and P its actual ordinary-016 pairs with acute four-contact diagram a three-edge path. Then

    64D ≤ 9801 + (31873/4948)P.

This estimate is useful together with, not in place of, the existing bound 64D≤9504+16P: the new one has the smaller right-hand side for every integer P≥32. Both hold with P replaced by E026, the total number of internal edges over one shore of each actual genuine 026. This does not exclude an entry or say that P has a positive lower bound.

Use the notation and every local port constraint of the [directed-star proof](https://github.com/mxym/math/commit/cb96f6194e423e2dcc045719d00a2cc0d56165c5). At the star x set Oₓ=Σ_t(r_xt−18)₊. The second rational price per (k,j) verifies

    4m ≤ 99 + (1660/1237)n + (574/1237)h + (721/2474)Oₓ.

Precisely, on its 4,876 rows the coefficient of (r−18)₊ is now permitted positive; all other columns remain unchanged. The per-domain constant is ≤99. The extra positive-edge contribution has a global budget: the [two-sided real port overrun inequality](https://github.com/mxym/math/commit/29c50edb2e5811d1eacfe81786a0539592470b1a) is 8Σ_edges(r−18)₊≤2P. Summing over both endpoint stars gives Σₓ Oₓ≤P/2, not P/4. The other sums are Σm=16D, Σn=4P and Σh=2P. Now 4(1660/1237)+2(574/1237)+(721/2474)/2=31873/4948. Every estimate counts actual sources and stations; no cutoff or interpolated relation is needed.

Reproduce all 30 rational tables with `python3 -IB verify.py` (standard library only).
