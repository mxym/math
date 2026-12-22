# The four lowest terminal-337 populations force genuinely nonnative short exchanges

**Zhang, Yongxian.** Write B for the physical number of 337s on the rank-38 terminal-six face. The [prior physical rectangle bound](https://github.com/mxym/math/commit/7ff70d78ff8607b0484d7291e03e13546fc9564c) describes co-positive pairs with nonzero original difference. Its illustrative deficit-100 controls did not show that all integer ledgers at a low endpoint had that deficit. Here we bound the native-028 deficit over all remaining actual branches at the first four B, without fixing C335, the global 014 count, a rare signed profile, or a native 028 stock.

| B | native-028 deficit upper | nonnative pairs, all radii ≥ | nonnative pairs at radius ≤20 ≥ |
|--:|--:|--:|--:|
| 99,381 |149|40,091|22,797|
| 99,382 |150|39,317|22,357|
| 99,383 |152|37,765|21,474|
| 99,384 |153|36,990|21,034|

These are requirements on hypothetical fields, not new exclusions. Define the deficit Δ=Σ(5−e) over all unoriented true native 028 lines, where e is their common per-shore edge count. At T_native=0 all native 028s are unit, so with i=I/2, r=R/2 this is 5i−r. By the [complete lower-band branch coverage](../2026-12-22-terminal-six-low-tree-99381/README.md), T_native>0 needs B≥99,385. For T_native=0 (=E), native H≥1 and Q≥5 have already been excluded in the relevant band; Q=0,3,4 need at least 99,508,99,479,99,654 respectively; all three Q=2 cases are excluded through 99,384. Thus the two Q=1 cases G=0,1 are exhaustive at the displayed four integers. G denotes the shared-zero flag, not the global directed G014 count.

**Two exact linear certificates.** On those Q=1, T_native=0 branches the files G0.json and G1.json give 48 and 50 strictly positive multipliers of old physical nonnegativity rows, respectively. With h=664004671550963068907719/545280107751067328794980 and G-dependent c, they prove

    Δ ≤ c + h (B−99381)
    c(G=0) = 829250692704551134945100977 / 5543681095469184509415630
    c(G=1) = 4980668351557168425926844823 / 33262086572815107056493780.

The equality of the weighted row sum with the linear slack is checked over the rationals in the published 156-coordinate chart modulo its physical equalities. Neither endpoint-range B floor nor B ceiling row, and no extra fifth-edge-price or signed-guard row, is used. B need not be pre-fixed to obtain the linear inequality; the range here states where the two branches are exhaustive. Taking integer floors yields the deficit column. By the physical rectangle bound the number Z of eligible (root pair,unoriented native direction) keys is ≤1612Δ. The raw deck deficit D21=Σ(21−exchange radius) is at least ceil((167B−2359·4158)/3). The all-radius and short-radius nonnative counts are at least ceil(2(D21−7Z)/29) and ceil(2(D21−7Z)/51), respectively, which gives the final columns.

**A sharper residual count under separate small-inventory hypotheses.** Suppose Δ≤100 and C335=3, as in the previously considered low controls. All hidden-deficit figures above are ceilings over the whole low branch; they do not imply these two smaller values. Let U count actual nonnative pairs of radius ≤18 plus those at radius 19 with independent shared far negatives T and with each t∈T meeting every edge among the shared private zeros A. In the [physical short-radius price](https://github.com/mxym/math/commit/7ff70d78ff8607b0484d7291e03e13546fc9564c), every priced pair at r=19 contributes only **one** to D20; only the unpriced short pairs need be counted with the worst coefficient 21. The two [335-consuming subtypes](https://github.com/mxym/math/commit/30366a8f302649b93061bd697f9cd95010a2b48f) contain at most 2,304C335 pairs. Consequently D20≤6Z+21U+2,304C335. The established D20≥1,120,733 and Z≤161,200 imply **U≥6,982**; the older unweighted subtraction gave only 400. This does not force a particular radius or prove nonexistence.

## Independent replay

Use the SHA-pinned [published low-99,381 verifier](../2026-12-22-terminal-six-low-tree-99381/verify.py) as LOW, the [low-tail verifier](../2026-12-22-terminal-six-low-tail-envelope/verify.py) as OLD, and the [published six inputs](../2026-12-22-terminal-six-exact-tree-100248/README.md) in the same order.

    python3 verify.py LOW OLD TRANSFER STATION UNRES CONVEX STOCK JOINT

The wire files contain rational coefficients, not floating solver statuses; FLINT accelerates the original chart's projection when present, otherwise the pinned source provides a Fraction fallback.


The two rational combinations were independently replayed from the public SHA-pinned low-band/verifier inputs; both yielded the stated identical affine slope.
