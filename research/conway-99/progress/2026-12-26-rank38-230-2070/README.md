# True 121 and 230 inventories on the +230 eight-type fourth face

Zhang, Yongxian

Rank 38, the exact-eight fourth face with genuine support {016,020,024,121,127,226,230,337}, not the full fourth case. There are at least **2070 naturally oriented genuine 121 fields** (formerly 1952), and at least **12681 positive-charge genuine 230 fields**. Both are necessary, not an exclusion.

For 121 the exact inequality has right side 126188170085102185364371842125453423848029043 / 61017312060213517272424785209804550091722. Its integer ceiling is 2069; the count is even by the true-121 edge reflection, hence at least 2070. For 230 the exact denominator and numerator are in certificates.b64; the ceiling is 12681. Charge-two norm 30 is automatically unit; also G230=344 U230 as 221-coordinate rows.

## The physical price with a positive coefficient

Let H2,H4 count actual unordered shared-square source pairs at angles two and four, respectively. No class other than these can repeat a square on this face (see the two-eight-support proof). Every 016 contains 20 squares, and the graph has 2079 squares. For k=4, counting source pairs through each square gives H2+H4 >= 80 D-20790. Each source pair counted here shares just that square (its Q exhausts the four agreement cells, or the same-orientation common sites); at angle two the opposite direction cannot furnish another square because it would be agreement on two same-shore marks at negative product.

The signed 028 difference of the two oriented 016 sources at angle two carries exactly two opposite doubles, from the two disagreement stations. Distinct pairs give distinct unoriented 028s, by all-016 Sidon, including the possibility of reversing sign. If the doubles are adjacent then the axis is charged to the actual positive-edge stock E123 of true 123s. If nonadjacent it is charged to marked Fanos. Precisely,
     
    H2 <= E123 + 21 G014 / 2,
    E123 = 693 (344 a769 - 343 a770).

For clarity, the known [classification of two doubles](../2026-12-24-fano-nonnative-double-budget.md) gives nonnative counts on a restricted face, but its elementary physical argument gives the displayed UPPER BOUND on the entire ordinary shell, without assuming 016 absent: orient a doubled axis h so h_p=2 and let b=d_p-h. The norm is 23 and b_p=1. By the [ordinary 123 classification](../2026-12-22-123-ordinary-edge-stock/), b is either a true 123 or d_q plus a signed Fano with the special negative at q (not d_q by itself). For true b the opposite doubled station is a positive neighbor of p, an endpoint of the unique positive edge of b. The two orientations of h consume the two ordered-endpoint flags, so the number of unoriented adjacent-double axes is bounded by E123. For the translated-Fano case the two doubled stations are nonadjacent and are opposite signs on the Fano line; there are 21 eligible signed pairs per sign on the number G014/2 of unoriented lines (equivalently a total of 21 G014/2 after dividing by reversal). These are ordinary, not native inventories.

For angle four, the genuine 024 difference has a matching of size one or two in *each* shore by [the rooted-square theorem](https://github.com/mxym/math/commit/627e3543f39e7630d2c93a9ab7dd6c4420c6aadd). All-016 Sidon gives at most one pair per unoriented difference. Thus 2H4 <= E024, the total number of internal edges across both shores of all unoriented actual 024s. Equivalently sum positive edges over both signs: a physical edge has 693 choices; its (++), charge-zero cost-24 ordinary atlas coordinate is 344 a474 (the shell is anisotropic), and neutral norm 24 is genuine unit. Hence E024=693*344*a474. Combining the preceding facts gives the nonnegative physical row
     
    2 E123 + 21 G014 + E024 - 160 D + 41580 >= 0.

This row has positive price on the 121-bound certificate; the natural true230 single-root bound 2H2<=G230 and the additional occupancy inequalities were also tested but have **zero dual coefficient** on both reported objectives. The 230 inventory follows from preexisting fourth/eight-face price rows alone. Thus neither gain is attributed to the single-root coefficient alone.

## Reproduce
     
    python3 -IBu verify.py rank38-four-families.zip PATH/TO/2026-12-24-rank38-global-small-shelf-prices/verify.py PATH/TO/2026-12-21-rank38-six-type-convex/replay.tar.gz PATH/TO/2026-12-26-rank38-fourth-angle-five/joint.b64

Use the same four published, hash-pinned files as [the two eight-support certificates](https://github.com/mxym/math/commit/2fa8e0fe167ac22bffd9a4dc53928810f51823a8). The exact integer/rational replays have (58 positive,75 signed) and (25 positive,73 signed) terms; the objective identity is exact out to all 221 original coordinates. No angle-variable residual is removed in either actual certificate.
Independent cold replay: both original 221-coordinate identities equal exactly; 58/75 and 25/73 signed/positive row sets, zero residual-angle removals.
